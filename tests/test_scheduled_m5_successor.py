"""Refutation controls for the exact interactive-reply scheduled-source successors."""
import copy
import json
import subprocess
import unittest

from scheduled_m5_successor import (MANIFEST, M1_MANIFEST, M1_STAGES, ROOT, STAGES,
                                    before_mailbox, digest, load, undo, undo_m1)

SPELLINGS = (".venv/bin/python -m cs", ".venv/bin/python3 -m cs", ".venv/bin/cs",
             "python -m cs", "python3 -m cs", "cs")
RETIRE = ["Bash(%s draft-retire:*)" % spelling for spelling in SPELLINGS]
RAW_RPC = ["Bash(%s rpc %s:*)" % (spelling, method)
           for method in ("drafts.send_operator", "drafts.retire_sent_mirror", "drafts.publish_review")
           for spelling in SPELLINGS]
SETTINGS = "cs/templates/project/.claude/settings.json.j2"
CRON = "cs/templates/project/bin/cs_operator_cron.sh.j2"
OPERATOR = "cs/templates/project/.claude/skills/cs-operator/SKILL.md.j2"
COLLEAGUE_REPORT = (b"  its verdict), any out-of-scope item from step 5 you declined to do, and\n"
                    b"  every unresolved `colleague_review` row (sender, conversation when known,\n"
                    b"  and subject for human inspection).\n")


