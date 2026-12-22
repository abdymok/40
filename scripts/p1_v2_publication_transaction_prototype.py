#!/usr/bin/env python3
"""Synthetic SQLite publication transaction/recovery prototype.

This models atomic release mechanics only. Gate values are synthetic booleans;
it is not connected to production authorization, validation, storage or public
publication services and never touches the canonical fatality ledger.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any

from scripts.p1_v2_digest import canonical_json_bytes

ZERO_HASH = "0" * 64
REQUIRED_GATES = (
    "checkpoint_valid",
    "artifact_valid",
    "authorization_valid",
    "evidence_valid",
    "validation_valid",
    "ledger_integrity_valid",
)

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS artifact_blobs (
    artifact_sha256 TEXT PRIMARY KEY,
    payload BLOB NOT NULL
);
CREATE TRIGGER IF NOT EXISTS artifact_blobs_no_update
BEFORE UPDATE ON artifact_blobs
BEGIN SELECT RAISE(ABORT, 'immutable artifact blob: UPDATE prohibited'); END;
CREATE TRIGGER IF NOT EXISTS artifact_blobs_no_delete
BEFORE DELETE ON artifact_blobs
BEGIN SELECT RAISE(ABORT, 'immutable artifact blob: DELETE prohibited'); END;

CREATE TABLE IF NOT EXISTS attempts (
    attempt_id TEXT PRIMARY KEY,
    binding_json TEXT NOT NULL,
    artifact_sha256 TEXT NOT NULL
);
CREATE TRIGGER IF NOT EXISTS attempts_no_update
BEFORE UPDATE ON attempts
BEGIN SELECT RAISE(ABORT, 'immutable attempt binding: UPDATE prohibited'); END;
CREATE TRIGGER IF NOT EXISTS attempts_no_delete
BEFORE DELETE ON attempts
BEGIN SELECT RAISE(ABORT, 'immutable attempt binding: DELETE prohibited'); END;

CREATE TABLE IF NOT EXISTS publication_events (
    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id TEXT NOT NULL UNIQUE,
    attempt_id TEXT NOT NULL,
    event_type TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    previous_event_hash TEXT NOT NULL,
    event_hash TEXT NOT NULL UNIQUE,
    UNIQUE(attempt_id, event_type)
);
CREATE TRIGGER IF NOT EXISTS publication_events_no_update
BEFORE UPDATE ON publication_events
BEGIN SELECT RAISE(ABORT, 'append-only publication events: UPDATE prohibited'); END;
CREATE TRIGGER IF NOT EXISTS publication_events_no_delete
BEFORE DELETE ON publication_events
BEGIN SELECT RAISE(ABORT, 'append-only publication events: DELETE prohibited'); END;

CREATE TABLE IF NOT EXISTS releases (
    release_id TEXT PRIMARY KEY,
    attempt_id TEXT NOT NULL UNIQUE,
    binding_json TEXT NOT NULL,
    artifact_sha256 TEXT NOT NULL,
    previous_release_id TEXT,
    correction_of_release_id TEXT,
    committed_event_id TEXT NOT NULL UNIQUE
);
CREATE TRIGGER IF NOT EXISTS releases_no_update
BEFORE UPDATE ON releases
BEGIN SELECT RAISE(ABORT, 'immutable release record: UPDATE prohibited'); END;
CREATE TRIGGER IF NOT EXISTS releases_no_delete
BEFORE DELETE ON releases
BEGIN SELECT RAISE(ABORT, 'immutable release record: DELETE prohibited'); END;

CREATE TABLE IF NOT EXISTS current_release (
    singleton INTEGER PRIMARY KEY CHECK(singleton = 1),
    release_id TEXT,
    event_id TEXT
);
INSERT OR IGNORE INTO current_release(singleton, release_id, event_id)
VALUES (1, NULL, NULL);
CREATE TRIGGER IF NOT EXISTS current_release_requires_durable_release
BEFORE UPDATE OF release_id, event_id ON current_release
WHEN NEW.release_id IS NOT NULL AND NOT EXISTS (
    SELECT 1 FROM releases r
    JOIN artifact_blobs a ON a.artifact_sha256 = r.artifact_sha256
    JOIN publication_events e ON e.event_id = r.committed_event_id
    WHERE r.release_id = NEW.release_id
      AND e.event_id = NEW.event_id
)
BEGIN SELECT RAISE(ABORT, 'public release pointer requires durable artifact, release record and commit event'); END;
CREATE TRIGGER IF NOT EXISTS current_release_no_delete
BEFORE DELETE ON current_release
BEGIN SELECT RAISE(ABORT, 'current release singleton cannot be deleted'); END;
"""


