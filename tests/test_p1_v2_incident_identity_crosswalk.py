import copy
import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_incident_identity_crosswalk import evaluate


class IncidentIdentityCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(
            "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"
        )
        cls.manifest = json.loads(path.read_text(encoding="utf-8"))

    def test_pinned_skeleton_contains_291_unique_legacy_keys_and_no_target_ids(self):
        result = evaluate(self.manifest)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["row_count"], 291)
        self.assertEqual(result["unique_legacy_identity_count"], 291)
        self.assertEqual(result["target_incident_ids_allocated"], 0)
        self.assertEqual(result["source_snapshot_reconciliation"], "NOT_RUN")
        self.assertEqual(result["target_id_allocation"], "NOT_AUTHORIZED")

    def test_duplicate_legacy_key_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][1]["legacy_incident_id"] = invalid["rows"][0]["legacy_incident_id"]
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("must be unique" in issue for issue in result["issues"]))

    def test_target_id_allocation_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][0]["target_incident_entity_id"] = (
            "inc_00000000-0000-4000-8000-000000000001"
        )
        invalid["target_incident_ids_allocated"] = 1
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("must not contain an allocated target" in issue for issue in result["issues"]))

    def test_source_order_gap_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][7]["source_record_ordinal"] = 8
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("contiguous source ordinal" in issue for issue in result["issues"]))

    def test_unpinned_source_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["source_pin"]["blob_sha"] = "not-a-git-sha"
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("source_pin.blob_sha" in issue for issue in result["issues"]))


if __name__ == "__main__":
    unittest.main()
