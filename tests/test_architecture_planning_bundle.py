"""Standalone source/receipt checks, not a live task or installer replay."""
import hashlib
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/architecture-planning"
CASE = ROOT / "examples/architecture-planning-proposal"


class ArchitecturePlanningBundleTests(unittest.TestCase):
    def test_entry_point_resources_and_input_only_mirror(self):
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
        expected = (CASE / "expected/architecture-plan.md").read_text()
        self.assertEqual(re.findall(r"^## .+$", template, re.M), re.findall(r"^## .+$", expected, re.M))
        practice = BUNDLE / "assets/practice"
        self.assertEqual({p.relative_to(practice).as_posix() for p in practice.rglob("*") if p.is_file()},
                         {"README.md", "request.md", "inputs/packet.json"})
        for installed, original in (("request.md", "task.md"), ("inputs/packet.json", "inputs/packet.json")):
            self.assertEqual((practice / installed).read_bytes(), (CASE / original).read_bytes())

        self.assertEqual((BUNDLE / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
        for term in ("exclusive", "dangling", "partial", "assumption", "rollback", "independent", "unrun"):
            self.assertIn(term, body.lower())
        self.assertEqual({p.relative_to(BUNDLE).as_posix() for p in BUNDLE.rglob("*") if p.is_file()}, {
            "LICENSE", "SKILL.md", "compatibility.md", "provenance.md", "assets/report-template.md",
            "assets/checklist.md", "assets/practice/README.md", "assets/practice/request.md",
            "assets/practice/inputs/packet.json"})
