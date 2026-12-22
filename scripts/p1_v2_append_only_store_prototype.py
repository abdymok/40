#!/usr/bin/env python3
"""Isolated SQLite append-only persistence prototype for synthetic v2 records.

This is a contract experiment, not a production storage adapter. It accepts
only synthetic records supplied by tests or callers and never reads/writes the
canonical fatality ledger.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any, Callable, Iterable

from scripts.p1_v2_digest import canonical_json_bytes

ZERO_HASH = "0" * 64

# Prototype-level guard: identity, claim and source operations cannot carry
# fields that directly set or adjust protected D/A/P measures.
MEASURE_ISOLATED_OPERATION_TYPES = {
    "incident", "incident_identity_decision", "claim", "claim_source_link", "claim_assessment",
    "source", "source_version", "source_observation", "source_relationship",
    "source_assessment", "revision_annotation", "issue", "issue_event", "reassessment",
}
FORBIDDEN_OPERATION_FIELDS = {
    "D", "A", "P", "d_delta", "a_delta", "p_delta",
    "documented_deaths_delta", "additional_deaths_delta", "public_minimum_delta",
    "documented_deaths", "additional_deaths", "public_minimum",
}


def _forbidden_measure_paths(value: Any, prefix: str = "") -> list[str]:
    found = []
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if key in FORBIDDEN_OPERATION_FIELDS:
                found.append(path)
            found.extend(_forbidden_measure_paths(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_forbidden_measure_paths(child, f"{prefix}[{index}]"))
    return found


RECORD_ID_FIELDS = {
    "incident": "incident_entity_id",
    "source": "source_id",
    "source_version": "source_version_id",
    "source_observation": "source_observation_id",
    "source_relationship": "source_relationship_id",
    "source_assessment": "source_assessment_id",
    "claim": "claim_id",
    "claim_source_link": "claim_source_link_id",
    "claim_assessment": "claim_assessment_id",
    "incident_identity_decision": "incident_identity_decision_id",
    "fatality_unit": "fatality_unit_id",
    "count_cohort": "cohort_id",
    "count_partition": "partition_id",
    "scope_decision": "decision_id",
    "p_checkpoint": "checkpoint_id",
    "p_contribution": "contribution_id",
    "p_transition": "transition_id",
    "publication_attempt": "publication_attempt_event_id",
    "timing_assertion": "timing_assertion_id",
    "revision_annotation": "revision_annotation_id",
    "issue": "issue_id",
    "legacy_mapping": "legacy_mapping_id",
    "reassessment": "reassessment_id",
    "p_public_correction": "public_correction_id",
    "a_certification": "certification_id",
    "migration_reconciliation": "reconciliation_id",
    "review_signoff": "review_id",
    "dry_run_manifest": "dry_run_id",
    "issue_event": "issue_event_id",
    "vocabulary_entry": "vocab_entry_id",
}
SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS event_log (
    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id TEXT NOT NULL UNIQUE,
    record_type TEXT NOT NULL,
    record_id TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    previous_event_hash TEXT NOT NULL,
    event_hash TEXT NOT NULL UNIQUE,
    UNIQUE(record_id)
);
CREATE TRIGGER IF NOT EXISTS event_log_no_update
BEFORE UPDATE ON event_log
BEGIN SELECT RAISE(ABORT, 'append-only event log: UPDATE prohibited'); END;
CREATE TRIGGER IF NOT EXISTS event_log_no_delete
BEFORE DELETE ON event_log
BEGIN SELECT RAISE(ABORT, 'append-only event log: DELETE prohibited'); END;
"""

class AppendOnlyStoreError(ValueError):
    pass


def _hash_event(sequence: int, record_type: str, record_id: str,
                payload: dict[str, Any], previous_hash: str) -> str:
    envelope = {
        "sequence": sequence,
        "record_type": record_type,
        "record_id": record_id,
        "payload": payload,
        "previous_event_hash": previous_hash,
    }
    return hashlib.sha256(canonical_json_bytes(envelope)).hexdigest()