class PublicationProtocolError(ValueError):
    pass


class PublicationTransactionPrototype:
    def __init__(self, path: str | Path):
        self.path = str(path)
        self.connection = sqlite3.connect(self.path, isolation_level=None)
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.execute("PRAGMA journal_mode = WAL")
        self.connection.execute("PRAGMA synchronous = FULL")
        self.connection.execute("PRAGMA busy_timeout = 5000")
        self.connection.executescript(SCHEMA_SQL)

    def integrity_check(self) -> str:
        result = self.connection.execute("PRAGMA integrity_check").fetchone()
        return str(result[0]) if result else "missing"

    def checkpoint(self) -> dict[str, int]:
        busy, log_frames, checkpointed_frames = self.connection.execute(
            "PRAGMA wal_checkpoint(FULL)"
        ).fetchone()
        return {
            "busy": int(busy),
            "log_frames": int(log_frames),
            "checkpointed_frames": int(checkpointed_frames),
        }

    def close(self) -> None:
        self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    @staticmethod
    def artifact_digest(artifact_bytes: bytes) -> str:
        return hashlib.sha256(artifact_bytes).hexdigest()

    def _append_event(self, attempt_id: str, event_type: str,
                      payload: dict[str, Any]) -> dict[str, Any]:
        last = self.connection.execute(
            "SELECT sequence, event_hash FROM publication_events ORDER BY sequence DESC LIMIT 1"
        ).fetchone()
        sequence = int(last[0]) + 1 if last else 1
        previous_hash = str(last[1]) if last else ZERO_HASH
        envelope = {
            "sequence": sequence,
            "attempt_id": attempt_id,
            "event_type": event_type,
            "payload": payload,
            "previous_event_hash": previous_hash,
        }
        event_hash = hashlib.sha256(canonical_json_bytes(envelope)).hexdigest()
        event_id = f"pub_{event_hash}"
        payload_json = canonical_json_bytes(payload).decode("utf-8")
        self.connection.execute(
            """INSERT INTO publication_events
               (sequence, event_id, attempt_id, event_type, payload_json,
                previous_event_hash, event_hash)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (sequence, event_id, attempt_id, event_type, payload_json,
             previous_hash, event_hash),
        )
        return {
            "sequence": sequence,
            "event_id": event_id,
            "event_hash": event_hash,
            "previous_event_hash": previous_hash,
        }

    def prepare(self, attempt_id: str, binding: dict[str, Any],
                artifact_bytes: bytes) -> dict[str, Any]:
        if not isinstance(attempt_id, str) or not attempt_id.strip():
            raise PublicationProtocolError("attempt_id is required")
        if not isinstance(binding, dict):
            raise PublicationProtocolError("binding must be an object")
        if not isinstance(artifact_bytes, bytes):
            raise PublicationProtocolError("artifact_bytes must be bytes")
        artifact_sha = self.artifact_digest(artifact_bytes)
        if binding.get("artifact_sha256") != artifact_sha:
            raise PublicationProtocolError("artifact digest does not match the exact attempt binding")
        for key in ("series_id", "checkpoint_id", "authorization_id"):
            if not isinstance(binding.get(key), str) or not binding[key].strip():
                raise PublicationProtocolError(f"binding requires non-empty {key}")
        if "expected_previous_release_id" not in binding:
            raise PublicationProtocolError("binding must explicitly pin expected_previous_release_id (null is valid)")
        expected_previous = binding.get("expected_previous_release_id")
        if expected_previous is not None and (not isinstance(expected_previous, str) or not expected_previous):
            raise PublicationProtocolError("expected_previous_release_id must be a non-empty string or null")
        correction_of = binding.get("correction_of_release_id")
        integrity = self.verify_chain()
        if not integrity["valid"]:
            raise PublicationProtocolError("cannot prepare against an invalid publication event chain")
        binding_json = canonical_json_bytes(binding).decode("utf-8")

        try:
            self.connection.execute("BEGIN IMMEDIATE")
            existing = self.connection.execute(
                "SELECT binding_json, artifact_sha256 FROM attempts WHERE attempt_id=?",
                (attempt_id,),
            ).fetchone()
            if existing is not None:
                if existing[0] != binding_json or existing[1] != artifact_sha:
                    raise PublicationProtocolError(
                        "attempt identity cannot be reused with a changed checkpoint, artifact or authorization binding"
                    )
                release = self.connection.execute(
                    "SELECT release_id, committed_event_id FROM releases WHERE attempt_id=?",
                    (attempt_id,),
                ).fetchone()
                self.connection.execute("COMMIT")
                return {
                    "status": "COMMITTED" if release else "PREPARED",
                    "attempt_id": attempt_id,
                    "release_id": release[0] if release else None,
                    "idempotent_retry": True,
                }

            if correction_of is not None:
                exists = self.connection.execute(
                    "SELECT 1 FROM releases WHERE release_id=?", (correction_of,)
                ).fetchone()
                if exists is None:
                    raise PublicationProtocolError("correction must reference an existing committed release")

            existing_blob = self.connection.execute(
                "SELECT payload FROM artifact_blobs WHERE artifact_sha256=?",
                (artifact_sha,),
            ).fetchone()
            if existing_blob is not None and bytes(existing_blob[0]) != artifact_bytes:
                raise PublicationProtocolError("artifact digest collision or inconsistent stored blob")
            if existing_blob is None:
                self.connection.execute(
                    "INSERT INTO artifact_blobs(artifact_sha256, payload) VALUES (?, ?)",
                    (artifact_sha, sqlite3.Binary(artifact_bytes)),
                )
            self.connection.execute(
                "INSERT INTO attempts(attempt_id, binding_json, artifact_sha256) VALUES (?, ?, ?)",
                (attempt_id, binding_json, artifact_sha),
            )
            self._append_event(attempt_id, "PREPARED", {
                "binding": binding,
                "artifact_sha256": artifact_sha,
            })
            self.connection.execute("COMMIT")
            return {
                "status": "PREPARED",
                "attempt_id": attempt_id,
                "release_id": None,
                "idempotent_retry": False,
            }
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def commit(self, attempt_id: str, gates: dict[str, Any],
               failpoint: str | None = None) -> dict[str, Any]:
        if failpoint not in {None, "before_commit", "after_commit"}:
            raise PublicationProtocolError(f"unsupported failpoint: {failpoint}")
        missing = [key for key in REQUIRED_GATES if not isinstance(gates, dict) or gates.get(key) is not True]
        if missing:
            raise PublicationProtocolError("required publication gates not all true: " + ", ".join(missing))
        integrity = self.verify_chain()
        if not integrity["valid"]:
            raise PublicationProtocolError("cannot commit against an invalid publication event chain")

        try:
            self.connection.execute("BEGIN IMMEDIATE")
            attempt = self.connection.execute(
                "SELECT binding_json, artifact_sha256 FROM attempts WHERE attempt_id=?",
                (attempt_id,),
            ).fetchone()
            if attempt is None:
                raise PublicationProtocolError(f"unknown prepared attempt: {attempt_id}")
            existing = self.connection.execute(
                "SELECT release_id, committed_event_id FROM releases WHERE attempt_id=?",
                (attempt_id,),
            ).fetchone()
            if existing is not None:
                self.connection.execute("COMMIT")
                result = self.get_release(existing[0])
                result["idempotent_retry"] = True
                return result

            binding_json, artifact_sha = attempt
            binding = json.loads(binding_json)
            blob = self.connection.execute(
                "SELECT payload FROM artifact_blobs WHERE artifact_sha256=?",
                (artifact_sha,),
            ).fetchone()
            if blob is None or self.artifact_digest(bytes(blob[0])) != artifact_sha:
                raise PublicationProtocolError("prepared artifact is missing or fails digest verification")

            pointer = self.connection.execute(
                "SELECT release_id FROM current_release WHERE singleton=1"
            ).fetchone()
            previous_release_id = pointer[0] if pointer else None
            if previous_release_id != binding.get("expected_previous_release_id"):
                raise PublicationProtocolError(
                    "current release changed after preparation; expected_previous_release_id does not match"
                )
            correction_of = binding.get("correction_of_release_id")
            release_seed = {
                "attempt_id": attempt_id,
                "binding": binding,
                "previous_release_id": previous_release_id,
            }
            release_id = "rel_" + hashlib.sha256(canonical_json_bytes(release_seed)).hexdigest()[:32]
            event_payload = {
                "release_id": release_id,
                "artifact_sha256": artifact_sha,
                "checkpoint_id": binding["checkpoint_id"],
                "authorization_id": binding["authorization_id"],
                "series_id": binding["series_id"],
                "previous_release_id": previous_release_id,
                "correction_of_release_id": correction_of,
            }
            event = self._append_event(attempt_id, "COMMITTED", event_payload)
            self.connection.execute(
                """INSERT INTO releases
                   (release_id, attempt_id, binding_json, artifact_sha256,
                    previous_release_id, correction_of_release_id, committed_event_id)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (release_id, attempt_id, binding_json, artifact_sha,
                 previous_release_id, correction_of, event["event_id"]),
            )
            self.connection.execute(
                "UPDATE current_release SET release_id=?, event_id=? WHERE singleton=1",
                (release_id, event["event_id"]),
            )
            if failpoint == "before_commit":
                raise TimeoutError("synthetic timeout before transaction commit")
            self.connection.execute("COMMIT")
            if failpoint == "after_commit":
                raise TimeoutError("synthetic timeout after transaction commit")
            result = self.get_release(release_id)
            result["idempotent_retry"] = False
            return result
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def get_release(self, release_id: str) -> dict[str, Any]:
        row = self.connection.execute(
            """SELECT release_id, attempt_id, binding_json, artifact_sha256,
                      previous_release_id, correction_of_release_id, committed_event_id
               FROM releases WHERE release_id=?""",
            (release_id,),
        ).fetchone()
        if row is None:
            raise PublicationProtocolError(f"unknown release: {release_id}")
        blob = self.connection.execute(
            "SELECT payload FROM artifact_blobs WHERE artifact_sha256=?",
            (row[3],),
        ).fetchone()
        if blob is None:
            raise PublicationProtocolError(f"release artifact missing: {release_id}")
        artifact_bytes = bytes(blob[0])
        if self.artifact_digest(artifact_bytes) != row[3]:
            raise PublicationProtocolError(f"release artifact digest mismatch: {release_id}")
        return {
            "status": "COMMITTED",
            "release_id": row[0],
            "attempt_id": row[1],
            "binding": json.loads(row[2]),
            "artifact_sha256": row[3],
            "previous_release_id": row[4],
            "correction_of_release_id": row[5],
            "committed_event_id": row[6],
            "artifact_bytes": artifact_bytes,
        }

    def read_current_release(self) -> dict[str, Any] | None:
        row = self.connection.execute(
            "SELECT release_id, event_id FROM current_release WHERE singleton=1"
        ).fetchone()
        if row is None or row[0] is None:
            return None
        release = self.get_release(row[0])
        if release["committed_event_id"] != row[1]:
            raise PublicationProtocolError("current release pointer/event binding mismatch")
        return release

    def _is_ancestor(self, ancestor_id: str, current_id: str | None) -> bool:
        cursor = current_id
        seen = set()
        while cursor is not None and cursor not in seen:
            if cursor == ancestor_id:
                return True
            seen.add(cursor)
            row = self.connection.execute(
                "SELECT previous_release_id FROM releases WHERE release_id=?",
                (cursor,),
            ).fetchone()
            if row is None:
                return False
            cursor = row[0]
        return False

    def recover(self, attempt_id: str) -> dict[str, Any]:
        integrity = self.verify_chain()
        if not integrity["valid"]:
            return {
                "status": "QUARANTINED",
                "attempt_id": attempt_id,
                "reason": "publication event hash chain is invalid",
                "errors": integrity["errors"],
            }
        attempt = self.connection.execute(
            "SELECT artifact_sha256 FROM attempts WHERE attempt_id=?",
            (attempt_id,),
        ).fetchone()
        if attempt is None:
            return {"status": "NOT_FOUND", "attempt_id": attempt_id}
        prepared = self.connection.execute(
            "SELECT event_id FROM publication_events WHERE attempt_id=? AND event_type='PREPARED'",
            (attempt_id,),
        ).fetchone()
        if prepared is None:
            return {"status": "QUARANTINED", "attempt_id": attempt_id, "reason": "attempt lacks PREPARED event"}
        release = self.connection.execute(
            "SELECT release_id, committed_event_id FROM releases WHERE attempt_id=?",
            (attempt_id,),
        ).fetchone()
        pointer = self.connection.execute(
            "SELECT release_id, event_id FROM current_release WHERE singleton=1"
        ).fetchone()
        current_id, current_event_id = pointer if pointer else (None, None)
        if current_id is not None:
            try:
                current = self.get_release(current_id)
                if current["committed_event_id"] != current_event_id:
                    raise PublicationProtocolError("pointer event mismatch")
            except PublicationProtocolError as exc:
                return {
                    "status": "QUARANTINED",
                    "attempt_id": attempt_id,
                    "reason": f"ambiguous current release state: {exc}",
                }
        if release is not None:
            release_id, event_id = release
            event = self.connection.execute(
                "SELECT event_id, payload_json FROM publication_events WHERE attempt_id=? AND event_type='COMMITTED'",
                (attempt_id,),
            ).fetchone()
            if event is None or event[0] != event_id:
                return {"status": "QUARANTINED", "attempt_id": attempt_id, "reason": "release/commit event mismatch"}
            payload = json.loads(event[1])
            if payload.get("release_id") != release_id:
                return {"status": "QUARANTINED", "attempt_id": attempt_id, "reason": "commit payload/release mismatch"}
            if current_id != release_id and not self._is_ancestor(release_id, current_id):
                return {"status": "QUARANTINED", "attempt_id": attempt_id, "reason": "committed release is not on current release history"}
            return {"status": "COMMITTED", "attempt_id": attempt_id, "release_id": release_id}
        binding_row = self.connection.execute(
            "SELECT binding_json FROM attempts WHERE attempt_id=?", (attempt_id,)
        ).fetchone()
        expected_previous = json.loads(binding_row[0]).get("expected_previous_release_id")
        if current_id != expected_previous:
            return {
                "status": "QUARANTINED",
                "attempt_id": attempt_id,
                "reason": "current release differs from the attempt's pinned predecessor",
            }
        return {
            "status": "PREPARED_NOT_COMMITTED",
            "attempt_id": attempt_id,
            "current_release_id": current_id,
        }

    def verify_chain(self) -> dict[str, Any]:
        rows = self.connection.execute(
            """SELECT sequence, event_id, attempt_id, event_type, payload_json,
                      previous_event_hash, event_hash
               FROM publication_events ORDER BY sequence"""
        ).fetchall()
        expected_sequence, previous_hash, errors = 1, ZERO_HASH, []
        for row in rows:
            sequence, event_id, attempt_id, event_type, payload_json, prior, stored = row
            try:
                payload = json.loads(payload_json)
                envelope = {
                    "sequence": sequence,
                    "attempt_id": attempt_id,
                    "event_type": event_type,
                    "payload": payload,
                    "previous_event_hash": previous_hash,
                }
                actual = hashlib.sha256(canonical_json_bytes(envelope)).hexdigest()
            except Exception as exc:
                errors.append(f"sequence {sequence}: invalid event payload: {exc}")
                continue
            if sequence != expected_sequence:
                errors.append(f"sequence gap: expected {expected_sequence}, got {sequence}")
            if prior != previous_hash:
                errors.append(f"sequence {sequence}: previous hash mismatch")
            if stored != actual:
                errors.append(f"sequence {sequence}: event hash mismatch")
            if event_id != f"pub_{stored}":
                errors.append(f"sequence {sequence}: event ID mismatch")
            previous_hash = stored
            expected_sequence += 1
        return {"valid": not errors, "event_count": len(rows), "head_hash": previous_hash, "errors": errors}

    def event_count(self) -> int:
        return int(self.connection.execute("SELECT COUNT(*) FROM publication_events").fetchone()[0])
