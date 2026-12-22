import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts.p1_v2_publication_transaction_prototype import (
    PublicationProtocolError,
    PublicationTransactionPrototype,
    REQUIRED_GATES,
)


def all_gates(**overrides):
    result = {key: True for key in REQUIRED_GATES}
    result.update(overrides)
    return result


def binding(store, artifact, previous=None, checkpoint="checkpoint-1",
            authorization="authorization-1", correction_of=None):
    value = {
        "series_id": "kyiv-public-series",
        "checkpoint_id": checkpoint,
        "authorization_id": authorization,
        "artifact_sha256": store.artifact_digest(artifact),
        "expected_previous_release_id": previous,
    }
    if correction_of is not None:
        value["correction_of_release_id"] = correction_of
    return value


class PublicationTransactionPrototypeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "synthetic-publication.sqlite"

    def tearDown(self):
        self.temp.cleanup()

    def seed_release(self, store, attempt_id="attempt-prior", artifact=b"prior-artifact"):
        prepared = store.prepare(attempt_id, binding(store, artifact), artifact)
        self.assertEqual(prepared["status"], "PREPARED")
        return store.commit(attempt_id, all_gates())

    def test_patr_001_preparation_does_not_expose_candidate(self):
        with PublicationTransactionPrototype(self.path) as store:
            staged = b"candidate-artifact"
            store.prepare("attempt-001", binding(store, staged), staged)
            self.assertIsNone(store.read_current_release())
            self.assertEqual(store.recover("attempt-001")["status"], "PREPARED_NOT_COMMITTED")
            self.assertEqual(store.event_count(), 1)

    def test_patr_002_every_required_gate_must_pass_before_commit(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"candidate"
            store.prepare("attempt-002", binding(store, artifact), artifact)
            with self.assertRaises(PublicationProtocolError):
                store.commit("attempt-002", all_gates(authorization_valid=False))
            self.assertIsNone(store.read_current_release())
            committed = store.commit("attempt-002", all_gates())
            self.assertEqual(store.read_current_release()["release_id"], committed["release_id"])

    def test_patr_003_artifact_and_release_are_durable_before_public_switch(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"durable-artifact-content"
            digest = store.artifact_digest(artifact)
            store.prepare("attempt-003", binding(store, artifact), artifact)
            self.assertIsNone(store.read_current_release())
            committed = store.commit("attempt-003", all_gates())
            self.assertEqual(committed["artifact_bytes"], artifact)
            self.assertEqual(committed["artifact_sha256"], digest)
            self.assertEqual(store.read_current_release()["release_id"], committed["release_id"])
            self.assertTrue(store.verify_chain()["valid"])
        with PublicationTransactionPrototype(self.path) as reopened:
            self.assertEqual(reopened.read_current_release()["artifact_bytes"], artifact)

    def test_patr_004_precommit_failure_preserves_prior_release(self):
        with PublicationTransactionPrototype(self.path) as store:
            prior = self.seed_release(store)
            candidate = b"candidate-after-prior"
            store.prepare(
                "attempt-004",
                binding(store, candidate, previous=prior["release_id"]),
                candidate,
            )
            with self.assertRaises(PublicationProtocolError):
                store.commit("attempt-004", all_gates(ledger_integrity_valid=False))
            self.assertEqual(store.read_current_release()["release_id"], prior["release_id"])
            self.assertEqual(store.recover("attempt-004")["status"], "PREPARED_NOT_COMMITTED")

    def test_patr_005_timeout_after_commit_recovers_durable_success(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"committed-before-timeout"
            store.prepare("attempt-005", binding(store, artifact), artifact)
            with self.assertRaises(TimeoutError):
                store.commit("attempt-005", all_gates(), failpoint="after_commit")
            recovered = store.recover("attempt-005")
            self.assertEqual(recovered["status"], "COMMITTED")
            self.assertEqual(store.read_current_release()["release_id"], recovered["release_id"])
            self.assertEqual(store.event_count(), 2)

    def test_patr_006_timeout_before_commit_preserves_prior_release(self):
        with PublicationTransactionPrototype(self.path) as store:
            prior = self.seed_release(store)
            artifact = b"not-committed"
            store.prepare(
                "attempt-006",
                binding(store, artifact, previous=prior["release_id"]),
                artifact,
            )
            with self.assertRaises(TimeoutError):
                store.commit("attempt-006", all_gates(), failpoint="before_commit")
            self.assertEqual(store.read_current_release()["release_id"], prior["release_id"])
            self.assertEqual(store.recover("attempt-006")["status"], "PREPARED_NOT_COMMITTED")
            self.assertEqual(store.event_count(), 3)

    def test_patr_007_identical_attempt_retry_returns_original_outcome(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"idempotent-artifact"
            exact_binding = binding(store, artifact)
            first = store.prepare("attempt-007", exact_binding, artifact)
            retry = store.prepare("attempt-007", exact_binding, artifact)
            self.assertEqual(first["status"], "PREPARED")
            self.assertTrue(retry["idempotent_retry"])
            committed = store.commit("attempt-007", all_gates())
            before = store.event_count()
            repeated = store.commit("attempt-007", all_gates())
            self.assertEqual(repeated["release_id"], committed["release_id"])
            self.assertTrue(repeated["idempotent_retry"])
            self.assertEqual(store.event_count(), before)

    def test_patr_008_changed_binding_for_same_attempt_is_rejected(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"original-artifact"
            store.prepare("attempt-008", binding(store, artifact), artifact)
            changed_artifact = b"changed-artifact"
            changed = binding(store, changed_artifact, checkpoint="different-checkpoint")
            with self.assertRaises(PublicationProtocolError):
                store.prepare("attempt-008", changed, changed_artifact)
            self.assertEqual(store.recover("attempt-008")["status"], "PREPARED_NOT_COMMITTED")
            self.assertEqual(store.event_count(), 1)

    def test_patr_009_ambiguous_pointer_state_is_quarantined_without_guessing(self):
        with PublicationTransactionPrototype(self.path) as store:
            artifact = b"staged"
            store.prepare("attempt-009", binding(store, artifact), artifact)
            store.connection.execute("DROP TRIGGER current_release_requires_durable_release")
            store.connection.execute(
                "UPDATE current_release SET release_id=?, event_id=? WHERE singleton=1",
                ("missing-release", "missing-event"),
            )
            before = store.connection.execute(
                "SELECT release_id, event_id FROM current_release WHERE singleton=1"
            ).fetchone()
            recovered = store.recover("attempt-009")
            after = store.connection.execute(
                "SELECT release_id, event_id FROM current_release WHERE singleton=1"
            ).fetchone()
            self.assertEqual(recovered["status"], "QUARANTINED")
            self.assertEqual(before, after)
            self.assertEqual(store.event_count(), 1)

    def test_patr_011_full_wal_sync_integrity_and_reopen_recovery(self):
        artifact = b"durable-artifact"
        with PublicationTransactionPrototype(self.path) as store:
            prepared = store.prepare("attempt-durable", binding(store, artifact), artifact)
            committed = store.commit("attempt-durable", all_gates())
            self.assertEqual(prepared["status"], "PREPARED")
            self.assertEqual(store.connection.execute("PRAGMA synchronous").fetchone()[0], 2)
            self.assertEqual(store.integrity_check(), "ok")
            self.assertEqual(store.checkpoint()["busy"], 0)
            self.assertEqual(store.read_current_release()["release_id"], committed["release_id"])
        with PublicationTransactionPrototype(self.path) as reopened:
            self.assertEqual(reopened.connection.execute("PRAGMA synchronous").fetchone()[0], 2)
            self.assertEqual(reopened.integrity_check(), "ok")
            self.assertEqual(reopened.read_current_release()["release_id"], committed["release_id"])
            self.assertEqual(reopened.recover("attempt-durable")["status"], "COMMITTED")

    def test_patr_010_postcommit_correction_is_new_event_and_preserves_original(self):
        with PublicationTransactionPrototype(self.path) as store:
            original_artifact = b"original-release"
            original = self.seed_release(store, "attempt-010-original", original_artifact)
            correction_artifact = b"corrected-release"
            correction_binding = binding(
                store,
                correction_artifact,
                previous=original["release_id"],
                checkpoint="checkpoint-correction",
                authorization="authorization-correction",
                correction_of=original["release_id"],
            )
            store.prepare("attempt-010-correction", correction_binding, correction_artifact)
            corrected = store.commit("attempt-010-correction", all_gates())
            preserved = store.get_release(original["release_id"])
            self.assertEqual(preserved["artifact_bytes"], original_artifact)
            self.assertEqual(corrected["artifact_bytes"], correction_artifact)
            self.assertEqual(corrected["previous_release_id"], original["release_id"])
            self.assertEqual(corrected["correction_of_release_id"], original["release_id"])
            self.assertEqual(store.read_current_release()["release_id"], corrected["release_id"])
            self.assertEqual(store.event_count(), 4)
            self.assertTrue(store.verify_chain()["valid"])


if __name__ == "__main__":
    unittest.main()
