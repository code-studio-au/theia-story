#!/usr/bin/env python3
"""Self-tests for Story approval tooling; no Rust runtime validation."""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from validate_records import validate
from export_preflight import preflight
from simulate_q001 import simulate

class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads((ROOT / "human_q001_review.json").read_text())

    def test_q001_draft_record_is_well_formed(self):
        self.assertEqual(validate(self.record), [])

    def test_all_six_contact_orders(self):
        import itertools
        for order in itertools.permutations(("darian", "anwen", "brenna")):
            self.assertTrue(simulate([*order, "elara"]))

    def test_early_completion_and_missing_contacts_denied(self):
        self.assertFalse(simulate(["elara", "darian", "anwen", "brenna"]))
        for missing in ("darian", "anwen", "brenna"):
            self.assertFalse(simulate([x for x in ("darian", "anwen", "brenna") if x != missing] + ["elara"]))

    def test_export_refuses_draft(self):
        errors = preflight(self.record)
        self.assertIn("record is not approved", errors)
        self.assertIn("runtime ID missing", errors)

    def test_fake_approval_cannot_bypass_import_gate(self):
        record = copy.deepcopy(self.record)
        record["status"] = "approved"
        record["mmo_runtime_id"] = "theia.quest.fake"
        record["approval"] = {"reviewer": "test-only", "approved_at": "2026-12-17"}
        record["checks"] = [{"id":"synthetic","result":"pass","evidence":"test-only"}]
        self.assertTrue(validate(record))
        self.assertIn("exact MMO quest definition missing", preflight(record))

    def test_cli_export_refuses_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = pathlib.Path(tmp) / "catalog.json"
            p = subprocess.run([sys.executable, str(ROOT / "export_preflight.py"), str(ROOT / "human_q001_review.json"), "--output", str(output)], capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertFalse(output.exists())

if __name__ == "__main__":
    unittest.main()
