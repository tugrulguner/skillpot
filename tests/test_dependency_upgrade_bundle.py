"""Standalone source/receipt checks, not a live task or installer replay."""
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/dependency-upgrade"
CASE = ROOT / "examples/dependency-upgrade-proposal"


class DependencyUpgradeBundleTests(unittest.TestCase):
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
        expected = (CASE / "expected/dependency-upgrade.md").read_text()
        self.assertEqual(re.findall(r"^## .+$", template, re.M), re.findall(r"^## .+$", expected, re.M))
        practice = BUNDLE / "assets/practice"
        files = {"inputs/case.json", "inputs/deploy.txt", "inputs/sources.md", "inputs/svg-selectors.test.mjs"}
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
        for term in ("exclusive", "dangling", "partial", "nested", "unresolved", "peer",
                     "negative control", "override", "placeholder", "stop", "rollback", "untrusted",
                     "defer", "proceed", "backport", "registry", "installed", "closure"):
            self.assertIn(term, body.lower())
        self.assertIn("dependency-upgrade.md", (practice / "task.md").read_text())
