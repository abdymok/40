import copy
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts.p1_v2_digest import compute_record_digest
from scripts.p1_v2_issue_vocabulary_append_only_prototype import IssueVocabularyAppendOnlyStore

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fatality-ledger/fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json"


def fixture_records():
    pack = json.loads(FIXTURE.read_text(encoding="utf-8"))
    fixture = next(x for x in pack["fixtures"] if x["id"] == "IVOC-001")
    records = fixture["records"]
    entries = [copy.deepcopy(r) for r in records if r.get("record_type") == "vocabulary_entry"]
    manifest = copy.deepcopy(next(r for r in records if r.get("record_type") == "vocabulary_release_manifest"))
    events = [copy.deepcopy(r) for r in records if r.get("record_type") == "issue_event"]
    for event in events:
        event["event_hash"] = compute_record_digest(event, ("/sequence",))
    manifest["content_hash"] = compute_record_digest(manifest)
    return entries, manifest, events


class IssueVocabularyAppendOnlyPrototypeTests(unittest.TestCase):
    def test_release_bundle_rolls_back_all_records_when_event_chain_is_invalid(self):
        entries, manifest, events = fixture_records()
        events[0]["sequence"] = 2
        events[0]["event_hash"] = compute_record_digest(events[0], ("/sequence",))
        with tempfile.TemporaryDirectory() as temp:
            database = Path(temp) / "issue-vocabulary-rollback.sqlite"
            with IssueVocabularyAppendOnlyStore(database) as store:
                with self.assertRaisesRegex(ValueError, "contiguous predecessor chain"):
                    store.append_release_bundle(entries, manifest, events, require_digest=True)
                self.assertEqual(store.counts(), {
                    "issue_events": 0,
                    "vocabulary_entries": 0,
                    "vocabulary_release_manifests": 0,
                })
                self.assertEqual(store.integrity_check(), "ok")

    def test_actual_issue_vocabulary_records_are_append_only_and_recoverable(self):
        entries, manifest, events = fixture_records()
        with tempfile.TemporaryDirectory() as temp:
            database = Path(temp) / "issue-vocabulary.sqlite"
            with IssueVocabularyAppendOnlyStore(database) as store:
                store.append_release_bundle(entries, manifest, events, require_digest=True)

                self.assertTrue(store.verify_release(manifest["release_id"]))
                self.assertTrue(store.verify_issue_chain(events[0]["issue_id"]))
                self.assertEqual(store.counts(), {
                    "issue_events": 4,
                    "vocabulary_entries": 5,
                    "vocabulary_release_manifests": 1,
                })
                self.assertEqual(store.integrity_check(), "ok")

                mutations = [
                    ("UPDATE issue_events SET payload_json='{}' WHERE issue_event_id=?", events[0]["issue_event_id"]),
                    ("DELETE FROM issue_events WHERE issue_event_id=?", events[0]["issue_event_id"]),
                    ("UPDATE vocabulary_entries SET payload_json='{}' WHERE vocab_entry_id=?", entries[0]["vocab_entry_id"]),
                    ("DELETE FROM vocabulary_entries WHERE vocab_entry_id=?", entries[0]["vocab_entry_id"]),
                    ("UPDATE vocabulary_release_manifests SET payload_json='{}' WHERE release_id=?", manifest["release_id"]),
                    ("DELETE FROM vocabulary_release_manifests WHERE release_id=?", manifest["release_id"]),
                ]
                for sql, key in mutations:
                    with self.subTest(sql=sql), self.assertRaises(sqlite3.IntegrityError):
                        store.connection.execute(sql, (key,))

                duplicate = copy.deepcopy(entries[0])
                duplicate["vocab_entry_id"] = "vocab_00000000-0000-4000-8000-000000000016"
                with self.assertRaises(sqlite3.IntegrityError):
                    store.insert_vocabulary_entry(duplicate)

                superseding = copy.deepcopy(entries[0])
                superseding.update({
                    "vocab_entry_id": "vocab_00000000-0000-4000-8000-000000000017",
                    "introduced_in": "vocab-release-0.1.1",
                    "supersedes_entry_id": entries[0]["vocab_entry_id"],
                    "definition": "A revised definition introduced as a new immutable entry.",
                    "recorded_at": "2026-12-22T13:00:00Z",
                })
                old_payload = store.connection.execute(
                    "SELECT payload_json FROM vocabulary_entries WHERE vocab_entry_id=?",
                    (entries[0]["vocab_entry_id"],),
                ).fetchone()["payload_json"]
                store.insert_vocabulary_entry(superseding)
                release2 = copy.deepcopy(manifest)
                release2.update({
                    "release_id": "vocab-release-0.1.1",
                    "entries": [{
                        "vocabulary_name": "issue_event_kind",
                        "entry_ids": [superseding["vocab_entry_id"], *[e["vocab_entry_id"] for e in entries[1:]]],
                    }],
                    "content_hash": None,
                })
                release2["content_hash"] = compute_record_digest(release2)
                store.insert_vocabulary_release_manifest(release2, require_digest=True)
                self.assertTrue(store.verify_release(release2["release_id"]))
                new_event = copy.deepcopy(events[0])
                new_event.update({
                    "issue_event_id": "issev_00000000-0000-4000-8000-000000000005",
                    "issue_id": "iss_00000000-0000-4000-8000-000000000002",
                    "vocabulary_release_id": release2["release_id"],
                    "event_hash": None,
                })
                new_event["event_hash"] = compute_record_digest(new_event, ("/sequence",))
                store.insert_issue_event(new_event)
                self.assertTrue(store.verify_issue_chain(new_event["issue_id"]))
                self.assertEqual(
                    store.connection.execute(
                        "SELECT payload_json FROM vocabulary_entries WHERE vocab_entry_id=?",
                        (entries[0]["vocab_entry_id"],),
                    ).fetchone()["payload_json"],
                    old_payload,
                )

                bad_release = copy.deepcopy(release2)
                bad_release["release_id"] = "vocab-release-bad"
                bad_release["content_hash"] = "0" * 64
                with self.assertRaises(ValueError):
                    store.insert_vocabulary_release_manifest(bad_release, require_digest=True)

                unknown_release_event = copy.deepcopy(new_event)
                unknown_release_event["issue_event_id"] = "issev_00000000-0000-4000-8000-000000000006"
                unknown_release_event["issue_id"] = "iss_00000000-0000-4000-8000-000000000003"
                unknown_release_event["vocabulary_release_id"] = "missing-release"
                unknown_release_event["event_hash"] = compute_record_digest(unknown_release_event, ("/sequence",))
                with self.assertRaisesRegex(ValueError, "unknown vocabulary release"):
                    store.insert_issue_event(unknown_release_event)

                self.assertEqual(store.counts(), {
                    "issue_events": 5,
                    "vocabulary_entries": 6,
                    "vocabulary_release_manifests": 2,
                })

            with IssueVocabularyAppendOnlyStore(database) as reopened:
                self.assertEqual(reopened.counts(), {
                    "issue_events": 5,
                    "vocabulary_entries": 6,
                    "vocabulary_release_manifests": 2,
                })
                self.assertTrue(reopened.verify_release("vocab-release-0.1.0"))
                self.assertTrue(reopened.verify_release("vocab-release-0.1.1"))
                self.assertTrue(reopened.verify_issue_chain("iss_00000000-0000-4000-8000-000000000001"))
                self.assertTrue(reopened.verify_issue_chain("iss_00000000-0000-4000-8000-000000000002"))
                self.assertEqual(reopened.integrity_check(), "ok")


if __name__ == "__main__":
    unittest.main()
