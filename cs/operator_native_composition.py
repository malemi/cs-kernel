"""Validate complete known-producer Bash metadata without rewriting native events."""

import hashlib
import json
import re
import shlex


# The fields of the start event that the proof reads; every segment must repeat them.
INIT_KEYS = ('session_id', 'cwd', 'claude_code_version', 'permissionMode')
# The only system events, besides the run's hooks, that carry proof.
PROOF_SUBTYPES = ('init', 'permission_denied', 'background_tasks_changed', 'task_started',
                  'task_updated', 'task_notification')


class _Refusal(ValueError):
    def __init__(self, reason):
        super().__init__('Unsupported native composition')
        self.reason = reason


def rejection(events, producer):
    """Explain a refusal using bounded codes, never event values or payloads."""
    try:
        _composition(events, producer)
        return None
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError) as exc:
        index, kind, subtype = None, 'unknown', None
        trace = exc.__traceback__
        while trace:
            if trace.tb_frame.f_code.co_name == '_composition':
                local = trace.tb_frame.f_locals
                index = local.get('index')
                event = local.get('event')
                if isinstance(event, dict):
                    if event.get('type') in ('system', 'assistant', 'user', 'result'):
                        kind = event['type']
                    if event.get('subtype') in (*PROOF_SUBTYPES, 'success'):
                        subtype = event['subtype']
            trace = trace.tb_next
        return {'reason': exc.reason if isinstance(exc, _Refusal) else 'native_shape_invalid',
                'event_index': index if type(index) is int else None,
                'event_type': kind, 'event_subtype': subtype}


def composition(events, producer):
    """Return original terminal and bounded version-two evidence, or refuse."""
    try:
        return _composition(events, producer)
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
        return None


