"""Diagnostic receipts for failed scheduled reads, without granting reading credit."""
from itertools import groupby
import json
import os
from pathlib import Path
import re
import shlex
import sys

from .agent_run import AGENT_METHODS
from .manifest import WORKSET_MAX
from .operator_read_outcomes import _PREFIXES, context

READS = {'whoami', 'config', 'unanswered', 'review', 'thread', 'contacted', 'history',
         'dossier', 'business', 'ask', 'plan', 'standing-instructions', 'accounts',
         'memory', 'drive', '--version'}


def parts(command):
    """Recognize literal CLI segments, including stderr redirection."""
    if not isinstance(command, str) or any(c in command for c in ('\r', '$(', '`')):
        return []
    def logical_line(match):
        value = match[0]
        if value == '\n':
            return '\n;'  # Preserve the newline that terminates shell comments.
        if value.startswith(("'", '#')):
            return value
        return re.sub(r'\\[\s\S]', lambda escape: '' if escape[0] == '\\\n' else escape[0], value)
    if '\n' in command:
        command = re.sub(r"""'[^']*'|"(?:\\[\s\S]|[^"\\])*"|\\[\s\S]|(?<![^;\s|&])#[^\n]*|\n""", logical_line, command)
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        words = list(lexer)
    except (ValueError, TypeError):
        return []
    result = []
    for separator, group in groupby(words, lambda word: word in ('&&', '||', ';', '|', '&')):
        if separator:
            continue
        words = list(group)
        if words[-3:] == ['2', '>&', '1']:
            words = words[:-3]
        prefix = next((p for p in (*_PREFIXES, ['python','-m','cs'], ['python3','-m','cs']) if words[:len(p)] == p), ())
        result.append(words[len(prefix):] if prefix else [] if words == ['true'] else None)
    return result


def rpc_positionals(argv):
    positional, arguments = [], iter(argv[1:])
    for word in arguments:
        if word == '--':
            positional.extend(arguments)
            break
        flag, equal, _ = word.partition('=')
        if len(flag) >= 3 and '--timeout'.startswith(flag):
            if not equal:
                next(arguments, None)
        else:
            positional.append(word)
    return positional


def read(argv):
    if argv[:1] == ['rpc']:
        return next(iter(rpc_positionals(argv)), None) in AGENT_METHODS
    return bool(argv) and (argv[0] in READS or
        argv[0] == 'tasks' and not {'create', 'close'}.intersection(argv) or
        argv[:2] in (['assignment', 'status'], ['campaign', 'pending'], ['campaign', 'list'],
                     ['campaign', 'packs'], ['cron', 'status'], ['llm', 'models']) or argv[0] == 'catchup' and '--check' in argv or
        argv[:2] == ['campaign', 'mark'] and len(argv) == 3 or argv in (['handled'], ['escalated']))


def unaccount(argv):
    while argv and len(flag := argv[0].split('=', 1)[0]) >= 3 and '--account'.startswith(flag):
        argv = argv[1 if '=' in argv[0] else 2:]
    return argv


def target(value):
    if isinstance(value, str) and re.fullmatch(r'<[^<>\s@]+@[^<>\s@]+>|[^<>\s@]+@[^<>\s@]+', value):
        return value if value.startswith('<') else value.lower()
    return value if value in tuple(f'selected:{i}' for i in range(1, WORKSET_MAX + 1)) else None


def last_option(argv, flag):
    argv = argv[:argv.index('--')] if '--' in argv else argv
    for index in range(len(argv)-1, -1, -1):
        option, equal, value = argv[index].partition('=')
        if len(option) >= 3 and flag.startswith(option):
            return value if equal else argv[index+1] if index+1 < len(argv) else None


def conversation(argv):
    if argv[:1] == ['rpc']:
        positional = rpc_positionals(argv)
        if positional[:1] not in (['emails.list_by_thread'], ['emails.search']):
            return None
        try:
            value = json.loads(positional[1])
            return target(value.get('thread_id') or value.get('query')) if isinstance(value, dict) else None
        except (ValueError, IndexError):
            return None
    if argv[:2] == ['assignment', 'status']:
        try:
            slot = int(last_option(argv, '--selected') or 0)
        except ValueError:
            slot = 0
        return f'selected:{slot}' if 1 <= slot <= WORKSET_MAX else next((target(word) for word in argv[2:] if word.startswith('<')), None)
    for flag in ('--thread-id', '--email'):
        value = last_option(argv, flag)
        if value is not None:
            return target(value)
    if argv[0] in ('thread', 'contacted', 'history', 'dossier', 'business', 'handled', 'escalated'):
        return next((target(word) for word in argv[1:] if target(word)), None)
    return None


def receipt(argv, code, reason=None):
    return {'command': argv[0], 'conversation': conversation(argv), 'exit_code': code,
            'reason': reason or ('read_refused' if code == 3 else 'read_failed')}


