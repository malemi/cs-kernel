"""One bounded scheduled dossier; partial evidence can only hold its roots."""
from __future__ import annotations
import hashlib,io,json,os,signal,subprocess,sys,tempfile,time
from pathlib import Path
from types import SimpleNamespace
from . import operator_workset as workset
from .operator_health import identity,private
from .operator_inventory_view import exclusive,read_private,source_identity

TOTAL_SECONDS=600
CLEANUP_SECONDS=20
CRM_SECONDS=10
MAX_BYTES=4*1024*1024
WORKER_COMMAND=(sys.executable,'-B','-m','cs.operator_dossier','--worker')
CRM_COMMAND=(sys.executable,'-B','-m','cs.operator_dossier','--crm-worker')

class DossierError(RuntimeError):pass

def _read(path):return json.loads(read_private(path))
def _save(path,value):
 raw=json.dumps(value,sort_keys=True,separators=(',',':')).encode()
 if len(raw)>MAX_BYTES:raise DossierError('capacity')
 fd,name=tempfile.mkstemp(prefix='.dossier-',dir=Path(path).parent)
 try:
  with os.fdopen(fd,'wb')as stream:stream.write(raw);stream.flush();os.fsync(stream.fileno())
  os.replace(name,path)
 finally:
  if os.path.exists(name):os.unlink(name)

def _scope(settings,contact):return workset.selected_contact_roots(settings,contact)
def _marker(directory,root,contact=None):
 return Path(directory)/('dossier-root-'+workset._hash(root)+(workset._hash(contact.lower()) if contact is not None else '')+'.json')

def _attempt_marker(directory,root,manifest):
 return _marker(directory,root,manifest['contact'] if manifest['schema']==2 else None)
def _bound(a,b):return all(a.get(k)==b.get(k)for k in ('schema','nonce','owner_uid','contact','roots','source_identity','attempt','dedup_days'))

def _attempts(context, directory):
 if (directory/'dossier-context-failure.json').exists():
  failure=_read(directory/'dossier-context-failure.json')
  if failure.get('nonce')!=context['nonce']or failure.get('owner_uid')!=context['owner_uid']:raise workset.WorksetError('foreign dossier context failure')
  raise workset.WorksetError('scheduled dossier context could not be validated')
 paths=list(directory.glob('dossier-attempt-*'))
 if len(paths)>16:raise workset.WorksetError('dossier attempt capacity exceeded')
 for attempt in paths:
  if attempt.is_symlink() or not attempt.is_dir():raise workset.WorksetError('unsafe dossier evidence')
  private(attempt,True)
  manifest=_read(attempt/'request.json')
  if manifest['schema'] not in (1,2) or manifest['nonce']!=context['nonce']or manifest['owner_uid']!=context['owner_uid']:raise workset.WorksetError('foreign dossier evidence')
  yield attempt,manifest


def require_effect_allowed(settings,root):
 """A failed attempted read cannot be ignored; success grants no authority."""
 context=workset._context(settings)
 if context is None:return
 directory=Path(context['directory'])
 touched=[(attempt,manifest) for attempt,manifest in _attempts(context,directory)
          if any(row['thread_key']==root for row in manifest['roots'])]
 contacts=set()
 for attempt,manifest in touched:
  contact=manifest['contact'].lower()
  if contact in contacts:raise workset.WorksetError('repeated dossier attempt remains held')
  contacts.add(contact)
  marker=_read(_attempt_marker(directory,root,manifest));result=_read(attempt/'result.json')
  if (manifest['attempt']!=attempt.name or not _bound(marker,manifest)or not _bound(result,manifest)or marker.get('status')!='ready'
      or result.get('task_context_completeness')!='unverified' or marker.get('task_context_completeness')!='unverified'
      or result.get('report_complete')is not True or root not in result.get('ready_roots',[])
      or manifest['roots']!=_scope(settings,manifest['contact'])
      or manifest['source_identity']!=source_identity()
      or 'dedup_days' in manifest and hashlib.sha256(read_private(attempt/'report.txt')).hexdigest()!=result.get('report_sha256')):raise workset.WorksetError('dossier evidence incomplete or changed')


