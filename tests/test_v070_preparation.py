"""Candidate distribution and conditional selection, not public-tag qualification."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
RELEASES = ROOT / "docs/releases"
NEW = {"audit-evidence", "release-verification"}


class V070PreparationTests(unittest.TestCase):
    def test_candidate_receipts_and_conditional_commands(self):
        record = json.loads((RELEASES / "v0.7.0-distribution.json").read_text())
        notes = (RELEASES / "v0.7.0.md").read_text()
        baseline = record["source_commit"]
        self.assertRegex(baseline, r"^[a-f0-9]{40}$")
        self.assertIn(baseline, notes)
        self.assertEqual(set(record["skills"]), NEW)
        commands = re.findall(r"^npx skills@1\.7\.6 add https://github\.com/tugrulguner/skillpot/tree/v0\.7\.0 --skill (\S+)$", notes, re.M)
        self.assertCountEqual(commands, NEW)
        publication, historical = notes.split("\n---\n", 1)
        self.assertIn("**Published:** [SkillPot v0.7.0]", publication)
        self.assertIn("6aeda1277d72525cdbebc1ade7cfc902cfdb3ec4", publication)
        self.assertIn("**Not published.**", historical)
        self.assertIn("**Older-command warning:**", notes)
        previous = json.loads((RELEASES / "v0.6.0-distribution.json").read_text())
        bundles = {p.parent.name: p.parent for p in (ROOT / "skills").glob("*/SKILL.md")}
        # Only the published inventory belongs in the frozen release check.
        for name in ("architecture-planning", "example-regression-check", "change-qualification", "flaky-test-investigation", "dependency-upgrade", "migration-planning"):
            self.assertIn(name, bundles)
            del bundles[name]
        self.assertEqual(set(bundles) - set(previous["skills"]), NEW)
        self.assertEqual(len(bundles), 21)
        self.assertEqual(sum(p.is_file() for d in bundles.values() for p in d.rglob("*")), 150)
        for name, receipt in record["skills"].items():
            with self.subTest(skill=name):
                self.assertEqual(receipt["source_commit"], baseline)
                self.assertEqual(receipt["selection_ref"], baseline)
                self.assertEqual(receipt["lock"]["ref"], baseline)
                self.assertEqual(receipt["selected_lock_names"], [name])
                self.assertEqual(receipt["listed_names"], [name])
                self.assertEqual(receipt["list_scope"], "project")
                self.assertEqual(receipt["commands"][0], ["npx", "--yes", "skills@1.7.6", "add",
                    f"https://github.com/tugrulguner/skillpot/tree/{baseline}", "--skill", name, "--agent", "codex", "--yes"])
                for field in ("no_global_install", "selected_removal", "lock_cleanup", "sibling_preserved"):
                    self.assertIs(receipt[field], True)
                digests = {}
                for path in bundles[name].rglob("*"):
                    self.assertFalse(path.is_symlink())
                    if path.is_file():
                        digest = hashlib.sha256(path.read_bytes()).hexdigest()
                        digests[path.relative_to(bundles[name]).as_posix()] = {
                            "source_sha256": digest, "installed_sha256": digest}
                self.assertEqual(receipt["files"], digests)
