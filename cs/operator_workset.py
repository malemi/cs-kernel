"""Private scheduled reservations for a bounded ordinary conversation queue."""
from __future__ import annotations

import fcntl
from contextlib import contextmanager
from datetime import datetime, timezone
from email.utils import getaddresses
import hashlib
import json
import os
from pathlib import Path
import re

from .operator_health import identity, private, LIMIT
from .manifest import WORKSET_MAX, WORKSET_DEFAULT


class WorksetError(RuntimeError):
    def __init__(self, message, *, reason='workset_invalid', key=None):
        super().__init__(message)
        self.reason = reason
        self.key = key


def _encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, default=str).encode()


def _hash(value):
    return hashlib.sha256(_encode(value)).hexdigest()


def _timestamp(value):
    try:
        date = value if isinstance(value, datetime) else datetime.fromisoformat(str(value).replace('Z', '+00:00'))
        return (date if date.tzinfo else date.replace(tzinfo=timezone.utc)).timestamp()
    except (TypeError, ValueError, OverflowError):
        return 0.0


def _context(settings, supplied=None):
    try:
        if supplied is None:
            raw = os.environ.get('CS_OPERATOR_HEALTH_CONTEXT')
            if not raw:
                return None
            context = json.loads(raw)
        else:
            context = dict(supplied)
        if context.get('workset_enabled') is not True:
            return None
        directory = Path(context['directory'])
        if not directory.is_absolute() or directory.resolve() != directory:
            raise ValueError('context path differs')
        private(directory, True)
        if not isinstance(context['nonce'], str) or not context['nonce'] or len(context['nonce']) > 256:
            raise ValueError('invalid nonce')
        owner = settings.engine_owner_uid
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError('missing owner')
        if context.get('owner_uid') != owner:
            raise ValueError('context owner differs')
        limit = context.get('workset_limit', getattr(settings, 'operator_workset_limit', WORKSET_DEFAULT))
        if type(limit) is not int or not 1 <= limit <= WORKSET_MAX or limit != getattr(settings, 'operator_workset_limit', WORKSET_DEFAULT):
            raise ValueError('context limit differs')
        pid = os.getpid()
        for _ in range(32):
            row, pid = identity(pid)
            if row == context['supervisor']:
                break
        else:
            raise ValueError('supervisor differs')
        context['owner_uid'] = owner
        return context
    except Exception as exc:
        raise WorksetError('invalid scheduled workset context', reason='context_invalid') from exc


def _read(path):
    private(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        data = stream.read(LIMIT * 2 + 1)
    if len(data) > LIMIT * 2:
        raise ValueError('workset record too large')
    return json.loads(data)


def _write_new(path, value):
    data = _encode(value)
    if len(data) > LIMIT * 2:
        raise ValueError('workset record too large')
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _rows(source, payload):
    typed_inventory = False
    if isinstance(payload, dict):
        # A review also reports unrelated assignment/campaign/freshness work.
        # Its named UNKNOWN roots stay held in discovery; they do not make an
        # independently complete draft inventory unreadable.
        if source == 'tasks' and any(value for key, value in payload.items()
                                   if key.endswith('_error') or key.endswith('_incomplete')):
            raise WorksetError('incomplete source', reason='tasks_inventory_incomplete')
        if source == 'review':
            for key in ('drafts_error', 'drafts_reconcile_error', 'drafts_incomplete'):
                if payload.get(key):
                    raise WorksetError('incomplete source', reason='review_inventory_incomplete', key=key)
            if 'drafts_inventory' in payload:
                from .draft_state import inventory_proof
                actual = inventory_proof(payload.get('mailbox_drafts'), payload.get('drafts'))
                if actual.get('complete') is not True or payload['drafts_inventory'] != actual:
                    raise WorksetError('incomplete source', reason='review_inventory_incomplete',
                                       key='drafts_inventory')
                typed_inventory = True
        for key in ('error', 'errors', 'truncated', 'has_more', 'next_cursor', 'next_page', 'next_page_token', 'drafts_notes'):
            if key == 'drafts_notes' and source == 'review' and typed_inventory:
                continue
            if payload.get(key):
                raise WorksetError('incomplete source', reason='source_marked_incomplete', key=key)
        if payload.get('complete', True) is not True:
            raise WorksetError('incomplete source', reason='source_not_complete')
        rows = payload.get('tasks' if source == 'tasks' else 'drafts')
        if 'total' in payload and (type(payload['total']) is not int or payload['total'] != len(rows or [])):
            raise WorksetError('truncated source', reason='source_total_mismatch')
    else:
        rows = payload if source == 'tasks' else None
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows) or len(rows) > 10000:
        raise WorksetError('unknown source shape', reason='source_shape_invalid')
    return rows


