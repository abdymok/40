import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_p1_v2_consumer_transport_feed import build_transport_feed

REPO_ROOT = Path(__file__).resolve().parents[1]
COMMITTED_FEED = REPO_ROOT / "fatality-ledger/consumer-preview/p1-v2-consumer-transport-0.1.0-proposed.json"


class ConsumerTransportFeedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.feed = build_transport_feed(REPO_ROOT)
        cls.committed = json.loads(COMMITTED_FEED.read_text(encoding="utf-8"))

    def test_generated_feed_matches_committed_candidate_snapshot(self):
        self.assertEqual(self.feed, self.committed)

    def test_explicit_D_A_P_semantics_and_freeze_reference(self):
        self.assertEqual(self.feed["transport_feed_status"], "PROPOSED_NOT_FROZEN")
        self.assertEqual(self.feed["freeze_id"], "P1-V2-FREEZE-2026-12-22-01")
        self.assertEqual(self.feed["measures"]["D"]["value"], 666)
        self.assertEqual(self.feed["measures"]["D"]["definition"], "documented_deaths")
        self.assertIsNone(self.feed["measures"]["A"]["value"])
        self.assertEqual(self.feed["measures"]["A"]["status"], "NOT_COMPUTED")
        self.assertEqual(self.feed["measures"]["P"]["value"], 616)
        self.assertEqual(self.feed["measures"]["P"]["as_of_date"], "2026-12-21")
        self.assertEqual(self.feed["measures"]["P"]["history_status"], "PARTIAL")
        self.assertEqual(self.feed["measures"]["P"]["per_incident_allocation"], "NOT_ALLOCATED")

    def test_complete_identity_join_and_documented_death_reconciliation(self):
        self.assertEqual(self.feed["record_counts"], {
            "incidents": 291,
            "source_metadata_references": 866,
        })
        self.assertEqual(sum(row["documented_deaths_D"] for row in self.feed["records"]), 666)
        self.assertEqual(len({row["incident_entity_id"] for row in self.feed["records"]}), 291)
        source_ids = [
            source["source_id"]
            for row in self.feed["records"]
            for source in row["source_refs"]
        ]
        self.assertEqual(len(source_ids), 866)
        self.assertEqual(len(set(source_ids)), 866)

    def test_source_references_are_metadata_only_and_no_legacy_A_is_imported(self):
        serialized = json.dumps(self.feed)
        self.assertNotIn("accepted_incident_contribution", serialized)
        self.assertNotIn("public_minimum_contribution", serialized)
        self.assertEqual(self.feed["lineage_limits"]["source_version_records"], 0)
        self.assertEqual(self.feed["lineage_limits"]["claim_source_links"], 0)
        self.assertTrue(self.feed["lineage_limits"]["source_references_are_metadata_only"])
        self.assertFalse(self.feed["lineage_limits"]["legacy_assessment_imported"])
        for row in self.feed["records"]:
            for source in row["source_refs"]:
                self.assertEqual(source["relationship_status"], "LEGACY_METADATA_REFERENCE_ONLY")
                self.assertIsNone(source["source_version_id"])
                self.assertIsNone(source["claim_source_link_id"])


if __name__ == "__main__":
    unittest.main()
