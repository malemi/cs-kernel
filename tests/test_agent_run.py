"""`agent_run()` asked from real process trees of a disposable clone."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
PROBE = 'from cs.agent_run import agent_run; print(agent_run())'
# `wait` keeps the wrapper alive as the parent, as the real wrappers do.
WRAPPER = '''#!/usr/bin/env bash
cd "$(dirname "$0")/.."
env -i HOME="$HOME" PATH="$PATH" PYTHONPATH="$PYTHONPATH" $1 "$PROBE_PYTHON" -c "$PROBE" &
wait $!
'''


class AgentRunTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.clone = Path(temporary.name).resolve() / 'clone'
        for name in ('bin/cs_operator_cron.sh', 'ext/own_cron.sh', 'ext/undeclared.sh'):
            path = self.clone / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(WRAPPER)
            path.chmod(0o755)
        (self.clone / 'manifest.toml').write_text('[local_scripts]\nagent_wrappers = ["ext/own_cron.sh"]\n')
        self.env = {'HOME': temporary.name, 'PATH': os.environ.get('PATH', os.defpath),
                    'PYTHONPATH': str(REPO), 'PROBE': PROBE, 'PROBE_PYTHON': sys.executable}

    def ask(self, command, cwd=None, **env):
        done = subprocess.run(command, cwd=cwd or self.clone, env={**self.env, **env},
                              capture_output=True, text=True, timeout=30)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def test_a_person_and_a_cron_line_are_not_an_agent_run(self):
        self.assertEqual(self.ask([sys.executable, '-c', PROBE]), 'False')
        # cron runs `sh -c '<line>'`: a command string is not a wrapper script.
        line = f'cd {self.clone} && "$PROBE_PYTHON" -c "$PROBE"; true'
        self.assertEqual(self.ask(['/bin/sh', '-c', line]), 'False')

    def test_each_scheduled_marker(self):
        for name in ('CS_OPERATOR_HEADLESS', 'CS_HEADLESS_SEND', 'CS_OPERATOR_HEALTH_CONTEXT'):
            self.assertEqual(self.ask([sys.executable, '-c', PROBE], **{name: '1'}), 'True', name)

    def test_a_wrapper_ancestor_survives_stripped_markers_and_a_new_session(self):
        for wrapper in ('bin/cs_operator_cron.sh', 'ext/own_cron.sh'):
            for command in ([wrapper], [str(self.clone / wrapper)], ['/bin/bash', wrapper]):
                self.assertEqual(self.ask(command), 'True', command)
            if shutil.which('setsid'):
                self.assertEqual(self.ask([wrapper, 'setsid']), 'True', wrapper)
        self.assertEqual(self.ask(['ext/undeclared.sh']), 'False')

    def test_a_supervisor_ancestor(self):
        package = self.clone / 'supervisor' / 'cs'
        package.mkdir(parents=True)
        (package / '__init__.py').write_text('')
        (package / 'operator_recovery.py').write_text(
            'import os, subprocess\n'
            'subprocess.run([os.environ["PROBE_PYTHON"], "-c", os.environ["PROBE"]], check=True,\n'
            '               cwd=os.environ["PYTHONPATH"])\n')
        self.assertEqual(self.ask([sys.executable, '-m', 'cs.operator_recovery'],
                                  cwd=package.parent), 'True')


if __name__ == '__main__':
    unittest.main()