def observe(settings, source, payload, *, complete=True):
    context = _context(settings)
    if context is None:
        return None
    stage = 'source_invalid'
    try:
        if source not in ('tasks', 'review'):
            raise ValueError('unknown source')
        directory = Path(context['directory'])
        stage = 'reservation_read_failed'
        reservation = directory / 'workset-reserved.json'
        if reservation.exists() or reservation.is_symlink():
            record = _read(reservation)
            if record['nonce'] != context['nonce'] or record['owner_uid'] != context['owner_uid']:
                raise WorksetError('foreign reservation', reason='reservation_binding_invalid')
            return None
        if complete is not True:
            raise WorksetError('incomplete source', reason='source_not_complete')
        stage = 'source_shape_invalid'
        _rows(source, payload)
        value = {'nonce': context['nonce'], 'owner_uid': context['owner_uid'], 'source': source,
                 'digest': _hash(payload), 'payload': payload}
        path = directory / ('workset-' + source + '.json')
        stage = 'observation_read_failed'
        if path.exists() or path.is_symlink():
            if _encode(_read(path)) != _encode(value):
                raise WorksetError('source changed before reservation', reason='observation_changed')
        else:
            stage = 'observation_write_failed'
            _write_new(path, value)
    except Exception as exc:
        raise WorksetError('workset observation incomplete or unsafe',
                           reason=exc.reason if isinstance(exc, WorksetError) else stage,
                           key=exc.key if isinstance(exc, WorksetError) else None) from exc


def observation_failure(settings, source, error):
    """Retain bounded diagnostic codes only; never grant inventory authority."""
    reasons = {'workset_invalid', 'context_invalid', 'source_invalid', 'tasks_inventory_incomplete',
               'review_inventory_incomplete', 'source_marked_incomplete', 'source_not_complete',
               'source_total_mismatch', 'source_shape_invalid', 'reservation_read_failed',
               'reservation_binding_invalid', 'observation_read_failed', 'observation_changed',
               'observation_write_failed'}
    reason = error.reason if isinstance(error, WorksetError) else 'workset_invalid'
    record = {'event': 'scheduled_workset_observation_rejected', 'version': 1,
              'source': source if source in ('tasks', 'review') else 'unknown',
              'reason': reason if reason in reasons else 'workset_invalid'}
    keys = {'drafts_error', 'drafts_reconcile_error', 'drafts_incomplete',
            'error', 'errors', 'truncated', 'has_more', 'next_cursor', 'next_page',
            'next_page_token', 'drafts_notes', 'drafts_inventory'}
    record['key'] = error.key if isinstance(error, WorksetError) and error.key in keys else None
    try:
        context = _context(settings)
        if context is not None and source in ('tasks', 'review'):
            _write_new(Path(context['directory']) / ('workset-' + source + '-failure.json'), record)
    except Exception:
        pass  # Diagnostic retention cannot replace or weaken the original refusal.
    return record


def _root(row):
    sources = row.get('sources')
    values = [row.get('thread_key'), row.get('thread_id')]
    if isinstance(sources, dict):
        values.append(sources.get('thread_id'))
    values = [value for value in values if value is not None and value != '']
    if not values or any(not isinstance(value, str) or re.fullmatch(r'<[^<>\s@]+@[^<>\s@]+>', value) is None for value in values):
        return None
    return values[0] if len(set(values)) == 1 else None


def _stable(row, source=None):
    keys = ('id', 'task_id', 'draft_id', 'uid', 'status', 'state', 'verdict', 'updated_at',
            'composed_at', 'composed_iso', 'version', 'sources', 'thread_key', 'thread_id', 'message_id', 'mailbox_id')
    if source == 'tasks':
        keys += ('last_signal_at', 'created_at', 'source_root_state')
    return {key: row[key] for key in keys if key in row}


def _row_addresses(row):
    addresses = set()
    for field in ('email', 'sender', 'from_email', 'contact_email', 'to', 'to_addresses',
                  'to_display', 'recipients', 'cc', 'cc_addresses', 'cc_recipients',
                  'bcc', 'bcc_addresses'):
        raw = row.get(field)
        values = raw if isinstance(raw, (list, tuple)) else [raw]
        for _, address in getaddresses([value for value in values if isinstance(value, str)]):
            if re.fullmatch(r'[^\s@<>]+@[^\s@<>]+', address):
                addresses.add(address.lower())
    return addresses


def _held_by_company(assignment, owner, configured_accounts):
    """A held assignment is this mailbox's own, or its company task names the
    colleague who created it. The engine reports that colleague as the source
    owner, and as the actor once the colleague has closed the task."""
    if not isinstance(assignment, dict):
        return False
    task = assignment.get('task')
    known = {owner, *configured_accounts.values()}
    if isinstance(task, dict):
        known.add(task.get('creator_uid'))
    return all(isinstance(assignment.get(key), str) and assignment[key] in known
               for key in ('actor_uid', 'source_owner_uid'))