class SuccessorTests(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads(MANIFEST.read_text())
        self.current = {template: (ROOT / template).read_bytes() for _, template in STAGES}

    def exercise(self, packet=None, current=None):
        for template, data in (current or self.current).items():
            before = undo(template, data, packet or self.packet)
            stage = load(packet or self.packet)[template]
            self.assertEqual(digest(before), stage["hashes"]["before_sha256"])

    def test_valid_stages_reverse_exactly(self):
        self.exercise()

    def test_operator_daily_escalations_keep_unresolved_colleague_mail(self):
        source = undo_m1(OPERATOR, (ROOT / OPERATOR).read_bytes())
        self.assertEqual(source.count(COLLEAGUE_REPORT), 1)
        before_mailbox(OPERATOR, source)
        for altered in (source.replace(COLLEAGUE_REPORT, b""),
                        source + COLLEAGUE_REPORT,
                        source.replace(b"every unresolved", b"some unresolved", 1)):
            with self.assertRaises(AssertionError):
                before_mailbox(OPERATOR, altered)

    def test_m1_stages_reverse_to_the_exact_released_preimages(self):
        packet = json.loads(M1_MANIFEST.read_text())
        for _, source in M1_STAGES:
            with self.subTest(source=source):
                original = (ROOT / source).read_bytes()
                predecessor = subprocess.check_output(
                    ["git", "show", "9993c0551670e88689dabd9b10c1b026b1f5fbe2:" + source], cwd=ROOT)
                reviewed = subprocess.check_output(
                    ["git", "show", "04bc533fedb5a7fc21b5d4810032ce637cd45ebd:" + source], cwd=ROOT)
                self.assertEqual(original, reviewed)
                self.assertEqual(undo_m1(source, original, packet), predecessor)

    def test_m1_stages_reject_changed_bytes_and_bindings(self):
        packet = json.loads(M1_MANIFEST.read_text())
        for index, (_, source) in enumerate(M1_STAGES):
            original = (ROOT / source).read_bytes()
            stage = packet["stages"][index]
            for edit in stage["edits"]:
                after = edit["after"].encode()
                for changed in (original + after, original.replace(after, edit["before"].encode(), 1),
                                original.replace(after, after + b"unreviewed", 1), original + b"\n"):
                    with self.subTest(source=source, edit=edit["before"]), self.assertRaises(AssertionError):
                        undo_m1(source, changed, packet)
            for field in ("before_sha256", "after_sha256"):
                for mutation in ("missing", "corrupt", "swapped"):
                    altered = copy.deepcopy(packet)
                    hashes = altered["stages"][index]["hashes"]
                    if mutation == "missing":
                        del hashes[field]
                    elif mutation == "corrupt":
                        hashes[field] = "0" * 64
                    else:
                        hashes["before_sha256"], hashes["after_sha256"] = hashes["after_sha256"], hashes["before_sha256"]
                    with self.subTest(source=source, field=field, mutation=mutation), self.assertRaises(AssertionError):
                        undo_m1(source, original, altered)
            for mutation in ("missing-stage", "wrong-id", "wrong-source", "missing-edit", "changed-edit"):
                altered = copy.deepcopy(packet)
                altered_stage = altered["stages"][index]
                if mutation == "missing-stage":
                    altered["stages"].pop(index)
                elif mutation == "wrong-id":
                    altered_stage["id"] = "foreign"
                elif mutation == "wrong-source":
                    altered_stage["template"] = "cs/other.py"
                elif mutation == "missing-edit":
                    altered_stage["edits"].pop()
                else:
                    altered_stage["edits"][0]["before"] += "unreviewed"
                with self.subTest(source=source, mutation=mutation), self.assertRaises(AssertionError):
                    undo_m1(source, original, altered)

    def test_permission_stage_moves_draft_retire_to_ask_and_denies_raw_rpc(self):
        after = json.loads(before_mailbox(SETTINGS, self.current[SETTINGS]))["permissions"]
        before = json.loads(undo(SETTINGS, self.current[SETTINGS]))["permissions"]
        self.assertNotIn("ask", before)
        self.assertEqual(set(after), {"allow", "ask", "deny"})
        self.assertEqual(after["ask"], RETIRE)
        self.assertEqual(after["allow"], before["allow"])
        self.assertEqual([entry for entry in after["deny"] if entry not in RAW_RPC],
                         [entry for entry in before["deny"] if entry not in RETIRE])
        self.assertEqual([entry for entry in after["deny"] if entry in RAW_RPC], RAW_RPC)
        self.assertFalse(set(RAW_RPC) & set(before["deny"]))
        self.assertEqual([entry for entry in before["deny"] if entry in RETIRE], RETIRE)
        for entry in ("rpc drafts.discard_exact", "rpc drafts.reconcile_external"):
            for spelling in SPELLINGS:
                self.assertIn("Bash(%s %s:*)" % (spelling, entry), after["deny"])

    def test_wrapper_stage_only_adds_the_raw_rpc_denies(self):
        after = before_mailbox(CRON, self.current[CRON]).decode()
        before = undo(CRON, self.current[CRON]).decode()
        added = [line for line in after.splitlines() if line not in before.splitlines()]
        self.assertEqual(added, ['    "%s" \\' % entry for entry in RAW_RPC])
        self.assertEqual([line for line in after.splitlines() if line not in added], before.splitlines())

    def test_every_hash_rejects_corrupt_missing_and_swapped(self):
        count = 0
        for index in range(len(STAGES)):
            for field in ("before_sha256", "after_sha256"):
                for mutation in ("missing", "corrupt", "swapped"):
                    packet = copy.deepcopy(self.packet)
                    hashes = packet["stages"][index]["hashes"]
                    if mutation == "missing":
                        del hashes[field]
                    elif mutation == "corrupt":
                        hashes[field] = "0" * 64
                    else:
                        hashes["before_sha256"], hashes["after_sha256"] = hashes["after_sha256"], hashes["before_sha256"]
                    with self.subTest(index=index, field=field, mutation=mutation), self.assertRaises(AssertionError):
                        self.exercise(packet)
                    count += 1
        print("successor hash mutation controls rejected:", count)

    def test_stage_and_edit_bindings(self):
        cases = []
        for operation in ("remove", "duplicate", "reverse", "wrong-id", "wrong-template",
                          "missing-field", "extra-field", "drop-edit", "change-edit", "empty-after",
                          "review-state", "extra-key"):
            packet = copy.deepcopy(self.packet)
            stages = packet["stages"]
            if operation == "remove":
                stages.pop()
            elif operation == "duplicate":
                stages.append(copy.deepcopy(stages[0]))
            elif operation == "reverse":
                stages.reverse()
            elif operation == "wrong-id":
                stages[0]["id"] = "foreign"
            elif operation == "wrong-template":
                stages[0]["template"] = stages[1]["template"]
            elif operation == "missing-field":
                del stages[0]["edits"]
            elif operation == "extra-field":
                stages[0]["extra"] = True
            elif operation == "drop-edit":
                stages[0]["edits"].pop()
            elif operation == "change-edit":
                stages[2]["edits"][0]["before"] += "unreviewed"
            elif operation == "empty-after":
                stages[1]["edits"][0]["after"] = ""
            elif operation == "review-state":
                packet["review_state"] = "APPROVED"
            else:
                packet["extra"] = True
            cases.append((operation, packet))
        for operation, packet in cases:
            with self.subTest(operation=operation), self.assertRaises(AssertionError):
                self.exercise(packet)
        print("successor stage/edit mutation controls rejected:", len(cases))

    def test_unrelated_and_duplicate_bytes(self):
        for template, original in self.current.items():
            stage = load(self.packet)[template]
            for data in (original + b"\nunapproved\n",
                         original + stage["edits"][-1]["after"].encode(),
                         b"X" + original[1:]):
                current = dict(self.current)
                current[template] = data
                with self.subTest(template=template), self.assertRaises(AssertionError):
                    self.exercise(current=current)


if __name__ == "__main__":
    unittest.main(verbosity=2)
