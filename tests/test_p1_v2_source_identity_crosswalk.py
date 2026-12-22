import copy
import json
import unittest
from pathlib import Path
from scripts.check_p1_v2_source_identity_crosswalk import evaluate

class SourceIdentityCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json")
        cls.manifest = json.loads(path.read_text(encoding="utf-8"))

    def test_pinned_skeleton_has_866_unique_ids_and_no_allocated_targets(self):
        result = evaluate(self.manifest)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["row_count"], 866)
        self.assertEqual(result["unique_legacy_source_id_count"], 866)
        self.assertEqual(result["target_source_ids_allocated"], 0)

    def test_duplicate_legacy_source_id_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][1]["legacy_source_id"] = invalid["rows"][0]["legacy_source_id"]
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("must be unique" in issue for issue in result["issues"]))

    def test_target_id_allocation_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][0]["target_source_id"] = "src_00000000-0000-4000-8000-000000000001"
        invalid["target_source_ids_allocated"] = 1
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("must not contain an allocated target" in issue for issue in result["issues"]))

    def test_global_source_order_gap_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][7]["source_record_ordinal"] = 8
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("contiguous global source ordinal" in issue for issue in result["issues"]))

    def test_url_deduplication_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["url_based_deduplication_authorized"] = True
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("URL-based deduplication" in issue for issue in result["issues"]))

    def test_wrong_source_pin_is_rejected(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["source_pin"]["blob_sha"] = "0" * 40
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("source_pin.blob_sha" in issue for issue in result["issues"]))

    def test_array_pointer_must_match_source_ordinal(self):
        invalid = copy.deepcopy(self.manifest)
        invalid["rows"][0]["legacy_field_path"] = "/sources/1/source_id"
        result = evaluate(invalid)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("source-array ordinal" in issue for issue in result["issues"]))

if __name__ == "__main__":
    unittest.main()
