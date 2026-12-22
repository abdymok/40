import copy
import json
import re
import subprocess
import unittest
from pathlib import Path

from scripts.allocate_p1_v2_legacy_mapping_ids import (
    AUTH_REF,
    AUTHORIZED_AT,
    AUTHORIZED_BY,
    SOURCE_COMMIT,
    SOURCE_PATH,
    build_manifest,
)

PLAN = Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
SOURCE_MANIFEST = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")
ALLOCATED = Path("fatality-ledger/p1-audit/LEGACY-MAPPING-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")
ID_RE = re.compile(r"^lmap_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")


def fixtures():
    raw = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{SOURCE_PATH}"])
    incidents = json.loads(raw.decode("utf-8"))
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    sources = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    return incidents, plan, sources


class LegacyMappingIdentityAllocationTests(unittest.TestCase):
    def setUp(self):
        self.incidents, self.plan, self.sources = fixtures()
        self.manifest = build_manifest(
            self.incidents, self.plan, self.sources,
            allocated_at="2026-12-22T12:15:00Z",
        )

    def test_allocates_1732_unique_lmap_uuid4_ids(self):
        rows = self.manifest["rows"]
        ids = [r["target_legacy_mapping_id"] for r in rows]
        self.assertEqual(len(rows), 1732)
        self.assertEqual(len(set(ids)), 1732)
        self.assertTrue(all(ID_RE.fullmatch(x) for x in ids))

    def test_each_source_has_exactly_the_two_approved_mapping_occurrences(self):
        by_source = {}
        for row in self.manifest["rows"]:
            by_source.setdefault(row["legacy_source_id"], []).append(
                (row["canonical_mapping_plan_id"], row["source_field_path"])
            )
        self.assertEqual(len(by_source), 866)
        expected = {("LMAP-043", "/notes"), ("LMAP-046", "/source_id")}
        self.assertTrue(all(set(items) == expected for items in by_source.values()))

    def test_occurrence_keys_are_unique_and_order_is_stable(self):
        keys = [(r["canonical_mapping_plan_id"], r["legacy_source_id"], r["source_field_path"])
                for r in self.manifest["rows"]]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual([r["mapping_occurrence_ordinal"] for r in self.manifest["rows"]],
                         list(range(1732)))

    def test_committed_manifest_matches_reallocated_keys_and_metadata(self):
        committed = json.loads(ALLOCATED.read_text(encoding="utf-8"))
        self.assertEqual(committed["status"], "ALLOCATED")
        committed_keys = [(r["canonical_mapping_plan_id"], r["legacy_source_id"], r["source_field_path"]) for r in committed["rows"]]
        expected_keys = [(r["canonical_mapping_plan_id"], r["legacy_source_id"], r["source_field_path"]) for r in self.manifest["rows"]]
        self.assertEqual(committed_keys, expected_keys)
        committed_ids = [r["target_legacy_mapping_id"] for r in committed["rows"]]
        self.assertEqual(len(committed_ids), 1732)
        self.assertEqual(len(set(committed_ids)), 1732)
        self.assertTrue(all(ID_RE.fullmatch(x) for x in committed_ids))
        self.assertEqual(committed["allocation_metadata"]["authorization_ref"], AUTH_REF)
        self.assertEqual(committed["allocation_metadata"]["authorized_by"], AUTHORIZED_BY)
        self.assertEqual(committed["allocation_metadata"]["authorized_at"], AUTHORIZED_AT)

    def test_source_ids_and_incident_ids_are_linked_without_deduplication(self):
        for row in self.manifest["rows"]:
            self.assertTrue(row["target_source_id"].startswith("src_"))
            self.assertTrue(row["target_incident_entity_id"].startswith("inc_"))
        source_ids = [r["legacy_source_id"] for r in self.manifest["rows"] if r["canonical_mapping_plan_id"] == "LMAP-043"]
        self.assertEqual(len(source_ids), 866)
        self.assertEqual(len(set(source_ids)), 866)

    def test_no_mapping_records_or_production_data_are_created(self):
        metadata = self.manifest["allocation_metadata"]
        self.assertEqual(metadata["legacy_mapping_records_created"], 0)
        self.assertFalse(metadata["target_records_generated"])
        self.assertFalse(metadata["production_data_mutated"])

    def test_exact_maintainer_authorization_is_required(self):
        with self.assertRaisesRegex(ValueError, "authorization details"):
            build_manifest(self.incidents, self.plan, self.sources, authorized_by="other")

    def test_wrong_mapping_target_family_fails_closed(self):
        changed = copy.deepcopy(self.plan)
        row = next(x for x in changed["mappings"] if x["mapping_id"] == "LMAP-043")
        row["candidate_target_record_family"] = "source"
        with self.assertRaisesRegex(ValueError, "must target legacy_mapping"):
            build_manifest(self.incidents, changed, self.sources)

    def test_incomplete_source_crosswalk_fails_closed(self):
        changed = copy.deepcopy(self.sources)
        changed["rows"].pop()
        with self.assertRaisesRegex(ValueError, "all 866 allocated source IDs"):
            build_manifest(self.incidents, self.plan, changed)


if __name__ == "__main__":
    unittest.main()
