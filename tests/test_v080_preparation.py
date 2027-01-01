"""Frozen source selection; no claim about a public tag or agent behavior."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REL = ROOT / "docs/releases"
PIN = "2c430e1fcc0448abba863c7eab5e8b3c9737a42a"
NEW = {"architecture-planning", "example-regression-check", "change-qualification"}


def load(name):
    return json.loads((REL / name).read_bytes())


class V080Preparation(unittest.TestCase):
    def test_selected_installations(self):
        record = load("v0.8.0-distribution.json")
        self.assertEqual(record["source_commit"], PIN)
        self.assertEqual(record["skills_tree"], "9dff1bbbcb2fa6198caf335bd29d8cf4f9e9392e")
        self.assertEqual(record["previous_commit"], "6aeda1277d72525cdbebc1ade7cfc902cfdb3ec4")
        previous = load("v0.6.0-distribution.json")["skills"] | load("v0.7.0-distribution.json")["skills"]
        skills = record["skills"]
        self.assertEqual(set(skills), set(previous) | NEW)
        self.assertEqual(len(skills), 24)
        self.assertEqual(set(skills) | {"flaky-test-investigation", "dependency-upgrade", "migration-planning"}, {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")})
        self.assertEqual(sum(len(r["files"]) for r in skills.values()), 182)
        cli = ["npx", "--yes", "skills@1.7.6"]
        for name, r in skills.items():
            with self.subTest(skill=name):
                self.assertEqual((r["skill"], r["source_commit"], r["selection_ref"]), (name, PIN, PIN))
                self.assertEqual((r["agent"], r["installer"], r["node"]), ("codex", "skills@1.7.6", "v26.12.1"))
                self.assertEqual(r["commands"], [
                    cli + ["add", f"https://github.com/tugrulguner/skillpot/tree/{PIN}", "--skill", name,
                           "--agent", "codex", "--yes"], cli + ["list", "--json"],
                    cli + ["remove", name, "--agent", "codex", "--yes"]])
                self.assertEqual(r["placement"], {f".agents/skills/{name}": "copy"})
                self.assertEqual(r["list_scope"], "project")
                self.assertEqual(r["listed_names"], [name])
                self.assertEqual(r["selected_lock_names"], [name])
                lock = r["lock"]
                self.assertEqual((lock["source"], lock["sourceType"], lock["ref"], lock["skillPath"]),
                                 ("tugrulguner/skillpot", "github", PIN, f"skills/{name}/SKILL.md"))
                for key in ("selected_removal", "lock_cleanup", "sibling_preserved", "no_global_install"):
                    self.assertIs(r[key], True)
                bundle = ROOT / "skills" / name
                self.assertFalse(bundle.is_symlink())
                files = {}
                for p in bundle.rglob("*"):
                    self.assertFalse(p.is_symlink())
                    if p.is_file():
                        h = hashlib.sha256(p.read_bytes()).hexdigest()
                        files[p.relative_to(bundle).as_posix()] = dict(source_sha256=h, installed_sha256=h)
                self.assertEqual(r["files"], files)
                if name in {"audit-evidence", "release-verification"}:
                    self.assertEqual(files, previous[name]["files"])
                elif name in previous:
                    self.assertEqual({k: v["source_sha256"] for k, v in files.items()}, previous[name]["source_files"])

    def test_held_sources(self):
        record = load("v0.8.0-freshness.json")
        catalog = json.loads((ROOT / "catalog/modepot-sources.json").read_bytes())["skills"]
        packages = {p["name"]: p for p in record["packages"]}
        self.assertCountEqual([p["name"] for p in record["packages"]], [p["name"] for p in catalog])
        old = {p["name"]: p["checks"] for p in load("v0.7.0-freshness.json")["packages"]}
        for skill in catalog:
            name = skill["name"]
            package = packages[name]
            repo = skill["upstream_repository"]
            self.assertEqual(package["repository"], repo)
            refs = record["repositories"][repo]
            checks = package["checks"]
            self.assertEqual(checks["held_guide"]["sha256"], skill["upstream_sha256"])
            self.assertEqual(checks["held_license"]["sha256"], skill["license_sha256"])
            for label, rev in [("held", skill["upstream_revision"]), ("default", refs["default_commit"]),
                               ("release", refs["latest_release_commit"])]:
                self.assertRegex(rev, r"^[0-9a-f]{40}$")
                for kind, path in [("guide", skill["upstream_path"]), ("license", skill["upstream_license_path"])]:
                    entry = checks[f"{label}_{kind}"]
                    self.assertEqual(entry["url"], f"https://raw.githubusercontent.com/{repo}/{rev}/{path}")
                    self.assertRegex(entry["sha256"], r"^[0-9a-f]{64}$")
            self.assertCountEqual(package["changed_since_v070"],
                                  [k for k in checks if checks[k]["sha256"] != old[name][k]["sha256"]])

    def test_publication_boundary(self):
        notes = (REL / "v0.8.0.md").read_text()
        self.assertIn(PIN, notes)
        publication, historical = notes.split("\n---\n", 1)
        self.assertIn("**Published:** [SkillPot v0.8.0]", publication)
        self.assertIn("df0ddd0f4bfe7d9d13bd53531e39acaf86c75ca4", publication)
        self.assertIn("**Not published.**", historical)
        self.assertIn("**Older-command warning:**", notes)
        command = "npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.8.0 --skill "
        self.assertCountEqual(re.findall(r"^npx .+$", notes, re.M), [command + n for n in NEW])
        for f in ("README.md", "docs/quickstart.md", "catalog/README.md", "website/public/llms.txt",
                  "website/src/content/docs/index.mdx"):
            text = (ROOT / f).read_text()
            self.assertIn("v0.9.0.md", text)
            self.assertIn("v0.9.0", text)
            self.assertIn("tree/v0.9.0", text)
            self.assertNotIn("tree/v0.8.0", text)
            self.assertNotIn("v0.9.0 preparation", text)
