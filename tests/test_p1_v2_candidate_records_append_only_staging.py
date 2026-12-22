import json
import os
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts.p1_v2_append_only_store_prototype import AppendOnlySQLiteStore

BUNDLE = Path(os.environ.get("P1_V2_CANDIDATE_BUNDLE_DIR", "build/p1-v2-candidate-bundle"))
EXPECTED = {"incidents": 291, "sources": 866, "revision_annotations": 375, "legacy_mappings": 1732}
FILES = {
    "incidents": "incidents.json",
    "sources": "sources.json",
    "revision_annotations": "revision_annotations.json",
    "legacy_mappings": "legacy_mappings.json",
}
FORBIDDEN = {
    "D", "A", "P", "d_delta", "a_delta", "p_delta",
    "documented_deaths", "additional_deaths", "public_minimum",
}

def forbidden_paths(value, prefix=""):
    found = []
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}/{key}"
            if key in FORBIDDEN:
                found.append(path)
            found.extend(forbidden_paths(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(forbidden_paths(child, f"{prefix}/{index}"))
    return found

class CandidateRecordAppendOnlyStagingTests(unittest.TestCase):
    def test_all_candidate_records_append_replay_and_reopen_without_dap_fields(self):
        records = {}
        for family, filename in FILES.items():
            records[family] = json.loads((BUNDLE / "records" / filename).read_text(encoding="utf-8"))
            self.assertEqual(len(records[family]), EXPECTED[family])
        flattened = [record for family in FILES for record in records[family]]
        self.assertEqual(len(flattened), 3264)
        self.assertTrue(all(not forbidden_paths(record) for record in flattened))

        with tempfile.TemporaryDirectory() as temp:
            database = Path(temp) / "candidate-records-staging-only.sqlite"
            with AppendOnlySQLiteStore(database) as store:
                first = store.append_batch(flattened)
                self.assertEqual(len(first), 3264)
                self.assertTrue(all(not event["idempotent_replay"] for event in first))
                self.assertEqual(store.event_count(), 3264)
                chain = store.verify_chain()
                self.assertTrue(chain["valid"], chain["errors"])
                self.assertEqual(chain["event_count"], 3264)
                replay = store.replay()
                self.assertEqual(replay["record_count"], 3264)
                self.assertEqual(Counter(row["record_type"] for row in replay["records"]), {
                    "incident": 291,
                    "source": 866,
                    "revision_annotation": 375,
                    "legacy_mapping": 1732,
                })
                self.assertEqual(store.integrity_check(), "ok")
                self.assertEqual(store.checkpoint()["busy"], 0)

                retry = store.append_batch(flattened)
                self.assertEqual(len(retry), 3264)
                self.assertTrue(all(event["idempotent_replay"] for event in retry))
                self.assertEqual(store.event_count(), 3264)
                self.assertTrue(store.verify_chain()["valid"])

            with AppendOnlySQLiteStore(database) as reopened:
                replay_after_reopen = reopened.replay()
                self.assertEqual(replay_after_reopen["record_count"], 3264)
                self.assertEqual(replay_after_reopen["snapshot_sha256"], replay["snapshot_sha256"])
                self.assertTrue(reopened.verify_chain()["valid"])
                self.assertEqual(reopened.integrity_check(), "ok")

if __name__ == "__main__":
    unittest.main()
