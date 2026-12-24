import json
import os
import unittest
from pathlib import Path

OUTPUT = Path(os.environ.get("P1_V2_CANDIDATE_DIR", "build/p1-v2-candidate-records"))


class CandidateRecordSetAcceptanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((OUTPUT / "candidate-generation-manifest.json").read_text(encoding="utf-8"))
        cls.incidents = json.loads((OUTPUT / "incidents.json").read_text(encoding="utf-8"))
        cls.sources = json.loads((OUTPUT / "sources.json").read_text(encoding="utf-8"))
        cls.revisions = json.loads((OUTPUT / "revision_annotations.json").read_text(encoding="utf-8"))
        cls.mappings = json.loads((OUTPUT / "legacy_mappings.json").read_text(encoding="utf-8"))

    def test_exact_candidate_population(self):
        self.assertEqual(self.manifest["status"], "PASS")
        self.assertEqual(self.manifest["generation_state"], "CANDIDATE_ONLY_NOT_PRODUCTION")
        self.assertEqual(self.manifest["record_counts"], {
            "incidents": 291,
            "sources": 866,
            "revision_annotations": 375,
            "legacy_mappings": 1732,
        })
        self.assertEqual(self.manifest["total_candidate_records"], 3264)

    def test_all_identity_sets_are_unique(self):
        self.assertEqual(len({r["incident_entity_id"] for r in self.incidents}), 291)
        self.assertEqual(len({r["source_id"] for r in self.sources}), 866)
        self.assertEqual(len({r["revision_annotation_id"] for r in self.revisions}), 375)
        self.assertEqual(len({r["legacy_mapping_id"] for r in self.mappings}), 1732)

    def test_every_cross_record_reference_resolves(self):
        incident_ids = {r["incident_entity_id"] for r in self.incidents}
        source_ids = {r["source_id"] for r in self.sources}
        source_crosswalk = json.loads(Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json").read_text(encoding="utf-8"))
        legacy_source_ids = {r["legacy_source_id"] for r in source_crosswalk["rows"]}
        self.assertTrue(all(r["incident_id"] in incident_ids for r in self.revisions))
        self.assertEqual(source_ids, {r["target_source_id"] for r in source_crosswalk["rows"]})
        self.assertTrue(all(r["source_record_id"] in legacy_source_ids for r in self.mappings))

    def test_sources_remain_versionless_without_preserved_content(self):
        self.assertTrue(all(r["current_version_id"] is None for r in self.sources))
        self.assertEqual(self.manifest["source_version_records"], 0)
        self.assertEqual(self.manifest["claim_source_links"], 0)

    def test_no_timing_assertion_or_semantic_time_inference(self):
        self.assertEqual(self.manifest["timing_assertions"], 0)
        self.assertTrue(all(r["proposed_revision_kind"] is None for r in self.revisions))
        self.assertTrue(all(any(c["field_path"] == "/incident_date" for c in r["legacy_field_captures"])
                            for r in self.incidents))

    def test_revision_raw_presence_states_are_preserved(self):
        old_null = sum(r["legacy_old_value_raw"]["presence_state"] == "explicit_null" for r in self.revisions)
        effective_null = sum(r["legacy_effective_at_raw"]["presence_state"] == "explicit_null" for r in self.revisions)
        revision_type_absent = sum(r["legacy_revision_type_raw"]["presence_state"] == "absent" for r in self.revisions)
        self.assertEqual(old_null, 290)
        self.assertEqual(effective_null, 61)
        self.assertEqual(revision_type_absent, 318)

    def test_legacy_mapping_occurrences_are_exactly_043_and_046(self):
        counts = {
            mapping_id: sum(r["canonical_mapping_plan_id"] == mapping_id for r in self.mappings)
            for mapping_id in ("LMAP-043", "LMAP-046")
        }
        self.assertEqual(counts, {"LMAP-043": 866, "LMAP-046": 866})
        self.assertTrue(all(r["mapping_status"] == "confirmed" for r in self.mappings))

    def test_candidate_output_does_not_mutate_canonical_or_dap(self):
        self.assertFalse(self.manifest["production_data_mutated"])
        self.assertFalse(self.manifest["canonical_ledger_mutated"])
        self.assertFalse(self.manifest["public_export_changed"])
        self.assertEqual((self.manifest["D"], self.manifest["P"], self.manifest["A"]), (666, 616, "NOT_COMPUTED"))


if __name__ == "__main__":
    unittest.main()