def _composition(events, producer):
    from .operator_discovery_receipt import CLAUDE_SHA256, CLAUDE_VERSION, COMMAND
    from .operator_native_lifecycle import continuation
    from .operator_read_outcomes import command_scope

    def require(value, reason='native_composition_invalid'):
        if not value:
            raise _Refusal(reason)

    def identity(value):
        require(isinstance(value, str) and bool(value))
        return value

    def digest(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
            ensure_ascii=True, allow_nan=False).encode()).hexdigest()

    require(isinstance(producer, dict) and set(producer) == {
        'path', 'version', 'sha256', 'file_identity', 'child_identity'})
    require(producer['version'] == CLAUDE_VERSION and producer['sha256'] == CLAUDE_SHA256)
    require(identity(producer['path']).startswith('/') and
            producer['path'].endswith('/versions/' + CLAUDE_VERSION) and
            '..' not in producer['path'].split('/'))
    require(isinstance(producer['file_identity'], list) and len(producer['file_identity']) == 5 and
            all(type(v) is int and v >= 0 for v in producer['file_identity']) and
            all(v > 0 for v in producer['file_identity'][1:]))
    child = producer['child_identity']
    require(isinstance(child, dict) and set(child) == {'pid', 'started_ticks'} and
            all(type(v) is int and v > 0 for v in child.values()))
    def business(command):
        """A `cs` command that the engine boundary does not itself refuse."""
        try:
            words = shlex.split(command)
        except (ValueError, TypeError):
            return False
        canonical = (words[:3] in (['.venv/bin/python', '-m', 'cs'],
            ['.venv/bin/python3', '-m', 'cs']) or words[:1] in (['.venv/bin/cs'], ['cs']))
        from .operator_read_notices import parts, read, unaccount
        segments = parts(command)
        return canonical and (command_scope(command) or {}).get('kind') != 'method_refused' and not (
            segments and all(a == [] or a and read(unaccount(a)) for a in segments))

    require(isinstance(events, list) and bool(events))
    from .operator_native_hooks import hook_indices, own_hook
    hooks = hook_indices(events)
    first = next(e for e in events if e.get('type') == 'system' and e.get('subtype') == 'init')
    require(first.get('claude_code_version') == CLAUDE_VERSION)
    session = identity(first['session_id'])
    uuids, tools, results, errored, tasks, runs = set(), {}, set(), set(), {}, set()
    advertised, callbacks, completed, removed = {}, [], [], []
    active, inits, terminals, origin, terminal = False, 0, 0, None, None
    old_schema = True
    denials = {}
    for index, event in enumerate(events):
        require(isinstance(event, dict) and event.get('session_id', session) == session)
        kind = event.get('type')
        subtype = event.get('subtype')
        proof_event = (kind in ('assistant', 'user', 'result') or kind == 'system' and
                       (subtype in PROOF_SUBTYPES or index in hooks and own_hook(event)))
        if proof_event:
            require(event.get('session_id') == session)
            uuid = identity(event['uuid'])
            require(uuid not in uuids)
            uuids.add(uuid)
        if index in hooks or not proof_event:
            removed.append({'index': index, 'kind': subtype if kind == 'system' else kind})
            old_schema = False
            continue
        if kind == 'system':
            if subtype == 'init':
                require(not active and all(event.get(k) == first.get(k) for k in INIT_KEYS))
                if inits:
                    require(callbacks and not advertised)
                    origin = callbacks.pop(0)
                active = True
                inits += 1
                continue
            require(inits > 0)
            removal = {'index': index, 'kind': subtype}
            if subtype == 'permission_denied':
                require(len(denials) < 16, 'nonexecution_denial_limit')
                tool = identity(event['tool_use_id'])
                require(active and tool in tools and tool not in results and tool not in denials)
                require(not any(t['tool_use_id'] == tool for t in tasks.values()))
                command = None
                if tools[tool]['name'] == 'Bash':
                    command = tools[tool]['input']['command']
                    require(isinstance(command, str) and bool(command), 'nonexecution_command_invalid')
                    require(not business(command), 'canonical_business_denial')
                denials[tool] = dict(tool_use_id=tool,
                    command_sha256=None if command is None else hashlib.sha256(command.encode()).hexdigest(),
                    denial_index=index, result_index=None,
                    reason_type=event.get('decision_reason_type'), non_execution_kind=None,
                    execution_credit=False)
                continue
            if subtype == 'background_tasks_changed':
                listing = event['tasks']
                require(isinstance(listing, list))
                next_listing = {}
                for row in listing:
                    tid, run = identity(row['task_id']), identity(row['run_id'])
                    require(row.get('task_type') == 'local_bash' and tid not in next_listing and
                            run not in next_listing.values())
                    if tid in tasks:
                        require(tasks[tid]['run_id'] == run and tasks[tid]['state'] != 'notified')
                    else:
                        require(active and run not in runs)
                    next_listing[tid] = run
                require(next_listing != advertised)
                require(all(tid in tasks for tid in advertised))
                require(all(t['state'] == 'notified' or next_listing.get(tid) == t['run_id']
                            for tid, t in tasks.items() if t['kind'] != 'foreground' or tid in advertised))
                advertised = next_listing
            elif subtype == 'task_started':
                require(active and event.get('task_type') == 'local_bash')
                tid, run, tool = (identity(event[k]) for k in ('task_id', 'run_id', 'tool_use_id'))
                require(tid not in tasks and run not in runs and tool in tools and tool not in results)
                require(tool not in denials and tools[tool]['name'] == 'Bash' and
                        not any(t['tool_use_id'] == tool for t in tasks.values()))
                require(type(event.get('is_backgrounded')) is bool)
                background = event['is_backgrounded']
                require(not background or advertised.get(tid) == run)
                require(background or tid not in advertised)
                tasks[tid] = dict(task_id=tid, run_id=run, tool_use_id=tool,
                    kind='background' if background else 'foreground', state='started',
                    start_index=index, result_index=None, notification_index=None, exit_code=None)
                runs.add(run)
                if not background:
                    old_schema = False
                removal['task_id'] = tid
            else:
                tid = identity(event['task_id'])
                task = tasks[tid]
                require(event.get('run_id') == task['run_id'])
                removal['task_id'] = tid
                if subtype == 'task_updated':
                    patch = event['patch']
                    require(isinstance(patch, dict))
                    status = patch.get('status')
                    require(status != 'killed', 'native_task_killed')
                    if status is None and patch.get('is_backgrounded') is True:
                        require(active and task['kind'] == 'foreground' and task['state'] == 'started' and
                                task['result_index'] is None and advertised.get(tid) == task['run_id'])
                        task.update(kind='automatic', background_index=index)
                    elif status is not None and task['kind'] != 'foreground':
                        require(status in ('completed', 'failed') and task['state'] == 'started' and
                                task['result_index'] is not None)
                        task['state'] = status
                else:
                    require(event.get('tool_use_id') == task['tool_use_id'])
                    status = event.get('status')
                    require(status != 'stopped', 'native_task_stopped')
                    command = tools[task['tool_use_id']]['input'].get('command')
                    if task['kind'] == 'foreground':
                        require(active and task['state'] == 'started' and status in ('completed', 'failed') and
                                task['result_index'] is None, 'foreground_notification_invalid')
                        code = 0 if status == 'completed' else None
                        if status == 'failed':
                            task['failure_pending'] = True
                    else:
                        require(task['state'] in ('completed', 'failed') and status == task['state'])
                        code = 0 if status == 'completed' else None
                        if command == COMMAND:
                            # The discovery receipt binds the exit code that only this summary states.
                            code = 0 if status == 'completed' else 3
                            description = identity(tools[task['tool_use_id']]['input'].get('description'))
                            require('\n' not in description)
                            require(event.get('summary') == 'Background command "' + description + '" ' +
                                ('completed (exit code 0)' if code == 0 else 'failed with exit code 3'))
                            require(code == 0 or task['kind'] == 'automatic')
                        elif status == 'failed':
                            # Its result only says that it moved to the background, so
                            # no later reader would see that this `cs` command failed.
                            require(not business(command), 'background_business_failure')
                    task.update(state='notified', notification_index=index, exit_code=code)
                    if not active:
                        require(terminals > 0 and task['kind'] != 'foreground')
                        callback = {k: task[k] for k in ('task_id', 'run_id', 'tool_use_id')}
                        callbacks.append(task['run_id'])
                        completed.append(callback)
                        task['callback'] = callback.copy()
                    else:
                        old_schema = False
            removed.append(removal)
        elif kind in ('assistant', 'user'):
            require(active)
            blocks = event['message']['content']
            if isinstance(blocks, str):
                continue
            require(isinstance(blocks, list))
            for block in blocks:
                block_type = block.get('type')
                if block_type == 'tool_use':
                    require(kind == 'assistant')
                    tool = identity(block['id'])
                    name = identity(block['name'])
                    require(tool not in tools and name not in ('Agent', 'Task') and
                            isinstance(block.get('input'), dict))
                    tools[tool] = block
                elif block_type == 'tool_result':
                    require(kind == 'user')
                    tool = identity(block['tool_use_id'])
                    require(tool in tools and tool not in results and
                            type(block.get('is_error', False)) is bool)
                    results.add(tool)
                    failed = block.get('is_error', False)
                    if failed:
                        errored.add(tool)
                    nonexecution = next((row['non_execution_kind'] for row in event.get('tool_result_meta') or []
                                         if row.get('id') == tool and row.get('non_execution_kind')), None)
                    require(failed or (tool not in denials and not nonexecution), 'unrecognized_nonexecution')
                    if tool in denials:
                        denials[tool].update(result_index=index, non_execution_kind=nonexecution)
                    matching = [t for t in tasks.values() if t['tool_use_id'] == tool]
                    if matching:
                        task = matching[0]
                        metadata = event['tool_use_result']
                        if task['kind'] == 'foreground' and task.get('failure_pending') is True:
                            command = tools[tool]['input'].get('command')
                            scope = command_scope(command)
                            output = block.get('content')
                            match = re.match(r'Exit code ([0-9]+)\n', output) if isinstance(output, str) else None
                            require(failed, 'foreground_discovery_exit_mismatch')
                            if command == COMMAND or scope is not None:
                                expected = 3 if command == COMMAND else scope['exit_code']
                                require(match is not None and match[1] == str(expected) and
                                        metadata == 'Error: ' + output, 'foreground_discovery_exit_mismatch')
                            task['exit_code'] = None if match is None else int(match[1])
                            del task['failure_pending']
                        else:
                            require(isinstance(metadata, dict) and not failed and
                                    metadata.get('interrupted') is False, 'task_result_invalid')
                        if task['kind'] == 'foreground':
                            require(task['state'] == 'notified' and
                                    (isinstance(metadata, str) or not metadata.get('backgroundTaskId')))
                        else:
                            require(task['state'] == 'started' and
                                    metadata.get('backgroundTaskId') == task['task_id'])
                        task['result_index'] = index
                elif block_type not in ('text', 'thinking', 'redacted_thinking'):
                    removed.append({'index': index, 'kind': block_type, 'block': True})
                    old_schema = False
        else:
            require(active and inits == terminals + 1 and type(event.get('result_index')) is int and
                    event['result_index'] == terminals)
            require(subtype == 'success' and event.get('is_error') is False and
                    event.get('terminal_reason') == 'completed' and
                    type(event.get('num_turns')) is int and event['num_turns'] > 0 and
                    type(event.get('safety_stops')) is int and event['safety_stops'] == 0 and
                    event.get('api_error_status') is None and set(tools) == results)
            for row in event.get('permission_denials') or []:
                tool = identity(row['tool_use_id'])
                require(tool in errored, 'terminal_denials_mismatch')
                require(tools[tool]['name'] != 'Bash' or not business(tools[tool]['input'].get('command')),
                        'canonical_business_denial')
            reported = event.get('origin')
            if terminals:
                require(reported.get('kind') == 'task-notification' and reported.get('runId') == origin)
            else:
                require(reported is None)
            terminals += 1
            active, terminal = False, event
    require(not active and terminal is not None and inits == terminals)
    require(not callbacks and not advertised)
    require(all(t['state'] == 'notified' and t['result_index'] is not None for t in tasks.values()))
    require(len(completed) == inits - 1)
    if old_schema and inits > 1:
        require(continuation(events) is not None)
    indices = {row['index'] for row in removed if 'block' not in row}
    projected = [event for i, event in enumerate(events) if i not in indices]
    records = [{k: v for k, v in task.items() if k != 'state'} for task in tasks.values()]
    return {'terminal': terminal, 'proof': dict(version=2, session_id=session,
        init_count=inits, result_count=terminals, event_sha256=digest(events),
        projected_event_sha256=digest(projected), removed=removed, tasks=records,
        completed_tasks=completed, optional_nonexecution_denials=list(denials.values()),
        denied_tool_count=len(denials))}
