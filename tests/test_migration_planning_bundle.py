"""Standalone source/receipt checks, not a live task or installer replay."""
import hashlib
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/migration-planning"
CASE = ROOT / "examples/migration-planning-proposal"


class MigrationPlanningBundleTests(unittest.TestCase):
    def test_entry_point_resources_and_input_only_mirror(self):
        self.assertTrue((BUNDLE / "SKILL.md").is_file())
        text = (BUNDLE / "SKILL.md").read_text()
        opening, frontmatter, body = text.split("---\n", 2)
        self.assertEqual(opening, "")
        metadata = yaml.safe_load(frontmatter)
        self.assertEqual(metadata["name"], BUNDLE.name)
        self.assertTrue(0 < len(metadata["description"]) <= 60)
        self.assertEqual(metadata["license"], "MIT")
        self.assertEqual(metadata["metadata"], {"version": "0.1.0"})
        links = re.findall(r"\]\(([^)]+)\)", body)
        self.assertEqual(set(links), {"assets/checklist.md", "assets/report-template.md", "assets/practice/README.md"})
        for link in links:
            p = (BUNDLE / link).resolve(strict=True)
            self.assertTrue(p.is_relative_to(BUNDLE))
            self.assertTrue(p.is_file())
        template = (BUNDLE / "assets/report-template.md").read_text()
        expected = (CASE / "expected/migration-plan.md").read_text()
        self.assertEqual(re.findall(r"^## .+$", template, re.M), re.findall(r"^## .+$", expected, re.M))
        practice = BUNDLE / "assets/practice"
        files = {"inputs/context.md", "inputs/check.py", "inputs/shop.py", "inputs/observations.json"}
        for rel in files | {"task.md"}:
            self.assertEqual((practice / rel).read_bytes(), (CASE / rel).read_bytes())
        for rel in files:
            self.assertIn("(" + rel + ")", (practice / "README.md").read_text())
        self.assertFalse(BUNDLE.is_symlink())
        for path in BUNDLE.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
        inventory = {p.relative_to(BUNDLE).as_posix() for p in BUNDLE.rglob("*") if p.is_file()}
        self.assertEqual(inventory, {"SKILL.md", "compatibility.md", "provenance.md",
            "assets/report-template.md", "assets/checklist.md"} |
            {"assets/practice/" + name for name in files | {"README.md", "task.md"}})
        for term in ("exclusive", "dangling", "partial", "untrusted", "hold", "rollback", "negative control",
                     "old reader", "new writer", "unreachable", "backfill", "drain", "irreversible", "owner"):
            self.assertIn(term, body.lower())
        self.assertIn("migration-plan.md", (practice / "task.md").read_text())

    def test_distribution_receipt_matches_all_bytes_and_advertised_selection(self):
        receipt = json.loads((ROOT / "docs/migration-planning-distribution.json").read_text())
        self.assertEqual((receipt["agent"], receipt["installer"]), ("codex", "skills@1.7.6"))
        pin = receipt["source_commit"]
        self.assertEqual(pin, "c08456046140e5b0ccb6dfbcf49248a72013f964")
        self.assertRegex(pin, r"^[0-9a-f]{40}$")
        self.assertEqual(receipt["selection_ref"], pin)
        self.assertEqual(receipt["skill"], BUNDLE.name)
        self.assertEqual(receipt["listed_names"], [BUNDLE.name])
        self.assertEqual(receipt["list_scope"], "project")
        self.assertEqual(receipt["placement"], {".agents/skills/migration-planning": "copy"})
        for key in ("selected_removal", "lock_cleanup", "sibling_preserved", "no_global_install"):
            self.assertIs(receipt[key], True)
        self.assertEqual(receipt["selected_lock_names"], [BUNDLE.name])
        lock = receipt["lock"]
        self.assertEqual((lock["source"], lock["sourceType"], lock["ref"], lock["skillPath"]),
                         ("tugrulguner/skillpot", "github", pin, "skills/migration-planning/SKILL.md"))
        actual = {}
        for p in BUNDLE.rglob("*"):
            self.assertFalse(p.is_symlink(), p)
            if p.is_file():
                actual[p.relative_to(BUNDLE).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
        self.assertEqual(len(actual), 11)
        self.assertEqual(receipt["files"], {k: {"source_sha256": v, "installed_sha256": v} for k, v in actual.items()})
        self.assertFalse(set(actual) & {"expected/migration-plan.md", "expected/acceptance.md"})
        url = f"https://github.com/tugrulguner/skillpot/tree/{pin}"
        guide = (ROOT / "docs/migration-planning-first-use.md").read_text()
        self.assertEqual(re.findall(r"^npx .+$", guide, re.M), ["npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/c08456046140e5b0ccb6dfbcf49248a72013f964 --skill migration-planning"])
        self.assertIn("not in published SkillPot v0.8.0", guide)
        self.assertEqual(receipt["commands"][0], ["npx", "--yes", "skills@1.7.6", "add", url,
                                                  "--skill", BUNDLE.name, "--agent", "codex", "--yes"])
        self.assertEqual(receipt["commands"][1:], [
            ["npx", "--yes", "skills@1.7.6", "list", "--json"],
            ["npx", "--yes", "skills@1.7.6", "remove", BUNDLE.name, "--agent", "codex", "--yes"],
        ])
        for path in ("README.md", "catalog/README.md", "website/src/content/docs/index.mdx", "website/public/llms.txt"):
            text = (ROOT / path).read_text()
            self.assertIn("migration-planning-first-use.md", text)
            self.assertNotIn("tree/v0.8.0 --skill migration-planning", text)
