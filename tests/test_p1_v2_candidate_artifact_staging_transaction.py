import hashlib
import os
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.p1_v2_publication_transaction_prototype import (
    PublicationTransactionPrototype,
    REQUIRED_GATES,
)


BUNDLE = Path(os.environ.get("P1_V2_CANDIDATE_BUNDLE_DIR", "build/p1-v2-candidate-bundle"))


def deterministic_bundle_bytes(root: Path) -> bytes:
    files = sorted(p for p in root.rglob("*") if p.is_file())
    if not files:
        raise AssertionError("candidate bundle is empty")
    import io
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            info = zipfile.ZipInfo(path.relative_to(root).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o600 << 16
            archive.writestr(info, path.read_bytes())
    return buffer.getvalue()


class CandidateArtifactStagingTransactionTests(unittest.TestCase):
    def test_candidate_bundle_survives_append_only_staging_transaction_and_reopen(self):
        artifact = deterministic_bundle_bytes(BUNDLE)
        digest = hashlib.sha256(artifact).hexdigest()
        with tempfile.TemporaryDirectory() as temp:
            database = Path(temp) / "candidate-staging-only.sqlite"
            binding = {
                "series_id": "p1-v2-candidate-staging-only",
                "checkpoint_id": "candidate-artifact-checkpoint-31b082",
                "authorization_id": "synthetic-staging-only-not-production",
                "artifact_sha256": digest,
                "expected_previous_release_id": None,
            }
            gates = {key: True for key in REQUIRED_GATES}
            with PublicationTransactionPrototype(database) as store:
                prepared = store.prepare("candidate-staging-only-2026-12-22", binding, artifact)
                self.assertEqual(prepared["status"], "PREPARED")
                self.assertIsNone(store.read_current_release())
                self.assertEqual(store.recover("candidate-staging-only-2026-12-22")["status"], "PREPARED_NOT_COMMITTED")
                committed = store.commit("candidate-staging-only-2026-12-22", gates)
                self.assertEqual(committed["status"], "COMMITTED")
                self.assertEqual(committed["artifact_sha256"], digest)
                self.assertEqual(committed["artifact_bytes"], artifact)
                self.assertEqual(store.read_current_release()["release_id"], committed["release_id"])
                self.assertEqual(store.recover("candidate-staging-only-2026-12-22")["status"], "COMMITTED")
                self.assertTrue(store.verify_chain()["valid"])
                self.assertEqual(store.integrity_check(), "ok")
                self.assertEqual(store.checkpoint()["busy"], 0)
                with self.assertRaises(sqlite3.IntegrityError):
                    store.connection.execute(
                        "UPDATE artifact_blobs SET payload=? WHERE artifact_sha256=?",
                        (sqlite3.Binary(b"tampered"), digest),
                    )
                with self.assertRaises(sqlite3.IntegrityError):
                    store.connection.execute(
                        "DELETE FROM publication_events WHERE event_type='COMMITTED'"
                    )
            with PublicationTransactionPrototype(database) as reopened:
                current = reopened.read_current_release()
                self.assertIsNotNone(current)
                self.assertEqual(current["artifact_sha256"], digest)
                self.assertEqual(current["artifact_bytes"], artifact)
                self.assertEqual(reopened.recover("candidate-staging-only-2026-12-22")["status"], "COMMITTED")
                self.assertTrue(reopened.verify_chain()["valid"])
                self.assertEqual(reopened.integrity_check(), "ok")


if __name__ == "__main__":
    unittest.main()
