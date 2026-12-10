"""Offline bindings for one authored report, not a release or report validator."""

import json
import re
import unittest
from pathlib import Path

PACKET = Path(__file__).resolve().parents[1] / "examples/release-verification-proposal"
HEADINGS = (
    "Decision and boundary", "Identities and evidence",
    "Published artifacts and upstream gates", "Discovery and deployment",
    "Consumer result", "Disposition and next check",
)


def selection(line, skill):
    match = re.search(
        r"npx skills@1\.7\.6 add https://github\.com/tugrulguner/skillpot/tree/"
        rf"([^ ]+) --skill {skill}(?![a-z0-9-])", line,
    )
    if match is None:
        raise ValueError(f"missing selected installer command for {skill}")
    return match.group(1)


class WorkedReleaseReportTest(unittest.TestCase):
    def setUp(self):
        self.source = json.loads((PACKET / "sources/observations.json").read_text())
        self.report = (PACKET / "expected/release-verification.md").read_text()

    def test_source_and_report_gate_bindings(self):
        src = self.source
        self.assertEqual(src["tag_commit"], "98475fb636a31c562adc2ef4071cdaf8df61ec35")
        self.assertIn(f'{src["tag_commit"]}\trefs/tags/v0.6.0^{{}}', src["tag_refs"])
        release = src["release_api"]
        self.assertEqual(release["tag_name"], "v0.6.0")
        self.assertIs(release["draft"], False)
        self.assertIs(release["prerelease"], False)
        names = src["tag_skill_entrypoints"]
        self.assertEqual(len(names), 19)
        self.assertEqual(names, sorted(set(names)))
        self.assertTrue({"claim-check", "decision-brief"} <= set(names))
        self.assertNotEqual(src["preparation_receipt"]["source_commit"], src["tag_commit"])
        self.assertEqual(src["preparation_to_tag_skill_diff_names"], [])
        sections = re.split(r"^## (.+)$", self.report, flags=re.M)
        self.assertEqual(tuple(sections[1::2]), HEADINGS)
        blocks = dict(zip(sections[1::2], sections[2::2]))
        verdicts = {}
        for checkpoint, expected_refs in (
            ("before", ("v0.5.0", "044213fd00343e94b4d389c3ca2c0f2909feb79f")),
            ("after", ("v0.6.0", "v0.6.0")),
        ):
            marker = "pre" if checkpoint == "before" else "post"
            snapshot = src["discovery_source"][src[f"{marker}_alignment"]]
            expected = {"P": "PASS", "D3": "UNVERIFIED", "C1": "UNVERIFIED", "C2": "UNVERIFIED"}
            for idx, (path, skill) in enumerate((
                ("README.md", "decision-brief"),
                ("website/src/content/docs/index.mdx", "claim-check"),
            )):
                record = snapshot[path]
                ref = selection(record["text"], skill)
                self.assertEqual(ref, expected_refs[idx])
                gate = f"D{idx + 1}"
                expected[gate] = "PASS" if ref == "v0.6.0" else "FAIL"
                location = f'{Path(path).name}:{record["line"]}'
                self.assertIn(location, blocks["Discovery and deployment"])
            for gate, verdict in expected.items():
                heading = HEADINGS[2 if gate == "P" else 3 if gate.startswith("D") else 4]
                gate_id = f"{gate}-{checkpoint}"
                pattern = rf"^\| {gate_id} \| (.*) \|$"
                rows = re.findall(pattern, self.report, re.M)
                self.assertEqual(len(rows), 1, gate_id)
                self.assertEqual(re.findall(pattern, blocks[heading], re.M), rows)
                cells = rows[0].split(" | ")
                self.assertEqual(len(cells), 4)
                self.assertTrue(cells[0].startswith("Required"))
                self.assertEqual(cells[-1], verdict, gate_id)
                verdicts[gate_id] = verdict
        accepted = json.loads((PACKET / "expected/acceptance.json").read_text())
        self.assertEqual(accepted["gate_verdicts"], verdicts)
        self.assertIn("**Before alignment: NOT QUALIFIED.**", blocks[HEADINGS[0]])
        self.assertIn("**After alignment: UNVERIFIED.**", blocks[HEADINGS[0]])
