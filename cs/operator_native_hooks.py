"""Pair the run's own hooks; index every hook event so that readers can set it aside."""

# The hooks that the run's own settings file registers and that the proof reads.
OWN_HOOKS = ('UserPromptSubmit', 'PostToolUse')


def own_hook(event):
    return event.get('hook_event') in OWN_HOOKS


def hook_indices(events):
    inits = [e for e in events if e.get('type') == 'system' and e.get('subtype') == 'init']
    if not inits:
        raise ValueError('hook stream has no native init')
    session = inits[0]['session_id']
    pending, completed, indices = {}, set(), set()
    progress, identities = {}, set()
    for index, e in enumerate(events):
        subtype = e.get('subtype')
        if e.get('type') != 'system' or not str(subtype).startswith('hook_'):
            continue
        if e.get('session_id') != session:
            raise ValueError('unsupported hook event')
        indices.add(index)
        if not own_hook(e) or subtype not in ('hook_started', 'hook_progress', 'hook_response'):
            continue
        if any(not isinstance(e.get(k), str) or not e[k] for k in ('hook_id', 'hook_name', 'uuid')):
            raise ValueError('unsupported hook event')
        if e['uuid'] in identities:
            raise ValueError('duplicate hook identity')
        identities.add(e['uuid'])
        token, binding = e['hook_id'], (e['hook_name'], e['hook_event'])
        if subtype == 'hook_started':
            if token in pending or token in completed:
                raise ValueError('ambiguous hook start')
            pending[token] = binding
            continue
        output = tuple(e.get(k) for k in ('output', 'stdout', 'stderr'))
        if any(not isinstance(value, str) or len(value) > 65536 for value in output):
            raise ValueError('invalid hook output')
        if subtype == 'hook_progress':
            if (pending.get(token) != binding or token in progress or token in completed
                    or not output[1] or output[2] != '' or output[0] != output[1]):
                raise ValueError('invalid hook progress')
            progress[token] = output[1:]
        else:
            if (pending.pop(token, None) != binding or token in completed
                    or type(e.get('exit_code')) is not int or e['exit_code'] != 0
                    or e.get('outcome') != 'success' or output[0] != output[1]
                    or (token in progress and progress[token] != output[1:])):
                raise ValueError('invalid hook response')
            completed.add(token)
    if pending:
        raise ValueError('unfinished hook lifecycle')
    return indices