def cli_failure(argv, code):
    argv = unaccount(argv)
    if code and type(code) is not int:
        code = 1
    if not code or not read(argv) or not os.environ.get('CS_OPERATOR_HEALTH_CONTEXT'):
        return
    from .operator_workset import _write_new
    try:
        directory = Path(context()['directory'])
        _write_new(directory / f'read-failure-{os.getpid()}.json', receipt(argv, code))
    except (OSError, ValueError, KeyError, TypeError):
        print('operator: read failure receipt unavailable', file=sys.stderr)


def assess(events, proofs, directory):
    """Return read tool errors that may be tolerated and any unproved related effect."""
    from .operator_workset import _read, _write_new, _root, _row_addresses
    uses, failed, proven, effects, background_tools = {}, [], set(), set(), set()
    observations = [p for p in proofs if p['kind'] in ('assignment_hold', 'contacted_absent', 'history_absent')]
    joined = {p['tool_use_id'] for p in observations}
    method_refusals = {p['tool_use_id'] for p in proofs if p['kind'] == 'method_refused'}
    denied = {e.get('tool_use_id') for e in events if e.get('subtype') == 'permission_denied'}
    for event in events:
        if event.get('subtype') == 'task_notification' and event.get('status') == 'failed' and event.get('tool_use_id') in background_tools:
            tool = event['tool_use_id']
            failed.extend((tool, receipt(a, None)) for a in uses[tool][0] if a)
        message = event.get('message')
        for block in (message.get('content') or []) if isinstance(message, dict) else []:
            if not isinstance(block, dict):
                continue
            if block.get('type') == 'tool_use' and block.get('name') == 'Bash':
                args = block.get('input') or {}
                commands = [unaccount(a) if a is not None else None for a in parts(args.get('command', ''))]
                if block.get('id') not in method_refusals:
                    effects.update(conversation(a) for a in commands if a and not read(a))
                if commands and all(a == [] or a and read(a) for a in commands):
                    uses[block.get('id')] = (commands, args.get('run_in_background'))
            elif block.get('type') == 'tool_result' and block.get('tool_use_id') in uses:
                tool = block['tool_use_id']
                commands, background = uses[tool]
                if block.get('is_error') and tool not in joined:
                    match = re.match(r'Exit code (\d+)\n', str(block.get('content', '')))
                    reason = ('permission_denied' if tool in denied else 'outside_selected_workset'
                              if 'outside selected workset' in str(block.get('content')) else None)
                    failed.extend((tool, receipt(a, int(match[1]) if match else None, reason)) for a in commands if a)
                elif background or isinstance(event.get('tool_use_result'), dict) and event['tool_use_result'].get('backgroundTaskId'):
                    background_tools.add(tool)
                elif len(commands) == 1 and commands[0] and (tool in joined or block.get('content')):
                    proven.add(conversation(commands[0]))
    typed_pids = {p.get('transport', {}).get('cli_identity', {}).get('pid') for p in observations}
    for path in directory.glob('read-failure-*.json'):
        try:
            row = _read(path)
            if (int(path.stem.rsplit('-', 1)[1]) not in typed_pids and isinstance(row, dict)
                    and (row.get('conversation') is None or target(row.get('conversation')))
                    and not any(row.get('command') == r['command'] and row.get('conversation') == r['conversation']
                                and row.get('exit_code') == r['exit_code'] for _, r in failed)):
                failed.append((None, row))
        except (OSError, ValueError, TypeError):
            continue
    try:
        discovery = _read(directory / 'discovery.json')['discovery']
        slots = {f'selected:{i}': row['thread_key'] for i, row in enumerate(discovery.get('triage_workset', {}).get('selected', []), 1)}
        proven = {slots.get(key, key) for key in proven}
        for _, row in failed:
            row['conversation'] = slots.get(row.get('conversation'), row.get('conversation'))
        explicit_effects = effects.copy()
        for bucket in ('open', 'resumed', 'human_work', 'handled', 'escalated'):
            for row in discovery.get(bucket, []):
                root, addresses = _root(row), _row_addresses(row)
                if root in explicit_effects or addresses.intersection(explicit_effects):
                    effects.update(addresses | ({root} if root else set()))
    except (OSError, ValueError, TypeError, KeyError):
        pass
    notices = [dict(row, tool_use_id=tool) for tool, row in failed]
    notices.extend(dict(command='rpc', conversation=None, reason='method_refused', exit_code=p['exit_code'],
                        method=p['scope']['method'], tool_use_id=p['tool_use_id']) for p in proofs if p['kind'] == 'method_refused')
    if notices:
        _write_new(directory / 'read-notices.json', notices)
        print(f'operator: {len(notices)} read failure receipt(s); private report {directory / "read-notices.json"}', flush=True)
    conflict = any(row.get('conversation') and row['conversation'] not in proven and
                   (row['conversation'] in effects or None in effects or row['conversation'].startswith('selected:') and effects) for _, row in failed)
    return {tool for tool, _ in failed if tool}, conflict
