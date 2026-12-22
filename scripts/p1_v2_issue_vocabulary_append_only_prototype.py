#!/usr/bin/env python3
"""Temporary SQLite append-only prototype for Decision 157 issue/vocabulary records."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from scripts.p1_v2_digest import PROFILE_ID, compute_record_digest, verify_record_digest
from scripts.validate_p1_v2_shared_infrastructure_schemas import load_validators, validate_record

ROOT = Path(__file__).resolve().parents[1]


class IssueVocabularyAppendOnlyStore:
    def __init__(self, database: Path):
        self.database = Path(database)
        self.database.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.database, isolation_level=None)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.connection.execute("PRAGMA journal_mode=WAL")
        self.connection.execute("PRAGMA synchronous=FULL")
        self.validators = load_validators()
        self._create_schema()

    def _create_schema(self) -> None:
        self.connection.executescript("""
        CREATE TABLE IF NOT EXISTS vocabulary_entries (
            vocab_entry_id TEXT PRIMARY KEY,
            vocabulary_name TEXT NOT NULL,
            code TEXT NOT NULL,
            introduced_in TEXT NOT NULL,
            supersedes_entry_id TEXT NULL REFERENCES vocabulary_entries(vocab_entry_id),
            payload_json TEXT NOT NULL,
            UNIQUE(vocabulary_name, code, introduced_in)
        );
        CREATE TABLE IF NOT EXISTS vocabulary_release_manifests (
            release_id TEXT PRIMARY KEY,
            content_hash TEXT NULL,
            payload_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS issue_events (
            issue_event_id TEXT PRIMARY KEY,
            issue_id TEXT NOT NULL,
            sequence INTEGER NOT NULL,
            event_kind TEXT NOT NULL,
            vocabulary_release_id TEXT NOT NULL REFERENCES vocabulary_release_manifests(release_id),
            prior_event_id TEXT NULL REFERENCES issue_events(issue_event_id),
            event_hash TEXT NULL,
            payload_json TEXT NOT NULL,
            UNIQUE(issue_id, sequence)
        );
        CREATE TRIGGER IF NOT EXISTS vocabulary_entries_no_update
        BEFORE UPDATE ON vocabulary_entries BEGIN SELECT RAISE(ABORT, 'vocabulary entries are append-only'); END;
        CREATE TRIGGER IF NOT EXISTS vocabulary_entries_no_delete
        BEFORE DELETE ON vocabulary_entries BEGIN SELECT RAISE(ABORT, 'vocabulary entries are append-only'); END;
        CREATE TRIGGER IF NOT EXISTS vocabulary_release_manifests_no_update
        BEFORE UPDATE ON vocabulary_release_manifests BEGIN SELECT RAISE(ABORT, 'vocabulary release manifests are append-only'); END;
        CREATE TRIGGER IF NOT EXISTS vocabulary_release_manifests_no_delete
        BEFORE DELETE ON vocabulary_release_manifests BEGIN SELECT RAISE(ABORT, 'vocabulary release manifests are append-only'); END;
        CREATE TRIGGER IF NOT EXISTS issue_events_no_update
        BEFORE UPDATE ON issue_events BEGIN SELECT RAISE(ABORT, 'issue events are append-only'); END;
        CREATE TRIGGER IF NOT EXISTS issue_events_no_delete
        BEFORE DELETE ON issue_events BEGIN SELECT RAISE(ABORT, 'issue events are append-only'); END;
        """)

    def _validate(self, record: dict[str, Any]) -> None:
        errors = validate_record(record, self.validators)
        if errors:
            raise ValueError("shared infrastructure schema validation failed: " + "; ".join(errors[:5]))

    @staticmethod
    def _payload(record: dict[str, Any]) -> str:
        return json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    def insert_vocabulary_entry(self, record: dict[str, Any]) -> None:
        self._validate(record)
        if record.get("record_type") != "vocabulary_entry":
            raise ValueError("expected vocabulary_entry")
        prior_id = record.get("supersedes_entry_id")
        if prior_id:
            prior = self.connection.execute(
                "SELECT payload_json FROM vocabulary_entries WHERE vocab_entry_id=?",
                (prior_id,),
            ).fetchone()
            if prior is None:
                raise ValueError("superseded vocabulary entry does not exist")
            old = json.loads(prior["payload_json"])
            if (old.get("vocabulary_name"), old.get("code")) != (record.get("vocabulary_name"), record.get("code")):
                raise ValueError("supersession must retain the same vocabulary name and code")
        self.connection.execute(
            "INSERT INTO vocabulary_entries(vocab_entry_id,vocabulary_name,code,introduced_in,supersedes_entry_id,payload_json) VALUES(?,?,?,?,?,?)",
            (record["vocab_entry_id"], record["vocabulary_name"], record["code"],
             record["introduced_in"], prior_id, self._payload(record)),
        )

    def insert_vocabulary_release_manifest(self, record: dict[str, Any], *, require_digest: bool = False) -> None:
        self._validate(record)
        if record.get("record_type") != "vocabulary_release_manifest":
            raise ValueError("expected vocabulary_release_manifest")
        digest = record.get("content_hash")
        if require_digest and not verify_record_digest(record):
            raise ValueError("frozen vocabulary release requires a valid content digest")
        if digest is not None and not verify_record_digest(record):
            raise ValueError("vocabulary release content digest mismatch")
        for group in record.get("entries", []):
            vocabulary_name = group.get("vocabulary_name")
            for entry_id in group.get("entry_ids", []):
                row = self.connection.execute(
                    "SELECT vocabulary_name FROM vocabulary_entries WHERE vocab_entry_id=?",
                    (entry_id,),
                ).fetchone()
                if row is None or row["vocabulary_name"] != vocabulary_name:
                    raise ValueError("release manifest contains a missing or wrong-vocabulary entry reference")
        self.connection.execute(
            "INSERT INTO vocabulary_release_manifests(release_id,content_hash,payload_json) VALUES(?,?,?)",
            (record["release_id"], digest, self._payload(record)),
        )

    def insert_issue_event(self, record: dict[str, Any]) -> None:
        self._validate(record)
        if record.get("record_type") != "issue_event":
            raise ValueError("expected issue_event")
        release = self.connection.execute(
            "SELECT payload_json FROM vocabulary_release_manifests WHERE release_id=?",
            (record["vocabulary_release_id"],),
        ).fetchone()
        if release is None:
            raise ValueError("issue event references an unknown vocabulary release")
        manifest = json.loads(release["payload_json"])
        member_ids = set()
        for group in manifest.get("entries", []):
            if group.get("vocabulary_name") == "issue_event_kind":
                member_ids.update(group.get("entry_ids", []))
        active = False
        for entry_id in member_ids:
            entry_row = self.connection.execute(
                "SELECT payload_json FROM vocabulary_entries WHERE vocab_entry_id=?",
                (entry_id,),
            ).fetchone()
            if entry_row is None:
                continue
            entry = json.loads(entry_row["payload_json"])
            if entry.get("code") == record["event_kind"] and entry.get("status") == "active":
                active = True
                break
        if not active:
            raise ValueError("issue event kind is not active in its pinned vocabulary release")
        previous = self.connection.execute(
            "SELECT issue_event_id,sequence FROM issue_events WHERE issue_id=? ORDER BY sequence DESC LIMIT 1",
            (record["issue_id"],),
        ).fetchone()
        expected_sequence = 1 if previous is None else previous["sequence"] + 1
        expected_prior = None if previous is None else previous["issue_event_id"]
        if record["sequence"] != expected_sequence or record.get("prior_event_id") != expected_prior:
            raise ValueError("issue event must append to the exact contiguous predecessor chain")
        event_hash = record.get("event_hash")
        if event_hash is not None and not verify_record_digest(record, ("/sequence",)):
            raise ValueError("issue event digest mismatch")
        self.connection.execute(
            "INSERT INTO issue_events(issue_event_id,issue_id,sequence,event_kind,vocabulary_release_id,prior_event_id,event_hash,payload_json) VALUES(?,?,?,?,?,?,?,?)",
            (record["issue_event_id"], record["issue_id"], record["sequence"], record["event_kind"],
             record["vocabulary_release_id"], record.get("prior_event_id"), event_hash, self._payload(record)),
        )

    def append_release_bundle(
        self,
        entries: list[dict[str, Any]],
        manifest: dict[str, Any],
        events: list[dict[str, Any]],
        *,
        require_digest: bool = True,
    ) -> None:
        """Atomically append one vocabulary release and its issue-event batch."""
        self.connection.execute("BEGIN IMMEDIATE")
        try:
            for entry in entries:
                self.insert_vocabulary_entry(entry)
            self.insert_vocabulary_release_manifest(manifest, require_digest=require_digest)
            for event in events:
                self.insert_issue_event(event)
            self.connection.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def verify_release(self, release_id: str) -> bool:
        row = self.connection.execute(
            "SELECT payload_json FROM vocabulary_release_manifests WHERE release_id=?",
            (release_id,),
        ).fetchone()
        if row is None:
            return False
        record = json.loads(row["payload_json"])
        if record.get("content_hash") is not None and not verify_record_digest(record):
            return False
        for group in record.get("entries", []):
            for entry_id in group.get("entry_ids", []):
                entry = self.connection.execute(
                    "SELECT vocabulary_name FROM vocabulary_entries WHERE vocab_entry_id=?",
                    (entry_id,),
                ).fetchone()
                if entry is None or entry["vocabulary_name"] != group.get("vocabulary_name"):
                    return False
        return True

    def verify_issue_chain(self, issue_id: str) -> bool:
        rows = self.connection.execute(
            "SELECT * FROM issue_events WHERE issue_id=? ORDER BY sequence",
            (issue_id,),
        ).fetchall()
        for index, row in enumerate(rows):
            expected_sequence = index + 1
            expected_prior = None if index == 0 else rows[index - 1]["issue_event_id"]
            if row["sequence"] != expected_sequence or row["prior_event_id"] != expected_prior:
                return False
            record = json.loads(row["payload_json"])
            if record.get("event_hash") is not None and not verify_record_digest(record, ("/sequence",)):
                return False
        return bool(rows)

    def counts(self) -> dict[str, int]:
        return {
            "issue_events": self.connection.execute("SELECT COUNT(*) FROM issue_events").fetchone()[0],
            "vocabulary_entries": self.connection.execute("SELECT COUNT(*) FROM vocabulary_entries").fetchone()[0],
            "vocabulary_release_manifests": self.connection.execute("SELECT COUNT(*) FROM vocabulary_release_manifests").fetchone()[0],
        }

    def integrity_check(self) -> str:
        return self.connection.execute("PRAGMA integrity_check").fetchone()[0]

    def close(self) -> None:
        self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