def _reuse_sibling_dossier(context, directory, roots, args):
 """Replay a complete contact-wide report without creating another attempt."""
 keys={row['thread_key'] for row in roots}
 if len(keys)<2:return None
 try:
  touched=[(attempt,manifest) for attempt,manifest in _attempts(context,directory)
           if manifest['contact'].lower()==args.email.lower()]
  if not touched:return None
  if len(touched)!=1:raise DossierError('ambiguous retained dossier')
  attempt,manifest=touched[0];result=_read(attempt/'result.json')
  markers={root:_attempt_marker(directory,root,manifest) for root in keys}
  if (manifest['attempt']!=attempt.name or manifest['contact'].lower()!=args.email.lower() or manifest['roots']!=roots
      or manifest.get('dedup_days')!=args.dedup_days or manifest['source_identity']!=source_identity()
      or not _bound(result,manifest) or result.get('report_complete')is not True or result.get('cleanup_complete')is not True
      or result.get('task_context_completeness')!='unverified' or type(result.get('exit_code'))is not int or result['exit_code'] not in (0,3)):
   raise DossierError('retained dossier incomplete or changed')
  ready=result.get('ready_roots')
  if not isinstance(ready,list) or len(set(ready))!=len(ready) or not set(ready)<=keys:raise DossierError('invalid retained roots')
  for root,path in markers.items():
   marker=_read(path)
   if (not _bound(marker,manifest) or marker.get('task_context_completeness')!='unverified'
       or marker.get('status')!=('ready' if root in ready else 'held')):raise DossierError('retained root evidence changed')
  raw=read_private(attempt/'report.txt')
  if hashlib.sha256(raw).hexdigest()!=result.get('report_sha256'):raise DossierError('retained report changed')
  sys.stdout.write(raw.decode('utf-8'));sys.stdout.flush()
  if result['exit_code']:print('Dossier incomplete: retained contact report contains held roots.',file=sys.stderr)
  return result['exit_code']
 except (ValueError,TypeError,KeyError,OSError,DossierError,workset.WorksetError):
  print('Dossier incomplete: prior selected-contact evidence is unavailable or changed.',file=sys.stderr)
  return 3


def _current_reply_source(settings, root, source_id, *, timeout):
    from email.utils import getaddresses
    from . import rpc
    result = rpc.call_sync(settings, 'emails.list_by_thread', {'thread_id': root}, timeout=timeout)
    rows = result.get('emails') if isinstance(result, dict) else None
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise workset.WorksetError('current reply source evidence unavailable')
    matches = [row for row in rows if row.get('id') == source_id]
    if len(matches) != 1:
        raise workset.WorksetError('exact current reply source unavailable')
    source = matches[0]
    sender = source.get('from_email')
    if not isinstance(sender, str) or len(getaddresses([sender])) != 1:
        raise workset.WorksetError('exact current reply sender unavailable')
    recipients = workset._row_addresses({'from_email': sender})
    if recipients & getattr(settings, 'colleague_address_set', set()):
        raise workset.WorksetError('scheduled reply source is a colleague')
    if len(recipients) != 1:
        raise workset.WorksetError('exact current reply sender unavailable')
    return source, recipients


def require_local_effect_allowed(settings, root, source_id, *, timeout):
    """Check the exact reply sender against reserved contacts and current local ownership."""
    if workset._context(settings) is None:
        if getattr(settings, 'colleague_address_set', set()):
            source, _ = _current_reply_source(settings, root, source_id, timeout=timeout)
            return source
        return
    from .state import State
    from .addr_match import AddrSet

    selected, candidates, (discovery, observations) = workset._verified_selection(settings, evidence=True)
    if root not in {row['thread_key'] for row in selected}:
        raise workset.WorksetError('conversation outside selected workset')
    hashes = set(candidates[root]['contacts'])
    contacts, latest = set(), {}
    def addresses(row):
        return workset._row_addresses({k: row.get(k) for k in ('email', 'contact_email', 'to', 'to_addresses', 'to_display')})
    incoming = discovery['open'] + discovery['resumed']
    drafts = workset._rows('review', observations['review'])
    for row in incoming + drafts + workset._rows('tasks', observations['tasks']):
        if workset._root(row) == root:
            contacts.update(email for email in addresses(row) if workset._hash(email) in hashes)
    if not contacts or {workset._hash(email) for email in contacts} != hashes:
        raise workset.WorksetError('selected contact evidence unavailable')
    for row in incoming + [row for row in drafts if row.get('verdict') == 'overtaken' and not row.get('workset_hold_reasons')]:
        for email in addresses(row) & contacts:
            latest[email] = max(latest.get(email, 0), workset._timestamp(row.get('last_inbound_date') or row.get('signal_at')))

    # The engine addresses a scheduled reply to the exact source's sender alone.
    # A new participant outside this reservation must wait for fresh discovery.
    source, recipients = _current_reply_source(settings, root, source_id, timeout=timeout)
    if not recipients <= contacts:
        raise workset.WorksetError('current reply recipient outside verified conversation contacts')
    email = next(iter(recipients))
    latest[email] = max(latest.get(email, 0), workset._timestamp(source.get('date')))

    local = State(settings.db_path)
    try:
        local.conn.execute("BEGIN")
        taken, handled, suppressed = local.escalated_to_human(), local.handled_out_of_band(), local.do_not_contact_set()
        blocked = AddrSet(suppressed)
        for email in contacts:
            if email in taken:
                raise workset.WorksetError('scheduled conversation taken over by a human')
            if email in blocked:
                raise workset.WorksetError('scheduled contact suppressed')
            if email in handled and latest.get(email, 0) <= handled[email]['handled_at'].timestamp():
                raise workset.WorksetError('scheduled contact handled; no newer proven inbound')
    finally:
        local.conn.close()
    return source


