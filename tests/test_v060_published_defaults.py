"""Current defaults and the frozen v0.6.0 release inventory."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "a2bc648f47549344922279e508210ad3b3119e67"
INSTALL = "npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill "


class V060PublishedDefaultsTests(unittest.TestCase):
    def test_v060_release_record_stays_complete_and_source_matched(self):
        record = json.loads((ROOT / "docs/releases/v0.6.0-distribution.json").read_text())
        self.assertEqual(record["source_commit"], "d91297f4d388a5c98a069e70dc3d7e7ea752479f")
        self.assertEqual(record["passed"], True)
        skills = record["skills"]
        source = {p.parent.name: p.parent for p in (ROOT / "skills").glob("*/SKILL.md")}
        # The post-v0.6.0 additions have independent distribution receipts.
        for name in ("release-verification", "audit-evidence", "architecture-planning", "example-regression-check", "change-qualification", "flaky-test-investigation", "dependency-upgrade", "migration-planning"):
            self.assertIn(name, source)
            del source[name]
        self.assertEqual(set(skills), set(source))
        self.assertEqual(len(skills), 19)
        total = 0
        for name, directory in source.items():
            actual = {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in directory.rglob("*") if p.is_file()}
            self.assertEqual(skills[name]["source_files"], actual, name)
            self.assertEqual(skills[name]["installed_files"], actual, name)
            total += len(actual)
        self.assertEqual(total, record["bundle_files"])
        self.assertEqual(total, 133)

    def test_public_defaults_and_all_active_first_use_commands_select_v070(self):
        readme = (ROOT / "README.md").read_text()
        quickstart = (ROOT / "docs/quickstart.md").read_text()
        catalogue = (ROOT / "catalog/README.md").read_text()
        self.assertIn("releases/tag/v0.9.0", readme)
        self.assertIn(INSTALL + "decision-brief", readme)
        self.assertIn("tree/v0.9.0", quickstart)
        self.assertIn("twenty-seven skills", quickstart)
        self.assertIn("published in v0.9.0", catalogue)
        self.assertIn("stable quickstart selects v0.9.0", catalogue)
        names = ("claim-check", "change-impact", "bug-repro", "incident-triage",
                 "benchmark-audit", "experiment-design", "verification-loop",
                 "invariant-audit", "performance-investigation", "audit-evidence", "release-verification")
        for name in names:
            path = ROOT / "docs" / f"{name}-first-use.md"
            text = path.read_text()
            command = re.search(r"```sh\n([^\n]+)\n```", text)
            self.assertIsNotNone(command, name)
            self.assertEqual(command[1], INSTALL + name, name)

    def test_website_default_and_agent_map_are_current_but_keep_history(self):
        home = (ROOT / "website/src/content/docs/index.mdx").read_text()
        map_text = (ROOT / "website/public/llms.txt").read_text()
        excerpt = (ROOT / "website/src/components/SkillExcerpt.astro").read_text()
        self.assertIn("Published v0.9.0 contains twenty-seven skills", home)
        self.assertIn(INSTALL + "claim-check", home)
        self.assertIn("Invariant-audit 0.1.0** is published in v0.9.0", home)
        self.assertIn("releases/tag/v0.9.0", map_text)
        self.assertIn("a2bc648f47549344922279e508210ad3b3119e67", map_text)
        self.assertIn("published collection v0.9.0", excerpt)
        self.assertIn("**Published:** [SkillPot v0.5.0]", (ROOT / "docs/releases/v0.5.0.md").read_text())
        old_record = json.loads((ROOT / "docs/releases/v0.5.0-distribution.json").read_text())
        self.assertEqual(old_record["summary"]["passed"], 17)


if __name__ == "__main__":
    unittest.main()
