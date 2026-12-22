import copy
import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_incident_id_allocation_manifest import verify

SKELETON = Path("fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json")
ALLOCATED = Path("fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")


class IncidentIdAllocationManifestTests(unittest.TestCase):
    def setUp(self):
        self.skeleton = json.loads(SKELETON.read_text(encoding="utf-8"))
        self.allocated = json.loads(ALLOCATED.read_text(encoding="utf-8"))

    def test_committed_manifest_has_all_291_unique_ids(self):
        result = verify(self.skeleton, self.allocated)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["skeleton_rows"], 291)
        self.assertEqual(result["allocated_rows"], 291)
        self.assertEqual(result["unique_valid_incident_ids"], 291)
        self.assertFalse(result["target_records_generated"])
        self.assertFalse(result["canonical_ledger_mutated"])

    def test_duplicate_target_id_is_rejected(self):
        self.allocated["rows"][1]["target_incident_entity_id"] = self.allocated["rows"][0]["target_incident_entity_id"]
        self.assertIn("all 291 target incident IDs must be present and unique", verify(self.skeleton, self.allocated)["issues"])

    def test_row_reordering_is_rejected(self):
        self.allocated["rows"][0], self.allocated["rows"][1] = self.allocated["rows"][1], self.allocated["rows"][0]
        self.assertTrue(any("changed source identity/order" in x for x in verify(self.skeleton, self.allocated)["issues"]))

    def test_legacy_identity_change_is_rejected(self):
        self.allocated["rows"][0]["legacy_incident_id"] = "different"
        self.assertTrue(any("changed source identity/order" in x for x in verify(self.skeleton, self.allocated)["issues"]))

    def test_wrong_source_pin_is_rejected(self):
        self.allocated["source_pin"]["commit"] = "0" * 40
        self.assertIn("allocated manifest source pin differs from the approved immutable source", verify(self.skeleton, self.allocated)["issues"])

    def test_partial_allocation_is_rejected(self):
        self.allocated["rows"][0]["target_incident_entity_id"] = None
        self.allocated["rows"][0]["allocation_status"] = "PENDING_SEPARATE_AUTHORIZATION"
        self.assertTrue(any("not a valid inc_ UUIDv4" in x for x in verify(self.skeleton, self.allocated)["issues"]))

    def test_missing_authorization_reference_is_rejected(self):
        self.allocated["allocation_metadata"]["authorization_ref"] = "https://example.test"
        self.assertIn("authorization reference must point to the exact maintainer approval comment", verify(self.skeleton, self.allocated)["issues"])

    def test_invalid_uuid_version_is_rejected(self):
        self.allocated["rows"][0]["target_incident_entity_id"] = "inc_69a2ed0d-64d3-1438-a867-23958b1bec0a"
        self.assertTrue(any("not a valid inc_ UUIDv4" in x for x in verify(self.skeleton, self.allocated)["issues"]))

    def test_source_skeleton_remains_unallocated(self):
        altered = copy.deepcopy(self.skeleton)
        altered["rows"][0]["target_incident_entity_id"] = self.allocated["rows"][0]["target_incident_entity_id"]
        self.assertTrue(any("source skeleton rows must remain unallocated" in x for x in verify(altered, self.allocated)["issues"]))


if __name__ == "__main__":
    unittest.main()
