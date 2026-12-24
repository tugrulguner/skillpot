"""Offline consistency checks for one authored design, not a plan grader."""
import hashlib
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "examples/architecture-planning-proposal"
HEADINGS = ["Decision and constraints", "Current path", "Alternatives",
            "Recommended design", "Delivery and verification", "Open decisions"]


class ArchitecturePlanningProposal(unittest.TestCase):
    def test_input_snapshot_and_observed_cases(self):
        raw = (CASE / "inputs/packet.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "506b95a2b900e436fbe6b6ea7c299fa79bc417230d7116719e19aba2c3260a22")
        packet = json.loads(raw)
        probe = packet["probe"]
        self.assertEqual(packet["revision"], probe["commit"])
        for source in packet["sources"].values():
            self.assertEqual(len(source["text"].splitlines()), source["end"] - source["start"] + 1)
        current = packet["sources"]["MAP"]["text"]
        line = current.splitlines(keepends=True)[5]
        self.assertEqual(line.count("/tree/v0.7.0 --skill claim-check"), 1)
        stale = line.replace("/tree/v0.7.0", "/tree/v0.6.0")
        cases = [("baseline", current, 0), ("stale-only", current.replace(line, stale), 1),
                 ("conflict", current.replace(line, stale + line), 0), ("restored", current, 0)]
        self.assertEqual(probe["results"], [
            {"case": name, "exit": code, "map_sha256": hashlib.sha256(text.encode()).hexdigest()}
            for name, text, code in cases
        ])

    def test_plan_sections_and_source_ranges(self):
        task = (CASE / "task.md").read_text()
        proposal = (ROOT / "docs/architecture-planning-proposal.md").read_text()
        plan = (CASE / "expected/architecture-plan.md").read_text()
        sources = json.loads((CASE / "inputs/packet.json").read_text())["sources"]
        parts = re.split(r"^## (.+)$", plan, flags=re.M)
        self.assertEqual(parts[1::2], HEADINGS)
        sections = dict(zip(HEADINGS, parts[2::2]))
        for heading in HEADINGS:
            self.assertIn(heading, task)
            self.assertIn(heading, proposal)
            self.assertTrue(sections[heading].strip())
        for req in ("R1", "R2", "R3"):
            for heading in (HEADINGS[0], HEADINGS[3], HEADINGS[4]):
                self.assertIn(req, sections[heading])
        citations = re.findall(r"\b([A-Z]+):(\d+)(?:–(\d+))?", plan)
        self.assertEqual({key for key, _, _ in citations}, set(sources))
        for key, first, last in citations:
            source = sources[key]
            self.assertTrue(source["start"] <= int(first) <= int(last or first) <= source["end"])
        self.assertIn("conflict passed", sections["Current path"])
        self.assertIn("checks below are unrun", sections["Delivery and verification"])
        self.assertNotIn("expected/", task)
        self.assertEqual({p.name for p in (CASE / "inputs").iterdir()}, {"packet.json"})
