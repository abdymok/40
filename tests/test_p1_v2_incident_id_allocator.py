import copy
import unittest
import uuid

from scripts.allocate_p1_v2_incident_ids import (
    AllocationError,
    EXPECTED_COUNT,
    allocate_manifest,
    validate_skeleton,
)


def skeleton(count=EXPECTED_COUNT):
    rows = [{
        "source_record_ordinal": i,
        "source_record_id": f"LEGACY-{i:03d}",
        "legacy_incident_id": f"LEGACY-{i:03d}",
        "legacy_field_path": "/incident_id",
        "target_incident_entity_id": None,
        "allocation_status": "PENDING_SEPARATE_AUTHORIZATION",
    } for i in range(count)]
    return {
        "manifest_id": "P1-V2-INCIDENT-IDENTITY-CROSSWALK",
        "manifest_version": "0.1.0-proposed",
        "status": "PROPOSED_NOT_ALLOCATED",
        "execution_status": "NOT_RUN",
        "architecture": "self_contained_incident_entity",
        "approval_scope": "proposal_schema_registry_resolver_and_crosswalk_skeleton_only",
        "target_id_allocation_authorized": False,
        "source_pin": {
            "repository": "abdymok/40",
            "commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            "path": "fatality-ledger/incidents.json",
            "blob_sha": "d3d14459599ef778f5c869629a47695444918567",
            "identity_field_path": "/incident_id",
        },
        "source_record_count": EXPECTED_COUNT,
        "unique_legacy_identity_count": EXPECTED_COUNT,
        "target_incident_ids_allocated": 0,
        "rows": rows,
    }


class IncidentIdAllocatorTests(unittest.TestCase):
    def test_dry_run_validates_skeleton_without_generating_ids(self):
        result = validate_skeleton(skeleton())
        self.assertEqual(result["row_count"], EXPECTED_COUNT)
        self.assertEqual(result["target_incident_ids_allocated"], 0)
        self.assertFalse(result["already_allocated"])

    def test_allocation_requires_separate_explicit_authorization(self):
        with self.assertRaisesRegex(AllocationError, "not separately authorized"):
            allocate_manifest(skeleton())

    def test_authorized_allocation_is_complete_unique_uuid4_and_replayable(self):
        counter = iter(range(1, EXPECTED_COUNT + 1))
        result = allocate_manifest(
            skeleton(), authorized=True, authorization_ref="approval-record-test",
            authorized_by="maintainer-test", authorized_at="2026-12-22T10:00:00Z",
            uuid_factory=lambda: uuid.UUID(int=next(counter), version=4),
        )
        state = validate_skeleton(result)
        self.assertEqual(state["target_incident_ids_allocated"], EXPECTED_COUNT)
        self.assertTrue(state["already_allocated"])
        self.assertEqual(result["allocation_metadata"]["allocation_count"], EXPECTED_COUNT)
        self.assertRegex(result["allocation_metadata"]["allocation_transaction_id"], r"^alloc_[0-9a-f-]{36}$")
        self.assertTrue(result["allocation_metadata"]["allocated_at"])
        self.assertEqual(result["rows"][0]["allocation_status"], "ALLOCATED")
        self.assertEqual(result["rows"][-1]["allocation_status"], "ALLOCATED")
        calls = []
        replay = allocate_manifest(
            result, authorized=True, authorization_ref="ignored",
            authorized_by="ignored", authorized_at="2026-12-22T11:00:00Z",
            uuid_factory=lambda: calls.append(True),
        )
        self.assertEqual(replay, result)
        self.assertEqual(calls, [])

    def test_duplicate_uuid_aborts_without_mutating_input(self):
        original = skeleton()
        before = copy.deepcopy(original)
        repeated = uuid.UUID(int=1, version=4)
        with self.assertRaisesRegex(AllocationError, "collision"):
            allocate_manifest(
                original, authorized=True, authorization_ref="approval",
                authorized_by="maintainer", authorized_at="2026-12-22T10:00:00Z",
                uuid_factory=lambda: repeated,
            )
        self.assertEqual(original, before)

    def test_generator_failure_aborts_without_mutating_input(self):
        original = skeleton()
        before = copy.deepcopy(original)
        calls = 0
        def failing_factory():
            nonlocal calls
            calls += 1
            if calls == 4:
                raise RuntimeError("synthetic generator failure")
            return uuid.UUID(int=calls, version=4)
        with self.assertRaises(RuntimeError):
            allocate_manifest(
                original, authorized=True, authorization_ref="approval",
                authorized_by="maintainer", authorized_at="2026-12-22T10:00:00Z",
                uuid_factory=failing_factory,
            )
        self.assertEqual(original, before)

    def test_partial_allocation_is_rejected(self):
        manifest = skeleton()
        manifest["rows"][0]["target_incident_entity_id"] = "inc_00000000-0000-4000-8000-000000000001"
        manifest["target_incident_ids_allocated"] = 1
        with self.assertRaisesRegex(AllocationError, "partial allocation"):
            validate_skeleton(manifest)


    def test_row_ordinals_and_source_identity_are_exact(self):
        bad_ordinal = skeleton()
        bad_ordinal["rows"][7]["source_record_ordinal"] = 8
        with self.assertRaisesRegex(AllocationError, "source_record_ordinal"):
            validate_skeleton(bad_ordinal)
        bad_identity = skeleton()
        bad_identity["rows"][7]["source_record_id"] = "DIFFERENT"
        with self.assertRaisesRegex(AllocationError, "source_record_id"):
            validate_skeleton(bad_identity)

    def test_allocated_manifest_requires_transaction_id_and_utc_time(self):
        counter = iter(range(1, EXPECTED_COUNT + 1))
        result = allocate_manifest(
            skeleton(), authorized=True, authorization_ref="approval",
            authorized_by="maintainer", authorized_at="2026-12-22T10:00:00Z",
            uuid_factory=lambda: uuid.UUID(int=next(counter), version=4),
        )
        result["allocation_metadata"]["allocation_transaction_id"] = "bad"
        with self.assertRaisesRegex(AllocationError, "allocation_transaction_id"):
            validate_skeleton(result)

    def test_missing_authorization_metadata_is_rejected(self):
        with self.assertRaisesRegex(AllocationError, "durable authorization reference"):
            allocate_manifest(
                skeleton(), authorized=True, authorized_by="maintainer",
                authorized_at="2026-12-22T10:00:00Z",
            )


if __name__ == "__main__":
    unittest.main()
