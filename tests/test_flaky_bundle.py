"""Standalone source/receipt checks, not a live task or installer replay."""
import hashlib
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/flaky-test-investigation"
CASE = ROOT / "examples/flaky-test-investigation-proposal"


class FlakyTestBundleTests(unittest.TestCase):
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
        expected = (CASE / "expected/flaky-test.md").read_text()
        self.assertEqual(re.findall(r"^## .+$", template, re.M), re.findall(r"^## .+$", expected, re.M))
        practice = BUNDLE / "assets/practice"
        files = {"inputs/failure.txt", "inputs/context.md", "inputs/controls.json", "inputs/probe.py"}
        for rel in files:
            self.assertEqual((practice / rel).read_bytes(), (CASE / rel).read_bytes())
        sources = {"test.txt": ("tests/test_verification_loop_example.py", 380, 394),
                   "runner.txt": ("examples/verification-loop/replay.py", 116, 133)}
        for name, (source, start, end) in sources.items():
            lines = (ROOT / source).read_bytes().splitlines(keepends=True)
            self.assertEqual((practice / name).read_bytes(), b"".join(lines[start-1:end]))
        files.update(sources)
        self.assertFalse(BUNDLE.is_symlink())
        for path in BUNDLE.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
        inventory = {p.relative_to(BUNDLE).as_posix() for p in BUNDLE.rglob("*") if p.is_file()}
        self.assertEqual(inventory, {"SKILL.md", "compatibility.md", "provenance.md",
            "assets/report-template.md", "assets/checklist.md"} |
            {"assets/practice/" + name for name in files | {"README.md", "task.md"}})
        for term in ("exclusive", "dangling", "partial", "injected", "unresolved", "restored",
                     "seed", "quarantine", "placeholder", "stop", "attempt", "untrusted"):
            self.assertIn(term, body.lower())
        self.assertIn("flaky-test.md", (practice / "task.md").read_text())
