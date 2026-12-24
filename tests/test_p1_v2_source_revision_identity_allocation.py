import copy
import json
import subprocess
import unittest
from pathlib import Path

from scripts.allocate_p1_v2_source_revision_ids import (
    AUTH_REF,
    AUTHORIZED_AT,
    AUTHORIZED_BY,
    SOURCE_COMMIT,
    SOURCE_PATH,
    build_manifests,
)
from scripts.p1_v2_identity_derivation import derive_revision_annotation_id, derive_source_id

SOURCE_SKELETON = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json")
INCIDENT_MANIFEST = Path("fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")
SOURCE_ALLOCATED = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")
REVISION_ALLOCATED = Path("fatality-ledger/p1-audit/REVISION-ANNOTATION-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json")


def fixtures():
    raw = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{SOURCE_PATH}"])
    incidents = json.loads(raw.decode("utf-8"))
    skeleton = json.loads(SOURCE_SKELETON.read_text(encoding="utf-8"))
    incident_manifest = json.loads(INCIDENT_MANIFEST.read_text(encoding="utf-8"))
    return incidents, skeleton, incident_manifest


class SourceRevisionIdentityAllocationTests(unittest.TestCase):
    def setUp(self):
        self.incidents, self.skeleton, self.incident_manifest = fixtures()
        self.source, self.revisions = build_manifests(
            self.incidents, self.skeleton, self.incident_manifest,
            allocated_at="2026-12-22T12:08:00Z",
            transaction_id="alloc_00000000-0000-4000-8000-000000000001",
        )

    def test_allocates_all_866_source_and_375_revision_annotation_ids(self):
        self.assertEqual(len(self.source["rows"]), 866)
        self.assertEqual(len({r["target_source_id"] for r in self.source["rows"]}), 866)
        self.assertEqual(len(self.revisions["rows"]), 375)
        self.assertEqual(len({r["target_revision_annotation_id"] for r in self.revisions["rows"]}), 375)

    def test_committed_manifests_match_rederived_identity_rows(self):
        source = json.loads(SOURCE_ALLOCATED.read_text(encoding="utf-8"))
        revisions = json.loads(REVISION_ALLOCATED.read_text(encoding="utf-8"))
        self.assertEqual(source["status"], "ALLOCATED")
        self.assertEqual(source["execution_status"], "IDENTITY_ALLOCATED_ONLY")
        self.assertEqual(source["rows"], self.source["rows"])
        self.assertEqual(revisions["status"], "ALLOCATED")
        self.assertEqual(revisions["execution_status"], "IDENTITY_ALLOCATED_ONLY")
        self.assertEqual(revisions["rows"], self.revisions["rows"])
        for manifest in (source, revisions):
            self.assertEqual(manifest["allocation_metadata"]["authorization_ref"], AUTH_REF)
            self.assertEqual(manifest["allocation_metadata"]["authorized_by"], AUTHORIZED_BY)
            self.assertEqual(manifest["allocation_metadata"]["authorized_at"], AUTHORIZED_AT)

    def test_source_ids_follow_exact_legacy_source_id_policy(self):
        row = self.source["rows"][0]
        self.assertEqual(row["target_source_id"], derive_source_id(row["legacy_source_id"]))
        self.assertEqual(self.source["namespace"], "d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc")
        self.assertFalse(self.source["url_based_deduplication_authorized"])

    def test_revision_ids_follow_exact_ordered_identity_pair_policy(self):
        row = self.revisions["rows"][0]
        self.assertEqual(
            row["target_revision_annotation_id"],
            derive_revision_annotation_id(row["legacy_incident_id"], row["legacy_revision_id"]),
        )
        self.assertEqual(self.revisions["namespace"], "6c400ff2-2e7d-4883-ada4-d7b78e7b95bb")

    def test_all_rows_resolve_to_allocated_incident_ids(self):
        incident_ids = {
            row["legacy_incident_id"]: row["target_incident_entity_id"]
            for row in self.incident_manifest["rows"]
        }
        self.assertTrue(all(r["target_incident_entity_id"] == incident_ids[r["legacy_incident_id"]]
                            for r in self.source["rows"]))
        self.assertTrue(all(r["target_incident_entity_id"] == incident_ids[r["legacy_incident_id"]]
                            for r in self.revisions["rows"]))

    def test_no_source_versions_or_claim_source_links_are_created(self):
        for manifest in (self.source, self.revisions):
            metadata = manifest["allocation_metadata"]
            self.assertEqual(metadata["source_version_records_created"], 0)
            self.assertEqual(metadata["claim_source_links_created"], 0)
            self.assertFalse(metadata["target_records_generated"])
            self.assertFalse(metadata["production_data_mutated"])

    def test_exact_maintainer_authorization_is_required(self):
        with self.assertRaisesRegex(ValueError, "authorization details"):
            build_manifests(
                self.incidents, self.skeleton, self.incident_manifest,
                authorized_by="someone-else",
                allocated_at="2026-12-22T12:08:00Z",
                transaction_id="alloc_00000000-0000-4000-8000-000000000001",
            )

    def test_source_skeleton_drift_fails_closed(self):
        changed = copy.deepcopy(self.skeleton)
        changed["rows"][0]["legacy_source_id"] = "changed"
        with self.assertRaisesRegex(ValueError, "source skeleton does not exactly match"):
            build_manifests(
                self.incidents, changed, self.incident_manifest,
                allocated_at="2026-12-22T12:08:00Z",
                transaction_id="alloc_00000000-0000-4000-8000-000000000001",
            )

    def test_duplicate_legacy_source_id_fails_closed(self):
        changed = copy.deepcopy(self.incidents)
        changed[1]["sources"][0]["source_id"] = changed[0]["sources"][0]["source_id"]
        with self.assertRaisesRegex(ValueError, "legacy source IDs must be unique"):
            build_manifests(
                changed, self.skeleton, self.incident_manifest,
                allocated_at="2026-12-22T12:08:00Z",
                transaction_id="alloc_00000000-0000-4000-8000-000000000001",
            )

    def test_duplicate_revision_identity_pair_fails_closed(self):
        changed = copy.deepcopy(self.incidents)
        index = next(i for i, item in enumerate(changed) if len(item.get("revision_history", [])) >= 2)
        changed[index]["revision_history"][1]["revision_id"] = changed[index]["revision_history"][0]["revision_id"]
        with self.assertRaisesRegex(ValueError, "legacy incident/revision identity pairs must be unique"):
            build_manifests(
                changed, self.skeleton, self.incident_manifest,
                allocated_at="2026-12-22T12:08:00Z",
                transaction_id="alloc_00000000-0000-4000-8000-000000000001",
            )


if __name__ == "__main__":
    unittest.main()