def _members(group):
 rows=[]
 for path in Path('/proc').iterdir():
  if not path.name.isdigit():continue
  try:
   fields=(path/'stat').read_text().rsplit(')',1)[1].split()
   if int(fields[2])==group:rows.append({'pid':int(path.name),'started_ticks':int(fields[19]),'state':fields[0]})
  except (OSError,ValueError,IndexError):pass
 return rows

def _stop(proc,stamp,deadline):
 try:
  actual,_=identity(proc.pid)
  if actual!=stamp:return False
 except FileNotFoundError:pass
 try:os.killpg(proc.pid,signal.SIGKILL)
 except ProcessLookupError:pass
 try:proc.wait(timeout=max(.001,deadline-time.monotonic()))
 except subprocess.TimeoutExpired:return False
 while time.monotonic()<deadline:
  if not _members(proc.pid):return True
  time.sleep(.01)
 return not _members(proc.pid)


def _supervise(settings,args,*,worker_command=WORKER_COMMAND,total_seconds=TOTAL_SECONDS,cleanup_seconds=CLEANUP_SECONDS):
 started=time.monotonic();deadline=started+total_seconds;work_deadline=deadline-cleanup_seconds
 if not 0<cleanup_seconds<total_seconds:raise ValueError('invalid dossier lifecycle')
 context=workset._context(settings);roots=_scope(settings,args.email);directory=Path(context['directory'])
 reused=_reuse_sibling_dossier(context,directory,roots,args)
 if reused is not None:return reused
 if len(list(directory.glob('dossier-attempt-*')))>=16:raise workset.WorksetError('dossier attempt capacity exceeded')
 attempt=Path(tempfile.mkdtemp(prefix='dossier-attempt-',dir=directory));attempt.chmod(0o700)
 manifest={'schema':2,'nonce':context['nonce'],'owner_uid':context['owner_uid'],'contact':args.email,
           'roots':roots,'source_identity':source_identity(),'attempt':attempt.name,'parent':identity(os.getpid())[0],'dedup_days':args.dedup_days}
 exclusive(attempt/'request.json',json.dumps(manifest).encode())
 claimed=[];proc=None;stamp=None;clean=True;code=3;reason='setup';ready=False;ready_roots=[];report_complete=False;report_sha256=None
 try:
  for row in roots:
   path=_attempt_marker(directory,row['thread_key'],manifest);exclusive(path,json.dumps({**manifest,'status':'in_progress'}).encode());claimed.append(path)
  if time.monotonic()>=work_deadline:raise DossierError('deadline')
  payload={'settings':settings.model_dump(mode='json'),'manifest':manifest,'attempt_directory':str(attempt),
           'work_deadline':work_deadline,'dedup_days':args.dedup_days}
  encoded=json.dumps(payload).encode()
  if len(encoded)>MAX_BYTES:raise DossierError('capacity')
  with tempfile.TemporaryFile()as out,tempfile.TemporaryFile()as err:
   proc=subprocess.Popen(worker_command,stdin=subprocess.PIPE,stdout=out,stderr=err,start_new_session=True)
   stamp,_=identity(proc.pid);payload['worker_identity']=stamp;encoded=json.dumps(payload).encode()
   try:
    proc.communicate(encoded,timeout=max(.001,work_deadline-time.monotonic()))
    reason='worker_failed'
   except subprocess.TimeoutExpired:reason='deadline'
   finally:clean=_stop(proc,stamp,deadline)
   out.seek(0);raw=out.read(MAX_BYTES+1)
   if len(raw)>MAX_BYTES:raise DossierError('capacity')
   text=raw.decode('utf-8');sys.stdout.write(text);sys.stdout.flush()
  if not clean:raise DossierError('cleanup_incomplete')
  outcome=_read(attempt/'worker-result.json')
  if (proc.returncode not in (0,3) or proc.returncode!=outcome.get('exit_code')
      or not _bound(outcome,manifest)or outcome.get('worker')!=stamp
      or outcome.get('task_context_completeness')!='unverified'
      or outcome.get('status')!='complete'or not isinstance(outcome.get('ready_roots'),list)
      or len(set(outcome['ready_roots']))!=len(outcome['ready_roots'])
      or any(root not in {r['thread_key']for r in roots}for root in outcome['ready_roots'])):raise DossierError(reason)
  if _scope(settings,args.email)!=roots or source_identity()!=manifest['source_identity']:raise DossierError('selection_changed')
  exclusive(attempt/'report.txt',raw);report_sha256=hashlib.sha256(raw).hexdigest()
  code=proc.returncode;ready_roots=outcome['ready_roots'];ready=len(ready_roots)==len(roots);report_complete=True;reason='complete'if code==0 else 'required_evidence_incomplete'
 except Exception as exc:
  if isinstance(exc,DossierError):reason=str(exc)if str(exc)in {'deadline','capacity','cleanup_incomplete','selection_changed','worker_failed'}else 'worker_failed'
  elif isinstance(exc,workset.WorksetError):reason='selection_changed'
  if proc is not None and proc.poll()is None:clean=_stop(proc,stamp,deadline)
 finally:
  phase_name='setup'
  if (attempt/'phase.json').exists():
   phase_record=_read(attempt/'phase.json')
   if _bound(phase_record,manifest)and phase_record.get('phase')in {'validate','correspondence','dedup','local_state','authority','tasks','crm','render','revalidate'}:phase_name=phase_record['phase']
  result={**manifest,'phase':phase_name,'status':'complete'if code==0 else 'failed','ready':ready and code==0,
          'task_context_completeness':'unverified','report_complete':report_complete,'ready_roots':ready_roots,'reason':reason,'cleanup_complete':clean,'elapsed_seconds':time.monotonic()-started,'exit_code':code,'report_sha256':report_sha256}
  _save(attempt/'result.json',result)
  for path in claimed:
   prior=_read(path)
   if not _bound(prior,manifest)or prior.get('status')!='in_progress':raise DossierError('foreign marker')
   _save(path,{**manifest,'task_context_completeness':'unverified','status':'ready'if prior['roots'] and any(_attempt_marker(directory,r,manifest)==path for r in ready_roots) else 'held'if report_complete else 'failed'})
 if code:
  print('Dossier incomplete: '+reason+' during '+phase_name+'; selected conversations remain held.',file=sys.stderr)
 return code


