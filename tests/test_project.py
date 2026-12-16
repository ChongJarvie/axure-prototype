import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "skills" / "axure-prototype"
EXAMPLE = SKILL / "references" / "project-example.json"


class ProjectCoverage(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.manifest = self.root / "coverage.json"
        self.rp = self.root / "project.rp"
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def cli(self, *args):
        self.manifest.write_text(json.dumps(self.plan), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-X", "utf8", str(SKILL / "scripts" / "check_project.py"),
             str(self.manifest), *map(str, args)], capture_output=True, encoding="utf-8", timeout=20,
        )

    def test_dialog_and_list_are_distinct_and_gaps_are_reported(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        for label in ("States: 0/4 observed", "Flows: 0/4 observed", "GAP add-dialog",
                      "GAP save-add", "OUT OF SCOPE"):
            self.assertIn(label, result.stdout)
        self.assertNotIn("no path from entry", result.stdout)

    def test_simulated_save_is_not_source_verified(self):
        self.rp.write_bytes(b"fixture, existence check only")
        self.plan["editor"] = "reopened"
        for row in self.plan["states"] + self.plan["flows"]:
            row["prototype"] = "verified"
            if row["id"] not in ("save-add", "forms-list-added"):
                row["source"] = "observed"
        result = self.cli("--require-complete", "--rp", self.rp)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("GAP save-add: source=blocked, prototype=verified", result.stdout)

    def test_strict_requires_any_claimed_completion_to_have_a_file(self):
        self.plan["editor"] = "reopened"
        for row in self.plan["states"] + self.plan["flows"]:
            row.update(prototype="verified", source="observed")
        self.assertEqual(self.cli("--require-complete").returncode, 2)
        self.assertEqual(self.cli("--require-complete", "--rp", self.rp).returncode, 2)
        self.rp.write_bytes(b"fixture, existence check only")
        result = self.cli("--require-complete", "--rp", self.rp)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Flows: 4/4 observed, 4/4 preview verified", result.stdout)

    def test_unknown_and_unreachable_states_are_caught(self):
        self.plan["flows"][0]["to"] = "missing"
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("open-add: flow references an unknown state", result.stderr)
        self.plan["flows"][0]["to"] = "add-dialog"
        self.plan["flows"].pop(0)
        self.assertIn("GAP add-dialog: no path from entry", self.cli().stdout)

    def test_duplicate_ids_and_blocked_without_reason_are_invalid(self):
        duplicate = copy.deepcopy(self.plan["states"][0])
        self.plan["states"].append(duplicate)
        self.assertIn("duplicate ID", self.cli().stderr)
        self.plan["states"].pop()
        del self.plan["flows"][-1]["note"]
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("explain inferred or blocked coverage", result.stderr)