def _inventory(discovery, observations, owner, configured_accounts=None, colleagues=()):
    if (not isinstance(discovery, dict) or 'read_incomplete' not in discovery
            or discovery['read_incomplete'] is not None or type(discovery.get('assignment_incomplete')) is not bool
            or not isinstance(discovery.get('local_state_error'), (str, type(None)))
            or any(not isinstance(discovery.get(key), list) for key in ('open', 'resumed', 'human_work', 'assignment_audit'))):
        raise ValueError('discovery incomplete')
    configured_accounts = {} if configured_accounts is None else configured_accounts
    if not isinstance(configured_accounts, dict) or any(not isinstance(value, str) or not value for value in configured_accounts.values()):
        raise ValueError('invalid configured assignment accounts')
    candidates, held, blocked, addresses = {}, [], set(), set()
    colleagues = set(colleagues)
    review = observations['review']
    answered = {(_root(row), row.get('email')) for row in discovery.get('courtesy', []) if row.get('state') == 'answered'}
    fresh = discovery['open'] + discovery['resumed']
    fresh_roots = {_root(row) for row in fresh}
    fresh_contacts = {address for row in fresh for address in _row_addresses({'email': row.get('email')})}
    known, dated, newest, handled, active = set(), set(), {}, {}, set()
    for bucket in ('open', 'resumed', 'human_work', 'assignment_audit', 'handled', 'escalated', 'automatic', 'courtesy'):
        for row in discovery.get(bucket, []):
            root = _root(row)
            if root:
                known.add(root)
                if _timestamp(row.get('last_inbound_date')):
                    dated.add(root)
            for address in _row_addresses({'email': row.get('email')}):
                newest[address] = max(newest.get(address, 0), _timestamp(row.get('last_inbound_date')))
    for row in _rows('review', review):
        if row.get('verdict') == 'overtaken' and not row.get('workset_hold_reasons') and _timestamp(row.get('signal_at')):
            dated.add(_root(row))
            for address in _row_addresses({'to': row.get('to')}):
                newest[address] = max(newest.get(address, 0), _timestamp(row['signal_at']))
    for bucket in ('human_work', 'assignment_audit', 'escalated', 'handled'):
        rows = discovery.get(bucket, [])
        if not isinstance(rows, list):
            raise ValueError('invalid held inventory')
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError('invalid held row')
            assignment = row.get('assignment')
            if assignment is not None and not _held_by_company(assignment, owner, configured_accounts):
                raise ValueError('foreign or malformed held assignment')
            root = _root(row)
            if bucket == 'handled':
                moment = _timestamp(row.get('handled_at'))
                covered = {address: moment for address in _row_addresses({'email': row.get('email')})
                           if moment and address not in fresh_contacts and root not in fresh_roots}
                if not covered:
                    continue
                handled.update(covered)
            if root:
                blocked.add(root)
            if bucket == 'escalated':
                active.update(_row_addresses({'email': row.get('email')}))
            held.append({'thread_key': root, 'reason': bucket, 'source': 'discovery'})
    # Review also sees task-only/draft-only roots and contact ledger entries beyond
    # the discovery window. Never replace a fresh discovery projection with review.
    coverage = review.get('assignment_coverage', {}).get('roots', [])
    candidate_roots = {_root(row) for row in _rows('tasks', observations['tasks'])
                       if row.get('action_required') is not False and row.get('status') not in ('completed', 'closed', 'cancelled')}
    candidate_roots.update(_root(row) for row in _rows('review', review) if row.get('verdict') != 'ready')
    for bucket, rows in [(name, review.get(name, [])) for name in ('human_work', 'assignment_audit', 'assignments')] + [('coverage', coverage)]:
        for row in rows:
            root = _root(row)
            if bucket == 'coverage' and root not in candidate_roots:
                continue
            assignment = row if bucket == 'assignments' else row.get('projection' if bucket == 'coverage' else 'assignment')
            if root and root not in known and root not in blocked and assignment and assignment.get('hold_auto_reply') is True:
                if (not _held_by_company(assignment, owner, configured_accounts)
                        or bucket == 'coverage' and assignment.get('thread_key') != root):
                    raise ValueError('foreign or malformed held assignment')
                blocked.add(root)
                held.append({'thread_key': root, 'reason': 'human_work', 'source': 'review'})
    for row in review.get('escalated', []):
        if isinstance(row.get('owner'), str) and _timestamp(row.get('escalated_at')):
            active.update(_row_addresses({'email': row.get('email')}))
            held.append({'thread_key': None, 'reason': 'escalated', 'source': 'review'})
    for row in review.get('handled_out_of_band', []):
        for address in _row_addresses({'email': row.get('email')}):
            moment = _timestamp(row.get('handled_at'))
            if address not in fresh_contacts and newest.get(address, 0) and newest[address] <= moment:
                handled[address] = moment
    # A second source for the same root may omit its contact; the verified
    # hold still covers the conversation, independent of source ordering.
    for row in discovery['open'] + discovery['resumed'] + _rows('review', review) + _rows('tasks', observations['tasks']):
        if row.get('action_required') is False:
            continue
        root = _root(row)
        contact = _row_addresses({key: row.get(key) for key in ('email', 'contact_email', 'to', 'to_addresses', 'to_display')})
        if root and (contact & active or root not in fresh_roots and root in dated and contact & handled.keys()):
            blocked.add(root)
    def add(row, source, revision):
        root = _root(row)
        if (source == 'tasks' and 'source_root_state' in row
                and (type(row['source_root_state']) is not str or row['source_root_state'] != 'resolved')):
            held.append({'thread_key': root, 'reason': 'unresolved_task_source_root', 'source': source,
                         'identity': str(row.get('id') or row.get('uid') or row.get('task_id') or '')})
            return
        if root is None:
            held.append({'thread_key': None, 'reason': 'missing_exact_root', 'source': source,
                         'identity': str(row.get('id') or row.get('uid') or row.get('task_id') or '')})
            return
        contacts = _row_addresses(row)
        reply_contacts = _row_addresses({key: row.get(key) for key in ('email', 'contact_email', 'to', 'to_addresses', 'to_display')}) or contacts
        if reply_contacts and reply_contacts <= colleagues:
            held.append({'thread_key': root, 'reason': 'colleague_contact', 'source': source})
            return
        if source == 'review' and answered:
            original = next((item for item in review.get('mailbox_drafts', []) if (item.get('mailbox_id'), item.get('id'))
                             == (row.get('mailbox_id'), row.get('draft_id'))), {})
            contacts.update(_row_addresses(original))
        contacts.difference_update(colleagues)
        if source != 'discovery' and contacts and all((root, a) in answered for a in contacts):
            return
        if root in blocked or contacts & addresses:
            held.append({'thread_key': root, 'reason': 'fresh_discovery_hold', 'source': source})
            return
        item = candidates.setdefault(root, {'revisions': [], 'sources': [], 'date': 0.0, 'contacts': []})
        for field in ('email', 'contact_email', 'to', 'to_addresses', 'to_display'):
            raw = row.get(field)
            values = raw if isinstance(raw, list) else [raw]
            for _, address in getaddresses([value for value in values if isinstance(value, str)]):
                if re.fullmatch(r'[^\s@<>]+@[^\s@<>]+', address) and address.lower() not in colleagues:
                    item['contacts'].append(_hash(address.lower()))
        item['revisions'].append(revision)
        if source not in item['sources']:
            item['sources'].append(source)
        date = row.get('last_inbound_date') or row.get('updated_at') or row.get('composed_at')
        if source == 'tasks' and not date:
            date = row.get('last_signal_at') or row.get('created_at')
        item['date'] = max(item['date'], _timestamp(date))
    for row in _rows('review', observations['review']):
        if row.get('workset_hold_reasons'):
            root = _root(row)
            if root:
                blocked.add(root)
            else:
                addresses.update(_row_addresses(row))
            held.append({'thread_key': root, 'reason': 'review_evidence_incomplete', 'source': 'review'})
    for bucket in ('open', 'resumed'):
        rows = discovery.get(bucket, [])
        if not isinstance(rows, list):
            raise ValueError('invalid discovery inventory')
        for row in rows:
            if not isinstance(row, dict) or not isinstance(row.get('_workset_revision'), str) or not re.fullmatch('[0-9a-f]{64}', row['_workset_revision']):
                raise ValueError('missing discovery revision')
            add(row, 'discovery', row['_workset_revision'])
    for source, payload in observations.items():
        for row in _rows(source, payload):
            if source == 'review' and row.get('workset_hold_reasons'):
                continue
            if source == 'review' and row.get('verdict') == 'ready' and _root(row) not in candidates:
                continue
            if source == 'tasks' and (row.get('action_required') is False or row.get('status') in ('completed', 'closed', 'cancelled')):
                continue
            add(row, source, _hash(_stable(row, source)))
    if len(candidates) > 10000:
        raise ValueError('workset capacity exceeded')
    if discovery.get('local_state_error') is not None:
        # The clone's own records say which customers a person took over, which
        # were answered elsewhere and which asked for no mail. Without them any
        # conversation can be one of those: hold them all and say why.
        held.extend({'thread_key': root, 'reason': 'local_state_unreadable', 'source': 'discovery'}
                    for root in sorted(candidates))
        candidates = {}
    for item in candidates.values():
        item['revision'] = _hash(sorted(set(item.pop('revisions'))))
        item['sources'].sort()
    return candidates, held