def run(settings,args):
 try:return _supervise(settings,args)
 except Exception:
  context=workset._context(settings)
  if context is not None:_save(Path(context['directory'])/'dossier-context-failure.json',{'nonce':context['nonce'],'owner_uid':context['owner_uid'],'reason':'selection_invalid'})
  print('Dossier incomplete: invalid scheduled evidence; selected conversations remain held.',file=sys.stderr);return 3


def _bounded_crm(settings,contact,deadline,*,command=CRM_COMMAND):
 remaining=min(CRM_SECONDS,deadline-time.monotonic()-1)
 if remaining<=0:return '\n-- CRM unavailable: dossier read deadline --\n'
 payload=json.dumps({'settings':settings.model_dump(mode='json'),'contact':contact}).encode()
 with tempfile.TemporaryFile()as out,tempfile.TemporaryFile()as err:
  proc=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=out,stderr=err)
  try:proc.communicate(payload,timeout=remaining)
  except subprocess.TimeoutExpired:proc.kill();proc.wait(timeout=1);return '\n-- CRM unavailable: auxiliary read deadline --\n'
  out.seek(0);raw=out.read(MAX_BYTES+1)
  if proc.returncode or len(raw)>MAX_BYTES:return '\n-- CRM unavailable: auxiliary read failed --\n'
  return raw.decode('utf-8')

