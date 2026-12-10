"""Offline integrity checks for one authored evidence index, not a report grader."""
import json
from pathlib import Path
import re
import unittest

PACKET = Path(__file__).resolve().parents[1] / "examples/audit-evidence-proposal"
HEADINGS = (
    "Scope and handling", "Records and provenance", "Assertion map",
    "Contradictions, gaps and exceptions", "Handoff",
)


def record_at(record, path):
    if not path.startswith("/"):
        raise ValueError(path)
    for part in path[1:].split("/"):
        record = record[part.replace("~1", "/").replace("~0", "~")]
    return record


def audit_bindings(report, assertions, records, edges):
    blocks = re.split(r"^## (.+)$", report, flags=re.M)
    if tuple(blocks[1::2]) != HEADINGS:
        return False
    parts = dict(zip(blocks[1::2], blocks[2::2]))
    ledger = parts["Assertion map"]
    found = re.findall(r"^- \*\*(A[0-9]+):\*\* (.+)$", ledger, re.M)
    if len(found) != len(assertions) or dict(found) != assertions:
        return False
    if sorted(re.findall(r"^\| (S[0-9]+) \|", parts["Records and provenance"], re.M)) != sorted(records):
        return False
    rows = re.findall(r"^\| (A[0-9]+) \| (.*) \|$", report, re.M)
    if rows != re.findall(r"^\| (A[0-9]+) \| (.*) \|$", ledger, re.M):
        return False
    observed = []
    try:
        for assertion, rest in rows:
            record, pointers, relation, reason = rest.split(" | ")
            if assertion not in assertions or not reason.strip():
                return False
            for path in pointers.split("; "):
                record_at(records[record], path)
            observed.append([assertion, record, pointers, relation])
    except (KeyError, TypeError, ValueError):
        return False
    return sorted(observed) == sorted(edges)


class AuditEvidenceProposalTests(unittest.TestCase):
    def setUp(self):
        self.assertions = self.load("assertions.json")
        self.records = self.load("sources/records.json")
        self.edges = self.load("expected/acceptance.json")["edges"]
        self.report = (PACKET / "expected/evidence-index.md").read_text()

    def load(self, path):
        return json.loads((PACKET / path).read_text())

    def test_frozen_index_and_sections(self):
        self.assertTrue(audit_bindings(self.report, self.assertions, self.records, self.edges))
        self.assertEqual({e[0] for e in self.edges}, set(self.assertions))
        self.assertEqual({e[1] for e in self.edges}, set(self.records))
        self.assertNotRegex(self.report, r"/Users/|/private/var/")

    def test_control_and_targeted_binding_mutations(self):
        row = next(line for line in self.report.splitlines() if line.startswith("| A2 |"))
        harmless = self.report + "\n"
        self.assertTrue(audit_bindings(harmless, self.assertions, self.records, self.edges))
        mutants = {
            "wrong relation": self.report.replace(row, row.replace("conflicts within scope", "corroborates within scope")),
            "wrong pointer": self.report.replace(row, row.replace("/source_commit", "/nonexistent")),
            "wrong section": self.report.replace(row + "\n", "").replace("## Handoff\n", "## Handoff\n" + row + "\n"),
            "duplicate edge": self.report.replace(row, row + "\n" + row),
        }
        for label, report in mutants.items():
            with self.subTest(label=label):
                self.assertNotEqual(report, self.report)
                self.assertFalse(audit_bindings(report, self.assertions, self.records, self.edges))

    def test_frozen_distinct_routes_and_record_identity(self):
        publication, preparation, install, website, earlier = (self.records[f"S{i}"] for i in range(1, 6))
        self.assertIs(publication["release"]["isDraft"], False)
        self.assertIs(publication["release"]["isPrerelease"], False)
        refs = publication["refs"]
        self.assertNotEqual(refs["refs/tags/v0.6.0"], refs["refs/tags/v0.6.0^{}"])
        self.assertEqual(refs["refs/tags/v0.6.0^{}"], install["expected_commit"])
        self.assertNotEqual(install["expected_commit"], preparation["source_commit"])
        self.assertIn("not a published v0.6.0 tag", preparation["scope"])
        self.assertEqual(install["command"][6], "performance-investigation")
        self.assertEqual(install["lock_entry"]["ref"], "v0.6.0")
        self.assertEqual(len(install["retained_sha256"]), 11)
        self.assertTrue(website["served_command"].endswith("--skill claim-check"))
        self.assertIn("tree/044213fd00343e94b4d389c3ca2c0f2909feb79f --skill claim-check", earlier["line"])


if __name__ == "__main__":
    unittest.main()