_DISPOSITIONS = {'assignment_hold', 'draft_prepared', 'task_recorded', 'answered', 'draft_exists', 'needs_review', 'disposition'}


def _digest(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def _digests(values, limit=10000):
    return isinstance(values, list) and len(values) <= limit and all(map(_digest, values)) and len(set(values)) == len(values)


def _validate_cursor(cursor, owner):
    version = cursor['version']
    if (set(cursor) != {'version', 'owner', 'order', 'roots', 'runs'} or type(version) is not int or version not in (1, 2)
            or cursor['owner'] != owner or type(cursor['order']) is not int or cursor['order'] < 0
            or any(not isinstance(cursor[k], dict) or len(cursor[k]) > 10000 for k in ('roots', 'runs'))):
        raise ValueError('invalid cursor')
    for key, row in cursor['roots'].items():
        if (not _digest(key) or not isinstance(row, dict) or not _digest(row['revision'])
                or set(row) != ({'revision', 'order', 'age', 'pending'} if version == 2 else {'revision', 'order'})
                or type(row['order']) is not int or not 0 < row['order'] <= cursor['order']
                or version == 2 and (type(row['age']) is not int or not 0 <= row['age'] <= cursor['order'] or type(row['pending']) is not bool)):
            raise ValueError('invalid cursor roots')
    for key, run in cursor['runs'].items():
        fields = {'digest', 'selected', 'contacts'}
        limit = run['limit'] if version == 2 else 2
        if (not _digest(key) or not isinstance(run, dict) or not _digest(run['digest'])
                or set(run) != (fields | {'limit', 'bound', 'revisions', 'root_contacts', 'started', 'completed'} if version == 2 else fields)
                or type(limit) is not int or not 1 <= limit <= WORKSET_MAX or not _digests(run['selected'], limit) or not _digests(run['contacts'])):
            raise ValueError('invalid cursor runs')
        if version == 2 and (type(run['bound']) is not bool or set(run['revisions']) != set(run['selected']) or not all(map(_digest, run['revisions'].values()))
                or set(run['root_contacts']) != set(run['selected']) or not all(map(_digests, run['root_contacts'].values()))
                or sorted({v for values in run['root_contacts'].values() for v in values}) != sorted(run['contacts'])
                or not _digests(run['started'], limit) or not set(run['started']) <= set(run['selected'])
                or not isinstance(run['completed'], dict) or not set(run['completed']) <= set(run['started'])
                or not all(isinstance(v, str) and v in _DISPOSITIONS for v in run['completed'].values())):
            raise ValueError('invalid attempt records')
    return cursor


def _cursor_path(directory):
    path = directory / 'cursor-v2.json'
    return path if path.exists() or path.is_symlink() else directory / 'cursor.json'


@contextmanager
def _cursor_lock(settings):
    base = Path(settings.state_dir)
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    if base.is_symlink() or base.resolve() != base or base.stat().st_uid != os.getuid():
        raise ValueError('unsafe state directory')
    directory = base / 'operator-workset'
    directory.mkdir(mode=0o700, exist_ok=True)
    private(directory, True)
    lock = directory / 'lock'
    fd = os.open(lock, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    with os.fdopen(fd, 'r+b') as stream:
        private(lock)
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield directory


def _save_cursor(directory, cursor):
    temporary = directory / ('cursor-' + os.urandom(12).hex())
    _write_new(temporary, cursor)
    os.replace(temporary, directory / 'cursor-v2.json')
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _choose(cursor, candidates, protected, limit):
    """Keep first-wait age independent of metadata and actual service order."""
    roots = cursor['roots']
    fresh = {root for root, item in candidates.items() if roots.get(_hash(root), {}).get('revision') != item['revision']}
    for root in sorted(candidates, key=lambda root: (candidates[root]['date'], root)):
        key = _hash(root)
        if key not in roots or roots[key].get('age') == 0:
            cursor['order'] += 1
            roots[key] = dict(revision=candidates[root]['revision'], order=cursor['order'], age=cursor['order'], pending=False)
        roots[key]['revision'] = candidates[root]['revision']
    queue = sorted(candidates, key=lambda root: (roots[_hash(root)]['order'], root))
    chosen = []
    def take(rows, reason, count=1):
        chosen.extend((root, reason) for root in rows[:min(count, limit - len(chosen))])
    def remaining():
        return [root for root in queue if root not in {r for r, _ in chosen}]
    if limit > 1:
        take([root for root in queue if roots[_hash(root)]['pending']], 'unworked_reservation', limit)
        take([root for root in remaining() if root not in protected] or remaining(), 'waiting_order')
        take([root for root in remaining() if root in protected], 'protected_fixture')
        take(sorted((root for root in remaining() if root in fresh), key=lambda root: (candidates[root]['date'], root), reverse=True), 'newest_revision')
    take(remaining(), 'waiting_order', limit)
    for root, _ in chosen:
        roots[_hash(root)]['pending'] = True
    return chosen


def reserve(settings, discovery):
    context = _context(settings)
    if context is None:
        return None
    try:
        directory = Path(context['directory'])
        observations = {}
        for source in ('tasks', 'review'):
            record = _read(directory / ('workset-' + source + '.json'))
            if (record['nonce'] != context['nonce'] or record['owner_uid'] != context['owner_uid']
                    or record['source'] != source or record['digest'] != _hash(record['payload'])):
                raise ValueError('foreign source')
            observations[source] = record['payload']
        candidates, held = _inventory(discovery, observations, context['owner_uid'], getattr(settings, 'account_map', {}), getattr(settings, 'colleague_address_set', set()))
        digest = _hash([discovery, observations])
        limit = context.get('workset_limit', getattr(settings, 'operator_workset_limit', WORKSET_DEFAULT))
        with _cursor_lock(settings) as cursor_dir:
            path = _cursor_path(cursor_dir)
            owner = _hash(context['owner_uid'])
            cursor = _validate_cursor(_read(path), owner) if path.exists() or path.is_symlink() else {'version': 2, 'owner': owner, 'order': 0, 'roots': {}, 'runs': {}}
            if cursor['version'] == 1:
                cursor.update(version=2, runs={})
                for row in cursor['roots'].values():
                    row.update(age=row['order'], pending=False)
            run = _hash(context['nonce'])
            previous = cursor['runs'].get(run)
            if previous is not None:
                if previous['digest'] != digest or previous['limit'] != limit or previous['bound'] != ('workset_limit' in context):
                    raise ValueError('same-run inventory changed')
                selected = previous['selected']
            else:
                from .operational_fixture import discovered_roots
                protected = discovered_roots(settings, discovery.get('operational_fixture_discovery', []))
                chosen = [root for root, _ in _choose(cursor, candidates, protected, limit)]
                selected = [_hash(root) for root in chosen]
                cursor['runs'][run] = {'digest': digest, 'selected': selected, 'limit': limit, 'bound': 'workset_limit' in context,
                    'revisions': {_hash(root): candidates[root]['revision'] for root in chosen}, 'started': [], 'completed': {},
                    'root_contacts': {_hash(root): sorted(set(candidates[root]['contacts'])) for root in chosen},
                    'contacts': sorted({contact for root in chosen for contact in candidates[root]['contacts']})}
                _validate_cursor(cursor, owner)
                _save_cursor(cursor_dir, cursor)
            mapping = {_hash(root): root for root in candidates}
            if any(key not in mapping for key in selected):
                raise ValueError('reservation inventory differs')
            chosen = [mapping[key] for key in selected]
            result = {'complete': True, 'limit': limit,
                      'selected': [{'thread_key': root, 'revision': candidates[root]['revision'], 'sources': candidates[root]['sources']} for root in chosen],
                      'deferred': [{'thread_key': root, 'reason': 'workset_limit', 'sources': candidates[root]['sources']} for root in sorted(candidates) if root not in chosen],
                      'held': held}
            receipt = {'nonce': context['nonce'], 'owner_uid': context['owner_uid'], 'digest': digest,
                       'selected': selected, 'contacts': cursor['runs'][run]['contacts']}
            marker = directory / 'workset-reserved.json'
            if marker.exists() or marker.is_symlink():
                if _read(marker) != receipt:
                    raise ValueError('reservation receipt differs')
            else:
                _write_new(marker, receipt)
            from .observability_producers import emit as diagnostic_emit
            diagnostic_emit(settings, 'discovery', 'result', complete=True, pending_count=len(candidates), count=len(held))
            for selected_row in result['selected']:
                diagnostic_emit(settings, 'selection', 'result', reason='none', root_id=selected_row['thread_key'], request_revision=selected_row['revision'])
            for deferred_row in result['deferred']:
                diagnostic_emit(settings, 'selection', 'deferred', reason='none', root_id=deferred_row['thread_key'], request_revision=candidates[deferred_row['thread_key']]['revision'])
            for held_row in held:
                diagnostic_emit(settings, 'authority', 'held', reason='policy-hold' if held_row.get('reason') in {'human_work','escalated','handled','fresh_discovery_hold','colleague_contact'} else 'incomplete-input', root_id=held_row.get('thread_key'))
            return result
    except Exception as exc:
        raise WorksetError('workset reservation incomplete or unsafe') from exc


def _reservation(settings, context=None):
    if context is None:
        context = _context(settings)
    if context is None:
        return None
    try:
        record = _read(Path(context['directory']) / 'workset-reserved.json')
        base = Path(settings.state_dir)
        if base.is_symlink() or base.resolve() != base or base.stat().st_uid != os.getuid():
            raise ValueError('unsafe state directory')
        directory = base / 'operator-workset'
        private(directory, True)
        cursor = _validate_cursor(_read(_cursor_path(directory)), _hash(context['owner_uid']))
        run = cursor['runs'][_hash(context['nonce'])]
        limit = run.get('limit', 2)
        if (run.get('bound', False) != ('workset_limit' in context)
                or ('workset_limit' in context and (cursor['version'] != 2 or context['workset_limit'] != limit))
                or record['nonce'] != context['nonce'] or record['owner_uid'] != context['owner_uid']
                or any(record[key] != run[key] for key in ('digest', 'selected', 'contacts'))
                or not isinstance(record['selected'], list) or len(record['selected']) > limit
                or not isinstance(record['contacts'], list)):
            raise ValueError('foreign reservation')
        return record
    except Exception as exc:
        raise WorksetError('scheduled workset reservation missing or unsafe') from exc


def _mark(settings, record, *, root=None, contact=None, reason=None, effect=False):
    if record is None:
        return
    try:
        context = _context(settings)
        with _cursor_lock(settings) as directory:
            cursor = _validate_cursor(_read(_cursor_path(directory)), _hash(context['owner_uid']))
            if cursor['version'] == 1 and 'workset_limit' not in context:
                return  # Historical receipt verification only.
            run = cursor['runs'][_hash(context['nonce'])]
            if any(record[key] != run[key] for key in ('digest', 'selected', 'contacts')):
                raise ValueError('reservation changed')
            keys = [_hash(root)] if root is not None else [key for key, values in run['root_contacts'].items() if _hash(contact.lower()) in values]
            if root is None and len(keys) != 1:
                return  # Contact-wide evidence does not start individual sibling conversations.
            changed = False
            for key in keys:
                row = cursor['roots'][key]
                if key not in run['selected'] or row['revision'] != run['revisions'][key]:
                    raise ValueError('revision changed')
                if reason is None and (key not in run['started'] or effect):
                    # Even if the host batches preliminary reads, the root that
                    # reaches an effect attempt must yield its next fair turn.
                    cursor['order'] += 1
                    row.update(order=cursor['order'], pending=False)
                    if key not in run['started']:
                        run['started'].append(key)
                    changed = True
                elif reason is not None and key not in run['completed']:
                    if reason not in _DISPOSITIONS or key not in run['started']:
                        raise ValueError('disposition lacks attempt')
                    row['age'] = 0
                    run['completed'][key] = reason
                    changed = True
            if changed:
                _save_cursor(directory, cursor)
    except Exception as exc:
        raise WorksetError('scheduled attempt cannot be recorded') from exc


def _task_reservation(settings, root):
    context = _context(settings)
    if context is None:
        return None
    path = Path(context['directory']) / 'workset-reserved.json'
    if not path.exists() and not path.is_symlink():
        return None
    record = _reservation(settings, context)
    return record if _hash(root) in record['selected'] else None


def mark_task(settings, root):
    _mark(settings, _task_reservation(settings, root), root=root, effect=True)


def complete_root(settings, root, reason='disposition', *, source_id=None):
    """Record independently proven service; never write a human assignment."""
    record = _task_reservation(settings, root) if reason == 'task_recorded' else _reservation(settings)
    if reason == 'task_recorded' and record is not None:
        rows, _ = _verified_selection(settings)
        discovery = _read(Path(_context(settings)['directory']) / 'discovery.json')['discovery']
        if root not in {row['thread_key'] for row in rows} or not any(
                row.get('thread_key') == root and isinstance(row.get('assignment'), dict) and source_id in (row['assignment'].get('current_message_ids') or [])
                for bucket in ('open', 'resumed') for row in discovery[bucket]):
            return  # A task receipt alone does not establish current inbound coverage.
    _mark(settings, record, root=root, reason=reason)


def require_root(settings, thread_key, *, effect=False):
    record = _reservation(settings)
    if record is not None and (not isinstance(thread_key, str)
            or re.fullmatch(r'<[^<>\s@]+@[^<>\s@]+>', thread_key) is None
            or _hash(thread_key) not in record['selected']):
        raise WorksetError('conversation is outside the scheduled workset')
    _mark(settings, record, root=thread_key, effect=effect)


class OutsideSelectedWorkset(WorksetError):
    """Only a validated read exclusion carries source-bound business evidence."""
    def __init__(self, value):
        super().__init__('contact is outside the scheduled workset', reason='outside_selected_workset')
        self.value = value


def require_contact(settings, email, *, typed_exclusion=False):
    record = _reservation(settings)
    if record is not None and (not isinstance(email, str)
            or re.fullmatch(r'[^\s@<>]+@[^\s@<>]+', email) is None
            or _hash(email.lower()) not in record['contacts']):
        if typed_exclusion:
            from .operator_read_outcomes import outside_workset_value
            context = _context(settings)
            raw = (Path(context['directory']) / 'workset-reserved.json').read_bytes()
            value = {'version':1,'kind':'outside_selected_workset','reason':'OUTSIDE_SELECTED_WORKSET',
                     'owner_uid':settings.engine_owner_uid,'nonce':context['nonce'],'contact':email.lower(),
                     'reservation':record,'reservation_sha256':hashlib.sha256(raw).hexdigest(),
                     'cursor_run':{k:record[k] for k in ('digest','selected','contacts')}}
            scope = {'kind':'outside_selected_workset','contact':email.lower()}
            if outside_workset_value(value, scope, settings.engine_owner_uid, context):
                raise OutsideSelectedWorkset(value)
        raise WorksetError('contact is outside the scheduled workset')
    _mark(settings, record, contact=email)


def _verified_selection(settings, context=None, child_identity=None, *, evidence=False):
    context = _context(settings, context)
    if context is None:
        raise WorksetError('scheduled reservation required', reason='selection_invalid')
    try:
        from .operator_inventory_view import read_private
        def read(path):
            return json.loads(read_private(path))
        directory = Path(context['directory'])
        reservation = _reservation(settings, context)
        if reservation != read(directory / 'workset-reserved.json'):
            raise ValueError('reservation changed')
        cursor = _validate_cursor(read(_cursor_path(Path(settings.state_dir) / 'operator-workset')), _hash(context['owner_uid']))
        run = cursor['runs'][_hash(context['nonce'])]
        limit = run.get('limit', 2)
        if any(reservation[key] != run[key] for key in ('digest', 'selected', 'contacts')):
            raise ValueError('cursor changed')
        raw = read(directory / 'discovery.json')
        ancestry = raw['ancestry']
        if (set(raw) != {'nonce', 'owner_uid', 'ancestry', 'exit_code', 'output_sha256', 'discovery'}
                or not isinstance(ancestry, list) or any(not isinstance(row, dict)
                    or set(row) != {'pid', 'started_ticks'}
                    or any(type(v) is not int or v <= 0 for v in row.values()) for row in ancestry)):
            raise ValueError('invalid discovery identity')
        if (raw['owner_uid'] != context['owner_uid'] or raw['nonce'] != context['nonce']
                or type(raw['exit_code']) is not int or raw['exit_code'] not in (0, 3)
                or not isinstance(ancestry, list) or not 3 <= len(ancestry) <= 32
                or ancestry[-1] != context['supervisor']):
            raise ValueError('foreign discovery')
        chain, pid = [], os.getpid()
        for _ in range(32):
            row, pid = identity(pid)
            chain.append(row)
            if row == context['supervisor']:
                break
        else:
            raise ValueError('foreign process')
        native_child = ancestry[-2]
        if child_identity is not None:
            if (child_identity != native_child
                    or any(type(value) is not int for value in child_identity.values())):
                raise ValueError('discovery child differs')
        if native_child not in chain[:-1] and not (
                child_identity == native_child and chain[0] == context['supervisor']):
            raise ValueError('foreign native child')
        discovery = raw['discovery']
        output = (json.dumps(discovery, ensure_ascii=False, indent=2, default=str) + '\n').encode()
        if len(output) > LIMIT or hashlib.sha256(output).hexdigest() != raw['output_sha256']:
            raise ValueError('discovery bytes changed')
        observations = {}
        for source in ('tasks', 'review'):
            item = read(directory / ('workset-' + source + '.json'))
            if (item['nonce'] != context['nonce'] or item['owner_uid'] != context['owner_uid']
                    or item['source'] != source or item['digest'] != _hash(item['payload'])):
                raise ValueError('foreign observation')
            observations[source] = item['payload']
        original = dict(discovery)
        public = original.pop('triage_workset')
        if reservation['digest'] != _hash([original, observations]):
            raise ValueError('discovery revision changed')
        candidates, held = _inventory(original, observations, context['owner_uid'], getattr(settings, 'account_map', {}), getattr(settings, 'colleague_address_set', set()))
        mapping = {_hash(root): root for root in candidates}
        selected = reservation['selected']
        if (not isinstance(selected, list) or not 1 <= len(selected) <= limit
                or len(set(selected)) != len(selected) or any(key not in mapping for key in selected)):
            raise ValueError('selected roots changed')
        roots = [mapping[key] for key in selected]
        expected = {'complete': True, 'limit': limit,
            'selected': [{'thread_key': root, 'revision': candidates[root]['revision'],
                          'sources': candidates[root]['sources']} for root in roots],
            'deferred': [{'thread_key': root, 'reason': 'workset_limit', 'sources': candidates[root]['sources']}
                         for root in sorted(candidates) if root not in roots], 'held': held}
        if (not isinstance(public, dict) or public.get('complete') is not True
                or type(public.get('limit')) is not int or public['limit'] != limit or public != expected):
            raise ValueError('published selection changed')
        contacts = sorted({contact for root in roots for contact in candidates[root]['contacts']})
        if reservation['contacts'] != contacts:
            raise ValueError('contact associations changed')
        for root in roots:
            if cursor['roots'][_hash(root)]['revision'] != candidates[root]['revision']:
                raise ValueError('cursor revision changed')
        if evidence:
            return expected['selected'], candidates, (original, observations)
        return expected['selected'], candidates
    except Exception as exc:
        raise WorksetError('scheduled selection missing or changed', reason='selection_invalid') from exc


def selected_root(settings, position, *, context=None, child_identity=None):
    if type(position) is not int or not 1 <= position <= WORKSET_MAX:
        raise WorksetError('invalid scheduled selection position', reason='selection_invalid')
    if (context is None) != (child_identity is None):
        raise WorksetError('incomplete scheduled selection identity', reason='selection_invalid')
    rows, _ = _verified_selection(settings, context, child_identity)
    if position > len(rows):
        raise WorksetError('scheduled selection position unavailable', reason='selection_invalid')
    root = rows[position - 1]['thread_key']
    if context is None:
        require_root(settings, root)
    return root


def selected_contact_roots(settings, email):
    """Resolve admitted scheduled roots/revisions; never return action authority."""
    if not isinstance(email, str) or re.fullmatch(r'[^\s@<>]+@[^\s@<>]+', email) is None:
        raise WorksetError('invalid scheduled contact', reason='selection_invalid')
    rows, candidates = _verified_selection(settings)
    requested = _hash(email.lower())
    result = [row for row in rows if requested in candidates[row['thread_key']]['contacts']]
    if not result:
        raise WorksetError('contact outside selected roots', reason='selection_invalid')
    return result
