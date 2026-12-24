"""The clone's own copy of the reviewed build: install, checksum and launch."""
import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

from cs import cron, operator_context_delivery as delivery
from cs import operator_discovery_receipt as receipt, operator_recovery as recovery
from cs.config import Settings

BUILD = f"#!{sys.executable}\nraise SystemExit(1)\n".encode()
DIGEST = hashlib.sha256(BUILD).hexdigest()


@contextlib.contextmanager
def clone(payload=BUILD):
    requested = []

    def download(url, timeout):
        requested.append(url)
        return contextlib.closing(io.BytesIO(payload))

    with tempfile.TemporaryDirectory() as home, \
            patch.dict(os.environ, {'HOME': home, 'CS_OPERATOR_NATIVE_BINARY': ''}), \
            patch.object(receipt, 'CLAUDE_SHA256', DIGEST), \
            patch.object(receipt, 'CLAUDE_BUILDS', {'linux-arm64': DIGEST}), \
            patch.object(receipt, 'platform_key', return_value='linux-arm64'), \
            patch.object(receipt.urllib.request, 'urlopen', download):
        settings = Settings(slug='sample', engine_owner_uid='owner',
                            email_address='owner@example.test', email_password='sample')
        yield Path(home), settings, requested


class InstallTests(unittest.TestCase):
    def test_verified_bytes_take_the_name_once(self):
        with clone() as (_home, settings, requested):
            path = receipt.install_reviewed_copy(settings.state_dir)
            self.assertEqual(path, settings.state_dir / 'claude' / 'versions' / receipt.CLAUDE_VERSION)
            self.assertEqual(path.read_bytes(), BUILD)
            self.assertTrue(os.access(path, os.X_OK))
            self.assertIsNotNone(receipt.pin_native(str(path)))
            receipt.install_reviewed_copy(settings.state_dir)
            self.assertEqual(requested, [
                f'{receipt.CLAUDE_RELEASES}/{receipt.CLAUDE_VERSION}/linux-arm64/claude'])

    def test_other_bytes_leave_nothing(self):
        with clone(b'other') as (_home, settings, _requested):
            with self.assertRaisesRegex(ValueError, 'checksum'):
                receipt.install_reviewed_copy(settings.state_dir)
            self.assertEqual(list(receipt.reviewed_copy(settings.state_dir).parent.iterdir()), [])

    def test_unsupported_platform(self):
        with clone() as (_home, settings, requested), \
                patch.object(receipt, 'platform_key', return_value='linux-x64'):
            with self.assertRaisesRegex(ValueError, 'no reviewed'):
                receipt.install_reviewed_copy(settings.state_dir)
            self.assertEqual(requested, [])

    def test_cron_entry_needs_the_copy(self):
        for payload, expected in ((b'other', 1), (BUILD, 0)):
            with self.subTest(expected=expected), clone(payload) as (home, settings, _requested):
                written = []
                with patch.object(cron, '_clone_root', return_value=home), \
                        patch.object(cron, '_read_raw_cron', return_value=('0 6 * * *', '')), \
                        patch.object(cron, '_read_crontab', return_value=[]), \
                        patch.object(cron, '_write_crontab', written.append), \
                        patch('cs.config.load', return_value=settings), \
                        contextlib.redirect_stdout(io.StringIO()), \
                        contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(cron.cmd_cron_install(Namespace()), expected)
                self.assertEqual(len(written), 1 - expected)


    def test_copy_only_leaves_the_crontab(self):
        with clone() as (home, settings, _requested):
            untouched = AssertionError('the crontab was touched')
            with patch.object(cron, '_clone_root', return_value=home), \
                    patch.object(cron, '_read_crontab', side_effect=untouched), \
                    patch.object(cron, '_write_crontab', side_effect=untouched), \
                    patch('cs.config.load', return_value=settings), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cron.cmd_cron_install(Namespace(copy_only=True)), 0)
            self.assertTrue(receipt.reviewed_copy(settings.state_dir).is_file())

    def test_only_a_missing_crontab_reads_as_empty(self):
        for error, writes in (('no crontab for owner\n', 1), ('crontab: no crontab for owner\n', 1),
                              ('crontabs/owner/: fopen: Permission denied\n', 0)):
            with self.subTest(error=error), clone() as (home, settings, _requested):
                written = []
                failed = cron.subprocess.CompletedProcess(['crontab', '-l'], 1, '', error)
                with patch.object(cron, '_clone_root', return_value=home), \
                        patch.object(cron, '_read_raw_cron', return_value=('0 6 * * *', '')), \
                        patch.object(cron.subprocess, 'run', return_value=failed), \
                        patch.object(cron, '_write_crontab', written.append), \
                        patch('cs.config.load', return_value=settings), \
                        contextlib.redirect_stdout(io.StringIO()):
                    for command in (cron.cmd_cron_install, cron.cmd_cron_uninstall):
                        if writes:
                            self.assertEqual(command(Namespace()), 0)
                        else:
                            with self.assertRaisesRegex(RuntimeError, 'nothing was changed'):
                                command(Namespace())
                self.assertEqual(len(written), writes)

    def test_another_entry_with_a_longer_tag_stays(self):
        other = '20 * * * * /x/signup.sh  # cs-cron:x-signup'
        with clone() as (home, settings, _requested):
            written = []
            own = f'0 6 * * * /x/tick.sh  # cs-cron:{settings.slug}'
            sibling = other.replace('cs-cron:x', f'cs-cron:{settings.slug}')
            with patch.object(cron, '_clone_root', return_value=home), \
                    patch.object(cron, '_read_crontab', return_value=[own, sibling]), \
                    patch.object(cron, '_write_crontab', written.append), \
                    patch('cs.config.load', return_value=settings), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cron.cmd_cron_uninstall(Namespace()), 0)
            self.assertEqual(written, [[sibling]])