class AppendOnlySQLiteStore:
    """Small, transactional event store used only to test persistence contracts."""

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

    def append(self, record: dict[str, Any]) -> dict[str, Any]:
        return self.append_batch([record])[0]

    def append_batch(
        self,
        records: Iterable[dict[str, Any]],
        *,
        transaction_guard: Callable[[sqlite3.Connection], None] | None = None,
        transaction_audit: Callable[[sqlite3.Connection, list[dict[str, Any]]], None] | None = None,
    ) -> list[dict[str, Any]]:
        batch = list(records)
        if not batch:
            return []
        prepared = []
        batch_ids: set[str] = set()
        for index, record in enumerate(batch):
            if not isinstance(record, dict):
                raise AppendOnlyStoreError(f"record {index} must be an object")
            record_type = record.get("record_type")
            if not isinstance(record_type, str) or not record_type:
                raise AppendOnlyStoreError(f"record {index} has no record_type")
            id_field = RECORD_ID_FIELDS.get(record_type)
            if not id_field:
                raise AppendOnlyStoreError(f"unsupported record_type: {record_type}")
            record_id = record.get(id_field)
            if not isinstance(record_id, str) or not record_id:
                raise AppendOnlyStoreError(f"{record_type} record has no {id_field}")
            if record_type in MEASURE_ISOLATED_OPERATION_TYPES:
                forbidden_paths = _forbidden_measure_paths(record)
                if forbidden_paths:
                    raise AppendOnlyStoreError(
                        f"{record_type} operation cannot set protected D/A/P fields: "
                        + ", ".join(forbidden_paths)
                    )
            if record_id in batch_ids:
                raise AppendOnlyStoreError(f"duplicate record ID in one batch: {record_id}")
            batch_ids.add(record_id)
            prepared.append((record_type, record_id, record))

        emitted = []
        try:
            self.connection.execute("BEGIN IMMEDIATE")
            if transaction_guard is not None:
                transaction_guard(self.connection)
            last = self.connection.execute(
                "SELECT sequence, event_hash FROM event_log ORDER BY sequence DESC LIMIT 1"
            ).fetchone()
            sequence = int(last[0]) + 1 if last else 1
            previous_hash = str(last[1]) if last else ZERO_HASH
            for record_type, record_id, payload in prepared:
                payload_json = canonical_json_bytes(payload).decode("utf-8")
                existing = self.connection.execute(
                    """SELECT sequence, event_id, record_type, payload_json,
                              previous_event_hash, event_hash
                       FROM event_log WHERE record_id=?""",
                    (record_id,),
                ).fetchone()
                if existing is not None:
                    old_sequence, old_event_id, old_type, old_payload, old_previous, old_hash = existing
                    if old_type != record_type or old_payload != payload_json:
                        raise AppendOnlyStoreError(
                            f"idempotency conflict for {record_type}:{record_id}; "
                            "an existing record ID cannot be rebound to different content"
                        )
                    emitted.append({
                        "sequence": old_sequence, "event_id": old_event_id,
                        "record_type": old_type, "record_id": record_id,
                        "previous_event_hash": old_previous, "event_hash": old_hash,
                        "idempotent_replay": True,
                    })
                    continue

                event_hash = _hash_event(sequence, record_type, record_id, payload, previous_hash)
                event_id = f"evt_{event_hash}"
                self.connection.execute(
                    """INSERT INTO event_log
                       (sequence, event_id, record_type, record_id, payload_json,
                        previous_event_hash, event_hash)
                       VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (sequence, event_id, record_type, record_id, payload_json,
                     previous_hash, event_hash),
                )
                emitted.append({
                    "sequence": sequence, "event_id": event_id,
                    "record_type": record_type, "record_id": record_id,
                    "previous_event_hash": previous_hash, "event_hash": event_hash,
                    "idempotent_replay": False,
                })
                sequence += 1
                previous_hash = event_hash
            if transaction_audit is not None:
                transaction_audit(self.connection, emitted)
            self.connection.execute("COMMIT")
            return emitted
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def verify_chain(self) -> dict[str, Any]:
        rows = self.connection.execute(
            """SELECT sequence, event_id, record_type, record_id, payload_json,
                      previous_event_hash, event_hash
               FROM event_log ORDER BY sequence"""
        ).fetchall()
        expected_sequence, previous_hash, errors = 1, ZERO_HASH, []
        for row in rows:
            sequence, event_id, record_type, record_id, payload_json, prior, stored = row
            try:
                payload = json.loads(payload_json)
                actual = _hash_event(sequence, record_type, record_id, payload, previous_hash)
            except Exception as exc:
                errors.append(f"sequence {sequence}: invalid payload/hash input: {exc}")
                continue
            if sequence != expected_sequence:
                errors.append(f"sequence gap: expected {expected_sequence}, got {sequence}")
            if prior != previous_hash:
                errors.append(f"sequence {sequence}: previous hash mismatch")
            if stored != actual:
                errors.append(f"sequence {sequence}: event hash mismatch")
            if event_id != f"evt_{stored}":
                errors.append(f"sequence {sequence}: event ID mismatch")
            previous_hash = stored
            expected_sequence += 1
        return {
            "valid": not errors,
            "event_count": len(rows),
            "head_hash": previous_hash if rows else ZERO_HASH,
            "errors": errors,
        }

    def replay(self) -> dict[str, Any]:
        integrity = self.verify_chain()
        if not integrity["valid"]:
            raise AppendOnlyStoreError("cannot replay invalid event chain: " + "; ".join(integrity["errors"]))
        records = {}
        for record_type, record_id, payload_json in self.connection.execute(
            "SELECT record_type, record_id, payload_json FROM event_log ORDER BY sequence"
        ):
            key = (record_type, record_id)
            if key in records:
                raise AppendOnlyStoreError(f"duplicate replay identity: {record_type}:{record_id}")
            records[key] = json.loads(payload_json)
        ordered = [
            {"record_type": kind, "record_id": rid, "payload": payload}
            for (kind, rid), payload in sorted(records.items())
        ]
        digest = hashlib.sha256(canonical_json_bytes(ordered)).hexdigest()
        return {
            "record_count": len(ordered),
            "records": ordered,
            "snapshot_sha256": digest,
            "event_chain_head": integrity["head_hash"],
        }

    def event_count(self) -> int:
        return int(self.connection.execute("SELECT COUNT(*) FROM event_log").fetchone()[0])
