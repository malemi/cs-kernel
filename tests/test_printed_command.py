"""A command that a message tells a person to run, run exactly as it is printed.

Messages once named the program by its display name, which no shell knows, so a
person who copied the next step got "command not found".
"""
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(sys.executable).parent / "cs"
ROOT = "<root@example.test>"


class Clone(unittest.TestCase):
    """A workspace with its own `.venv`, used the two ways a person starts the program."""

    DOORS = (".venv/bin/cs", ".venv/bin/python -m cs")

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name).resolve() / "a clone"
        self.folder.mkdir()
        (self.folder / ".venv").symlink_to(Path(sys.executable).parent.parent)
        with socket.socket() as closed:
            closed.bind(("127.0.0.1", 0))
            port = closed.getsockname()[1]
        (self.folder / "manifest.toml").write_text(
            '[company]\nslug = "fixture"\nprog_name = "display-name-cs"\n'
            '[identity]\nemail_address = "support@fixture.example"\n'
            f'[engine]\nws_url = "ws://127.0.0.1:{port}"\nowner_uid = "fixture-owner"\n')
        self.env = {**os.environ, "HOME": directory.name, "CS_OPERATOR_HEADLESS": "", "CS_HEADLESS_SEND": "",
                    "CS_OPERATOR_HEALTH_CONTEXT": ""}

    def shell(self, line, folder=None):
        return subprocess.run(["bash", "-c", line], cwd=folder or self.folder, env=self.env, capture_output=True, text=True)

    def test_the_next_step_of_a_refused_reply(self):
        for door in self.DOORS:
            with self.subTest(door=door):
                refused = self.shell(f"{door} draft-reply 'Say \"yes\" & thank' --thread-id '{ROOT}'")
                self.assertEqual(refused.returncode, 3, refused.stderr)
                step = next(line for line in refused.stderr.splitlines() if line.startswith("Next: "))
                command = step.split("then run: ")[1]
                self.assertTrue(command.startswith(door + " draft-reply "), command)
                again = self.shell(command)
                self.assertEqual(again.returncode, 3, again.stderr)
                self.assertIn(step, again.stderr.splitlines())
                account = self.shell(re.search(r"signed in \((.+?)\)", step)[1])
                # The program itself answers, in its own name: nobody is signed in here.
                self.assertEqual(account.returncode, 1, account.stderr)
                self.assertTrue(account.stderr.startswith("display-name-cs: "), account.stderr)

    def test_the_release_of_a_contact_taken_over(self):
        for door in self.DOORS:
            with self.subTest(door=door):
                taken = self.shell(f"{door} escalated customer@example.test --why 'a call' --commit")
                self.assertEqual(taken.returncode, 0, taken.stderr)
                release = re.search(r"release with `([^`]+)`", taken.stdout)[1]
                self.assertTrue(release.startswith(door + " escalated "), release)
                released = self.shell(release)
                self.assertEqual(released.returncode, 0, released.stderr)
                self.assertIn("released customer@example.test", released.stdout)

    def test_a_program_outside_the_current_folder(self):
        (self.folder / "inner").mkdir()
        self.env["CS_MANIFEST"] = str(self.folder / "manifest.toml")
        inner = self.folder / "inner"
        for door in ("../.venv/bin/cs", "../.venv/bin/python -m cs"):
            with self.subTest(door=door):
                taken = self.shell(f"{door} escalated customer@example.test --why 'a call' --commit", inner)
                release = re.search(r"release with `([^`]+)`", taken.stdout)[1]
                self.assertEqual(self.shell(release, inner).returncode, 0, release)


if __name__ == "__main__":
    unittest.main()