class LaunchTests(unittest.TestCase):
    def test_missing_or_altered_copy_stops_before_any_call(self):
        for case in ('missing', 'altered'):
            with self.subTest(case=case), clone() as (_home, settings, _requested):
                if case == 'altered':
                    path = receipt.install_reviewed_copy(settings.state_dir)
                    path.write_bytes(BUILD + b'#')
                notices, output = [], io.StringIO()

                async def intake(_settings):
                    raise AssertionError('mail intake started')

                with patch.object(recovery.config, 'load', return_value=settings), \
                        patch.object(recovery, '_mail_intake', intake), \
                        patch.object(recovery.subprocess, 'Popen',
                                     side_effect=AssertionError('a process started')), \
                        patch('cs.operational_inbox.record_notice',
                              lambda _settings, item: notices.append(item)), \
                        contextlib.redirect_stdout(output):
                    self.assertEqual(recovery.run('claude', ['Write']), 1)
                self.assertIn('reviewed_build_unavailable', output.getvalue())
                self.assertEqual(notices[-1]['reason'], 'reviewed_build_unavailable')
                self.assertIn('cron install --copy-only', recovery.operator_notices.render(settings, notices[-1])[1])
                self.assertFalse((settings.state_dir / 'operator-runs').exists())

    def test_installed_copy_is_launched(self):
        with clone() as (_home, settings, _requested):
            path = receipt.install_reviewed_copy(settings.state_dir)
            launched = []
            real = recovery.subprocess.Popen

            def child(cmd, **kwargs):
                launched.append((cmd, kwargs['env']))
                return real([sys.executable, '-c', 'raise SystemExit(1)'], **kwargs)

            with patch.object(recovery.config, 'load', return_value=settings), \
                    patch.object(recovery.subprocess, 'Popen', child), \
                    contextlib.redirect_stdout(io.StringIO()):
                recovery._run('claude', ['Write'])
            command, environment = launched[0]
            self.assertEqual(command[0], str(path))
            self.assertEqual(environment['DISABLE_AUTOUPDATER'], '1')

    def test_the_run_owns_its_settings(self):
        with clone() as (home, settings, _requested):
            receipt.install_reviewed_copy(settings.state_dir)
            workspace = home / 'parent' / 'clone'
            workspace.mkdir(parents=True)
            (workspace / 'manifest.toml').write_text(
                '[company]\nslug="sample"\n[engine]\nowner_uid="owner"\n'
                '[engine.accounts]\ndefault="support"\nsupport="owner"\nfounder="other"\n')
            settings.founder_sweep_account = 'swept'
            settings.founder_sweep_enabled = True
            launched = []
            real = recovery.subprocess.Popen

            def child(cmd, **kwargs):
                written = (json.loads(Path(cmd[cmd.index('--settings') + 1]).read_text())
                           if '--settings' in cmd else None)
                launched.append((cmd, written))
                return real([sys.executable, '-c', 'raise SystemExit(1)'], **kwargs)

            previous = os.getcwd()
            os.chdir(workspace)
            try:
                with patch.object(recovery.config, 'load', return_value=settings), \
                        patch.object(recovery.subprocess, 'Popen', child), \
                        patch.dict(os.environ, {'CS_OPERATOR_EFFORT': '', 'CS_MANIFEST': ''}), \
                        contextlib.redirect_stdout(io.StringIO()):
                    recovery._run('claude', ['Write'])
                    os.environ['CS_OPERATOR_EFFORT'] = 'high'
                    recovery._run('claude', ['Write'])
                    recovery._run('claude', ['Write'], prompt='/cs-signup')
                    settings.founder_sweep_enabled = False
                    recovery._run('claude', ['Write'])
            finally:
                os.chdir(previous)
            command, written = launched[0]
            for flag, value in (('--setting-sources', 'project'), ('--permission-mode', 'auto'),
                                ('--effort', 'xhigh')):
                self.assertEqual(command[command.index(flag) + 1], value)
            self.assertIn('--strict-mcp-config', command)
            self.assertEqual(launched[1][0][launched[1][0].index('--effort') + 1], 'high')
            self.assertNotIn('--setting-sources', launched[2][0])
            self.assertEqual(written['env'], delivery.RUN_ENV)
            self.assertFalse(written['autoMemoryEnabled'])
            self.assertEqual(written['autoCompactWindow'], 232000)
            self.assertIn('hooks', written)
            allow, deny = written['permissions']['allow'], written['permissions']['deny']
            self.assertIn('Bash(.venv/bin/python -m cs --account swept tasks)', allow)
            self.assertIn('Bash(.venv/bin/python -m cs --account swept ask:*)', allow)
            # A second account that is not swept gets no rule, and with the sweep off none does.
            self.assertFalse([rule for rule in allow if '--account founder' in rule or '--account support' in rule])
            self.assertFalse([rule for rule in launched[3][1]['permissions']['allow'] if '--account' in rule])
            self.assertIn('Bash(python3 -c:*)', deny)
            self.assertIn('Bash(dd *of=*)', deny)
            self.assertIn(str(workspace.parent.resolve() / 'AGENTS.md'), written['claudeMdExcludes'])
            self.assertNotIn(str(workspace.resolve() / 'AGENTS.md'), written['claudeMdExcludes'])


if __name__ == '__main__':
    unittest.main()
