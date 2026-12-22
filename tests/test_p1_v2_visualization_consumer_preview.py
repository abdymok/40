import json
import os
import unittest
from pathlib import Path

from scripts.build_p1_v2_visualization_consumer_preview import build_preview

CANDIDATE = Path(os.environ["P1_V2_CANDIDATE_DIR"])
REPORTS = Path(os.environ["P1_V2_REPORTS_DIR"])
CROSSWALK = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")


class VisualizationConsumerPreviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.feed = build_preview(CANDIDATE, REPORTS, CROSSWALK)

    def test_feed_is_proposed_candidate_only_and_pins_the_frozen_contract(self):
        self.assertTrue(self.feed["candidate_only"])
        self.assertEqual(self.feed["feed_contract_status"], "PROPOSED_NOT_FROZEN")
        self.assertEqual(self.feed["freeze_id"], "P1-V2-FREEZE-2026-12-22-01")
        self.assertEqual(self.feed["consumer_targets"], ["the-ladder", "the_black_square"])

    def test_measures_are_separate_and_unambiguous(self):
        measures = self.feed["measures"]
        self.assertEqual(measures["D"]["value"], 666)
        self.assertEqual(measures["D"]["definition"], "documented_deaths")
        self.assertIsNone(measures["A"]["value"])
        self.assertEqual(measures["A"]["status"], "NOT_COMPUTED")
        self.assertEqual(measures["P"]["value"], 616)
        self.assertEqual(measures["P"]["as_of_date"], "2026-12-21")
        self.assertEqual(measures["P"]["history_status"], "PARTIAL")
        self.assertEqual(measures["P"]["per_incident_allocation"], "NOT_ALLOCATED")

    def test_all_incident_and_source_identity_references_resolve(self):
        self.assertEqual(self.feed["record_counts"], {
            "incidents": 291,
            "source_metadata_references": 866,
        })
        self.assertEqual(sum(r["documented_deaths_D"] for r in self.feed["records"]), 666)
        self.assertEqual(len({r["incident_entity_id"] for r in self.feed["records"]}), 291)
        self.assertTrue(all(r["source_refs"] for r in self.feed["records"]))
        self.assertTrue(all(s["source_id"] and s["legacy_source_id"]
                            for r in self.feed["records"] for s in r["source_refs"]))

    def test_source_references_are_metadata_only_not_claim_links(self):
        self.assertEqual(self.feed["lineage_limits"]["source_version_records"], 0)
        self.assertEqual(self.feed["lineage_limits"]["claim_source_links"], 0)
        self.assertTrue(self.feed["lineage_limits"]["source_references_are_metadata_only"])
        for record in self.feed["records"]:
            for source in record["source_refs"]:
                self.assertEqual(source["relationship_status"], "LEGACY_METADATA_REFERENCE_ONLY")
                self.assertIsNone(source["source_version_id"])
                self.assertIsNone(source["claim_source_link_id"])

    def test_legacy_A_and_per_incident_P_are_never_imported(self):
        serialized = json.dumps(self.feed)
        self.assertNotIn("accepted_incident_contribution", serialized)
        self.assertNotIn("public_minimum_contribution", serialized)
        self.assertFalse(self.feed["lineage_limits"]["legacy_accepted_incident_contribution_imported"])
        self.assertEqual(self.feed["lineage_limits"]["timing_assertions_created"], 0)


if __name__ == "__main__":
    unittest.main()