class _BoundedOutput:
 def __init__(self,stream):self.stream=stream;self.size=0
 def write(self,text):
  self.size+=len(text.encode())
  if self.size>MAX_BYTES:raise DossierError('capacity')
  return self.stream.write(text)
 def flush(self):return self.stream.flush()


def _worker(payload,*,settings_factory=None):
 from . import config,cli
 settings=(settings_factory or config.Settings.model_validate)(payload['settings'])
 manifest=payload['manifest'];attempt=Path(payload['attempt_directory']);context=workset._context(settings)
 private(attempt,True)
 if (attempt.parent!=Path(context['directory'])or attempt.name!=manifest['attempt']
     or attempt.resolve()!=attempt or _read(attempt/'request.json')!=manifest
     or _scope(settings,manifest['contact'])!=manifest['roots']or source_identity()!=manifest['source_identity']
     or payload['dedup_days']!=manifest.get('dedup_days',payload['dedup_days'])
     or identity(os.getpid())[0]!=payload['worker_identity']or os.getpgrp()!=os.getpid()):raise DossierError('selection_changed')
 expected_ids={}
 raw=_read(Path(context['directory'])/'discovery.json')['discovery']
 for rows in raw.values():
  for row in rows if isinstance(rows,list)else []:
   if not isinstance(row,dict):continue
   root=workset._root(row);projection=row.get('assignment')
   if root in {r['thread_key']for r in manifest['roots']}and isinstance(projection,dict)and 'current_message_ids'in projection:
    ids=projection['current_message_ids']
    if not isinstance(ids,list)or any(not isinstance(x,str)for x in ids):raise DossierError('selection_changed')
    if root in expected_ids and expected_ids[root]!=set(ids):raise DossierError('selection_changed')
    expected_ids[root]=set(ids)
 state={'phase':'setup','ready_roots':[]}
 def phase(name):
  state['phase']=name;_save(attempt/'phase.json',{**manifest,'phase':name,'worker':payload['worker_identity']});sys.stdout.flush()
 def assessed(assignments,taken,corr_error,fan):
  if set(assignments)!={r['thread_key']for r in manifest['roots']}:raise DossierError('selection_changed')
  for root,ids in expected_ids.items():
   if set(assignments[root].get('current_message_ids',[]))!=ids:raise DossierError('selection_changed')
  state['ready_roots']=[root for root,value in assignments.items()if not taken and not corr_error and fan.complete and value.get('complete')is True and value.get('hold_auto_reply')is False]
 try:
  phase('validate');sys.stdout=_BoundedOutput(sys.stdout)
  code=cli._dossier_report(settings,SimpleNamespace(email=manifest['contact'],dedup_days=payload['dedup_days']),
      selected=manifest['roots'],deadline=payload['work_deadline'],owned_process_group=os.getpid(),phase=phase,
      authority_observer=assessed,crm_printer=lambda s,e:print(_bounded_crm(s,e,payload['work_deadline']),end=''))
  phase('revalidate')
  if _scope(settings,manifest['contact'])!=manifest['roots']:raise DossierError('selection_changed')
  _save(attempt/'worker-result.json',{**manifest,'worker':payload['worker_identity'],'status':'complete','task_context_completeness':'unverified','exit_code':code,'ready_roots':state['ready_roots'],'reason':'complete'if code==0 else 'required_evidence_incomplete'})
  return code
 except Exception:
  _save(attempt/'worker-result.json',{**manifest,'worker':payload['worker_identity'],'status':'failed','ready':False,'reason':'phase_failed','phase':state['phase']});return 3


def main():
 from . import config,cli
 raw=sys.stdin.buffer.read(MAX_BYTES+1)
 if len(raw)>MAX_BYTES:return 3
 try:
  value=json.loads(raw)
  if sys.argv[1:]==['--worker']:return _worker(value)
  if sys.argv[1:]==['--crm-worker']:
   settings=config.Settings.model_validate(value['settings']);sys.stdout=_BoundedOutput(sys.stdout);cli._print_crm_section(settings,value['contact']);return 0
 except Exception:return 3
 return 3
if __name__=='__main__':raise SystemExit(main())
