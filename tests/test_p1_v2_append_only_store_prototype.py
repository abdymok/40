import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.p1_v2_append_only_store_prototype import (
    AppendOnlySQLiteStore,
    AppendOnlyStoreError,
    RECORD_ID_FIELDS,
)


def claim(suffix, proposition):
    return {
        "record_type": "claim",
        "claim_id": f"clm_00000000-0000-4000-8000-{suffix:012x}",
        "proposition": proposition,
    }


def assessment(suffix, claim_id, status):
    return {
        "record_type": "claim_assessment",
        "claim_assessment_id": f"cas_00000000-0000-4000-8000-{suffix:012x}",
        "claim_id": claim_id,
        "status": status,
    }


class AppendOnlySQLitePrototypeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "synthetic-v2.sqlite"

    def tearDown(self):
        self.temp.cleanup()

    def test_write_authorization_is_scoped_revocable_and_audited_atomically(self):
        from scripts.p1_v2_authorized_store_prototype import (
            AuthorizedAppendOnlySQLiteStore, AuthorizationError,
        )
        with AuthorizedAppendOnlySQLiteStore(self.path) as store:
            record = claim(101, "Authorized candidate write")
            with self.assertRaises(AuthorizationError):
                store.append_batch([record], authorization_id="missing", scope="candidate", now="2026-12-22T12:00:00Z")
            store.grant("grant-1", "candidate", "2026-12-22T11:00:00Z", "2026-12-22T13:00:00Z")
            with self.assertRaises(AuthorizationError):
                store.append_batch([record], authorization_id="grant-1", scope="production", now="2026-12-22T12:00:00Z")
            appended = store.append_batch([record], authorization_id="grant-1", scope="candidate", now="2026-12-22T12:00:00Z")
            self.assertEqual(len(appended), 1)
            self.assertEqual(store.store.event_count(), 1)
            self.assertTrue(store.store.verify_chain()["valid"])
            self.assertTrue(store.verify_authorization_chain()["valid"])
            store.revoke("grant-1", "2026-12-22T12:30:00Z", "Maintainer revoked staging grant")
            self.assertTrue(store.is_revoked("grant-1", "2026-12-22T12:31:00Z"))
            with self.assertRaises(AuthorizationError):
                store.append_batch([claim(102, "Must not append after revocation")],
                                   authorization_id="grant-1", scope="candidate",
                                   now="2026-12-22T12:31:00Z")
            self.assertEqual(store.store.event_count(), 1)
            event_types = [r[0] for r in store.connection.execute(
                "SELECT event_type FROM authorization_events ORDER BY sequence"
            ).fetchall()]
            self.assertEqual(event_types, ["granted", "batch_appended", "revoked"])
            self.assertTrue(store.verify_authorization_chain()["valid"])

    def test_authorized_batch_failure_rolls_back_records_and_write_audit(self):
        from scripts.p1_v2_authorized_store_prototype import (
            AuthorizedAppendOnlySQLiteStore, AuthorizationError,
        )
        with AuthorizedAppendOnlySQLiteStore(self.path) as store:
            store.grant("grant-2", "candidate", "2026-12-22T11:00:00Z", "2026-12-22T13:00:00Z")
            invalid = {"record_type": "unsupported_family", "unsupported_family_id": "x"}
            with self.assertRaises(AppendOnlyStoreError):
                store.append_batch([claim(103, "Valid prefix"), invalid],
                                   authorization_id="grant-2", scope="candidate",
                                   now="2026-12-22T12:00:00Z")
            self.assertEqual(store.store.event_count(), 0)
            event_types = [r[0] for r in store.connection.execute(
                "SELECT event_type FROM authorization_events ORDER BY sequence"
            ).fetchall()]
            self.assertEqual(event_types, ["granted"])
            self.assertTrue(store.verify_authorization_chain()["valid"])

    def test_expired_authorization_and_immutable_authorization_audit_are_rejected(self):
        import sqlite3
        from scripts.p1_v2_authorized_store_prototype import (
            AuthorizedAppendOnlySQLiteStore, AuthorizationError,
        )
        with AuthorizedAppendOnlySQLiteStore(self.path) as store:
            store.grant("grant-3", "candidate", "2026-12-22T10:00:00Z", "2026-12-22T11:00:00Z")
            with self.assertRaises(AuthorizationError):
                store.append_batch([claim(104, "Expired")], authorization_id="grant-3",
                                   scope="candidate", now="2026-12-22T11:00:00Z")
            with self.assertRaises(sqlite3.IntegrityError):
                store.connection.execute(
                    "UPDATE write_authorizations SET scope='production' WHERE authorization_id='grant-3'"
                )
            with self.assertRaises(sqlite3.IntegrityError):
                store.connection.execute(
                    "DELETE FROM authorization_events WHERE authorization_id='grant-3'"
                )

    def test_authorized_store_backup_restore_preserves_both_hash_chains_and_revocation(self):
        import shutil
        from scripts.p1_v2_authorized_store_prototype import AuthorizedAppendOnlySQLiteStore
        backup = self.path.with_name("authorized-backup.sqlite")
        restored = self.path.with_name("authorized-restored.sqlite")
        with AuthorizedAppendOnlySQLiteStore(self.path) as store:
            store.grant("grant-4", "candidate", "2026-12-22T11:00:00Z", "2026-12-22T13:00:00Z")
            store.append_batch([claim(105, "Persist through backup")],
                               authorization_id="grant-4", scope="candidate",
                               now="2026-12-22T12:00:00Z")
            store.revoke("grant-4", "2026-12-22T12:30:00Z", "Recovery fixture revocation")
            backup_result = store.backup_to(backup)
            self.assertEqual(backup_result["integrity"], "ok")
            restore_result = store.restore_backup(backup, restored)
            self.assertEqual(restore_result["integrity"], "ok")
            original_snapshot = store.store.replay()["snapshot_sha256"]
        with AuthorizedAppendOnlySQLiteStore(restored) as recovered:
            self.assertEqual(recovered.store.event_count(), 1)
            self.assertEqual(recovered.store.replay()["snapshot_sha256"], original_snapshot)
            self.assertTrue(recovered.store.verify_chain()["valid"])
            self.assertTrue(recovered.verify_authorization_chain()["valid"])
            self.assertTrue(recovered.is_revoked("grant-4", "2026-12-22T12:31:00Z"))
            with self.assertRaises(Exception):
                recovered.append_batch([claim(106, "Revocation survives restore")],
                                       authorization_id="grant-4", scope="candidate",
                                       now="2026-12-22T12:31:00Z")

    def test_append_and_successor_preserve_predecessor_and_replay(self):
        first = claim(1, "Original proposition")
        second = claim(2, "Corrected proposition")
        second["supersedes_claim_id"] = first["claim_id"]
        with AppendOnlySQLiteStore(self.path) as store:
            first_event = store.append(first)
            second_event = store.append(second)
            self.assertEqual(first_event["sequence"], 1)
            self.assertEqual(second_event["sequence"], 2)
            self.assertEqual(second_event["previous_event_hash"], first_event["event_hash"])
            self.assertTrue(store.verify_chain()["valid"])
            self.assertEqual(store.connection.execute("PRAGMA synchronous").fetchone()[0], 2)
            self.assertEqual(store.integrity_check(), "ok")
            self.assertEqual(store.checkpoint()["busy"], 0)
            replay = store.replay()
            self.assertEqual(replay["record_count"], 2)
            records = {row["record_id"]: row["payload"] for row in replay["records"]}
            self.assertEqual(records[first["claim_id"]], first)
            self.assertEqual(records[second["claim_id"]], second)
        with AppendOnlySQLiteStore(self.path) as reopened:
            self.assertEqual(reopened.connection.execute("PRAGMA synchronous").fetchone()[0], 2)
            self.assertEqual(reopened.integrity_check(), "ok")
            self.assertTrue(reopened.verify_chain()["valid"])
            self.assertEqual(reopened.replay()["snapshot_sha256"], replay["snapshot_sha256"])

    def test_committed_full_wal_event_survives_abrupt_process_exit_and_reopen(self):
        script = """
import os, sys
from scripts.p1_v2_append_only_store_prototype import AppendOnlySQLiteStore
store = AppendOnlySQLiteStore(sys.argv[1])
store.append({
    "record_type": "claim",
    "claim_id": "clm_00000000-0000-4000-8000-000000000101",
    "proposition": "Committed before abrupt process exit",
})
os._exit(0)
"""
        subprocess.run([sys.executable, "-c", script, str(self.path)], check=True)
        with AppendOnlySQLiteStore(self.path) as reopened:
            self.assertEqual(reopened.connection.execute("PRAGMA synchronous").fetchone()[0], 2)
            self.assertEqual(reopened.integrity_check(), "ok")
            self.assertTrue(reopened.verify_chain()["valid"])
            replay = reopened.replay()
            self.assertEqual(replay["record_count"], 1)
            self.assertEqual(
                replay["records"][0]["payload"]["proposition"],
                "Committed before abrupt process exit",
            )

    def test_uncommitted_wal_transaction_is_rolled_back_after_abrupt_process_exit(self):
        script = """
import os, sys
from scripts.p1_v2_append_only_store_prototype import AppendOnlySQLiteStore, ZERO_HASH
store = AppendOnlySQLiteStore(sys.argv[1])
store.connection.execute("BEGIN IMMEDIATE")
store.connection.execute(
    '''INSERT INTO event_log
       (sequence, event_id, record_type, record_id, payload_json,
        previous_event_hash, event_hash)
       VALUES (1, ?, 'claim', ?, '{}', ?, ?)''',
    (
        "uncommitted-event",
        "clm_00000000-0000-4000-8000-000000000102",
        ZERO_HASH,
        "f" * 64,
    ),
)
os._exit(0)
"""
        subprocess.run([sys.executable, "-c", script, str(self.path)], check=True)
        with AppendOnlySQLiteStore(self.path) as reopened:
            self.assertEqual(reopened.integrity_check(), "ok")
            self.assertTrue(reopened.verify_chain()["valid"])
            self.assertEqual(reopened.event_count(), 0)
            self.assertEqual(reopened.replay()["record_count"], 0)

    def test_sql_update_and_delete_are_rejected_by_database_triggers(self):
        with AppendOnlySQLiteStore(self.path) as store:
            event = store.append(claim(1, "Immutable"))
            with self.assertRaises(sqlite3.IntegrityError):
                store.connection.execute(
                    "UPDATE event_log SET payload_json='{}' WHERE event_id=?",
                    (event["event_id"],),
                )
            with self.assertRaises(sqlite3.IntegrityError):
                store.connection.execute(
                    "DELETE FROM event_log WHERE event_id=?", (event["event_id"],)
                )
            self.assertEqual(store.event_count(), 1)
            self.assertTrue(store.verify_chain()["valid"])

    def test_duplicate_record_in_batch_rolls_back_entire_batch(self):
        first = claim(1, "First")
        duplicate = claim(1, "Duplicate identity")
        with AppendOnlySQLiteStore(self.path) as store:
            with self.assertRaises(AppendOnlyStoreError):
                store.append_batch([claim(2, "Would be first"), first, duplicate])
            self.assertEqual(store.event_count(), 0)
            self.assertTrue(store.verify_chain()["valid"])

    def test_identical_retry_is_idempotent_and_creates_no_second_event(self):
        record = claim(1, "Stable proposition")
        with AppendOnlySQLiteStore(self.path) as store:
            first = store.append(record)
            retry = store.append(record)
            self.assertEqual(retry["event_id"], first["event_id"])
            self.assertEqual(retry["sequence"], first["sequence"])
            self.assertTrue(retry["idempotent_replay"])
            self.assertEqual(store.event_count(), 1)
            self.assertTrue(store.verify_chain()["valid"])

    def test_changed_content_for_existing_record_id_is_rejected(self):
        first = claim(1, "Original proposition")
        changed = claim(1, "Changed proposition")
        with AppendOnlySQLiteStore(self.path) as store:
            store.append(first)
            with self.assertRaises(AppendOnlyStoreError):
                store.append(changed)
            self.assertEqual(store.event_count(), 1)
            self.assertTrue(store.verify_chain()["valid"])

    def test_idempotency_conflict_rolls_back_new_records_in_same_batch(self):
        existing = claim(1, "Original")
        changed = claim(1, "Changed")
        new = claim(2, "Would otherwise append")
        with AppendOnlySQLiteStore(self.path) as store:
            store.append(existing)
            with self.assertRaises(AppendOnlyStoreError):
                store.append_batch([new, changed])
            self.assertEqual(store.event_count(), 1)
            replay = store.replay()
            self.assertEqual(replay["record_count"], 1)
            self.assertTrue(store.verify_chain()["valid"])

    def test_mixed_idempotent_retry_and_new_record_batch_is_atomic(self):
        existing = claim(1, "Existing")
        new = claim(2, "New")
        with AppendOnlySQLiteStore(self.path) as store:
            original = store.append(existing)
            results = store.append_batch([existing, new])
            self.assertEqual(results[0]["event_id"], original["event_id"])
            self.assertTrue(results[0]["idempotent_replay"])
            self.assertFalse(results[1]["idempotent_replay"])
            self.assertEqual(results[1]["sequence"], 2)
            self.assertEqual(store.event_count(), 2)
            self.assertTrue(store.verify_chain()["valid"])

    def test_invalid_record_after_valid_record_rolls_back_transaction(self):
        first = claim(1, "Valid")
        invalid = {"record_type": "unknown_family", "unknown_family_id": "x"}
        with AppendOnlySQLiteStore(self.path) as store:
            with self.assertRaises(AppendOnlyStoreError):
                store.append_batch([first, invalid])
            self.assertEqual(store.event_count(), 0)

    def test_record_identity_must_match_supported_primary_id_field(self):
        invalid = {
            "record_type": "claim",
            "not_claim_id": "clm_00000000-0000-4000-8000-000000000001",
        }
        with AppendOnlySQLiteStore(self.path) as store:
            with self.assertRaises(AppendOnlyStoreError):
                store.append(invalid)
            self.assertEqual(store.event_count(), 0)

    def test_hash_chain_detects_direct_tampering_after_trigger_bypass(self):
        with AppendOnlySQLiteStore(self.path) as store:
            event = store.append(claim(1, "Original"))
            store.connection.execute("DROP TRIGGER event_log_no_update")
            store.connection.execute(
                "UPDATE event_log SET payload_json='{}' WHERE event_id=?",
                (event["event_id"],),
            )
            verification = store.verify_chain()
            self.assertFalse(verification["valid"])
            self.assertTrue(any("hash mismatch" in item for item in verification["errors"]))
            with self.assertRaises(AppendOnlyStoreError):
                store.replay()

    def test_record_id_field_registry_matches_proposed_schema_registry(self):
        registry = json.loads(Path(
            "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json"
        ).read_text(encoding="utf-8"))
        declared = {
            item["name"]: item["primary_id_field"]
            for item in (
                registry["ledger_record_families"]
                + registry["shared_infrastructure_record_families"]
            )
        }
        self.assertEqual(RECORD_ID_FIELDS, declared)

    def test_incident_records_cannot_set_protected_dap_fields(self):
        bad_records = [
            {
                "record_type": "incident",
                "incident_entity_id": "inc_bad_direct",
                "D": 667,
            },
            {
                "record_type": "incident",
                "incident_entity_id": "inc_bad_nested",
                "legacy_field_captures": [{"capture": {"parsed_value": {"documented_deaths": 2}}}],
            },
        ]
        with AppendOnlySQLiteStore(self.path) as store:
            for bad in bad_records:
                with self.assertRaises(AppendOnlyStoreError):
                    store.append(bad)
            self.assertEqual(store.event_count(), 0)
            self.assertTrue(store.verify_chain()["valid"])

    def test_identity_claim_source_operations_cannot_mutate_protected_dap_snapshot(self):
        baseline = [
            {"record_type": "fatality_unit", "fatality_unit_id": "fu_1", "status": "documented"},
            {"record_type": "count_cohort", "cohort_id": "cohort_A", "measure": "A", "status": "NOT_COMPUTED"},
            {"record_type": "p_checkpoint", "checkpoint_id": "P616", "published_total": 616},
        ]
        identity = {
            "record_type": "incident_identity_decision",
            "incident_identity_decision_id": "iid_1",
            "decision": "same_identity",
            "predecessor_refs": ["incident:legacy-1"],
        }
        claim_record = claim(1, "Identity evidence supports same incident")
        with AppendOnlySQLiteStore(self.path) as store:
            store.append_batch(baseline)
            before = store.replay()
            store.append_batch([identity, claim_record])
            after = store.replay()
            before_records = {row["record_id"]: row["payload"] for row in before["records"]}
            after_records = {row["record_id"]: row["payload"] for row in after["records"]}
            for protected in baseline:
                key = protected[RECORD_ID_FIELDS[protected["record_type"]]]
                self.assertEqual(after_records[key], before_records[key])
            self.assertEqual(store.event_count(), 5)
            self.assertTrue(store.verify_chain()["valid"])

    def test_identity_claim_source_operation_rejects_direct_or_nested_dap_fields(self):
        safe_baseline = {"record_type": "p_checkpoint", "checkpoint_id": "P616", "published_total": 616}
        bad_records = [
            {
                "record_type": "incident_identity_decision",
                "incident_identity_decision_id": "iid_bad_1",
                "decision": "merge",
                "D": 667,
            },
            {
                "record_type": "claim_assessment",
                "claim_assessment_id": "cas_bad_1",
                "claim_id": "clm_1",
                "assessment": {"p_delta": 1},
            },
        ]
        with AppendOnlySQLiteStore(self.path) as store:
            store.append(safe_baseline)
            for bad in bad_records:
                with self.assertRaises(AppendOnlyStoreError):
                    store.append(bad)
            self.assertEqual(store.event_count(), 1)
            replay = store.replay()
            self.assertEqual(replay["records"][0]["payload"], safe_baseline)
            self.assertTrue(store.verify_chain()["valid"])

    def test_vocabulary_entry_uses_registry_primary_id_alias(self):
        record = {
            "record_type": "vocabulary_entry",
            "vocab_entry_id": "vocab-001",
            "term": "synthetic",
        }
        with AppendOnlySQLiteStore(self.path) as store:
            store.append(record)
            self.assertEqual(store.event_count(), 1)
            self.assertTrue(store.verify_chain()["valid"])

    def test_record_ids_are_globally_unique_across_families(self):
        shared = "same-id"
        first = {"record_type": "claim", "claim_id": shared, "proposition": "A"}
        second = {
            "record_type": "claim_assessment",
            "claim_assessment_id": shared,
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
            "status": "supported",
        }
        with AppendOnlySQLiteStore(self.path) as store:
            store.append(first)
            with self.assertRaises(AppendOnlyStoreError):
                store.append(second)
            self.assertEqual(store.event_count(), 1)
            self.assertTrue(store.verify_chain()["valid"])


if __name__ == "__main__":
    unittest.main()
