#!/usr/bin/env python3
"""Synthetic authorization/revocation and backup/restore wrapper for the SQLite prototype.

This is not a production adapter. It demonstrates atomic authorization checks,
immutable grants/revocations, write audit events, and recovery in an isolated DB.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from scripts.p1_v2_append_only_store_prototype import AppendOnlySQLiteStore, AppendOnlyStoreError
from scripts.p1_v2_digest import canonical_json_bytes

ZERO_HASH = "0" * 64

AUTH_SCHEMA = """
CREATE TABLE IF NOT EXISTS write_authorizations (
    authorization_id TEXT PRIMARY KEY,
    scope TEXT NOT NULL,
    issued_at TEXT NOT NULL,
    expires_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS authorization_events (
    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id TEXT NOT NULL UNIQUE,
    authorization_id TEXT NOT NULL REFERENCES write_authorizations(authorization_id),
    event_type TEXT NOT NULL CHECK(event_type IN ('granted','revoked','batch_appended')),
    scope TEXT NOT NULL,
    occurred_at TEXT NOT NULL,
    details_json TEXT NOT NULL,
    previous_event_hash TEXT NOT NULL,
    event_hash TEXT NOT NULL UNIQUE
);
CREATE TRIGGER IF NOT EXISTS write_authorizations_no_update
BEFORE UPDATE ON write_authorizations
BEGIN SELECT RAISE(ABORT, 'write authorizations are immutable'); END;
CREATE TRIGGER IF NOT EXISTS write_authorizations_no_delete
BEFORE DELETE ON write_authorizations
BEGIN SELECT RAISE(ABORT, 'write authorizations are immutable'); END;
CREATE TRIGGER IF NOT EXISTS authorization_events_no_update
BEFORE UPDATE ON authorization_events
BEGIN SELECT RAISE(ABORT, 'authorization events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS authorization_events_no_delete
BEFORE DELETE ON authorization_events
BEGIN SELECT RAISE(ABORT, 'authorization events are append-only'); END;
"""


class AuthorizationError(AppendOnlyStoreError):
    pass


def _utc(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise AuthorizationError("authorization timestamps must be non-empty ISO-8601 strings")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise AuthorizationError(f"invalid authorization timestamp: {value}") from exc
    if parsed.tzinfo is None:
        raise AuthorizationError("authorization timestamps must include a timezone")
    return parsed.astimezone(timezone.utc)


class AuthorizedAppendOnlySQLiteStore:
    """Append-only store with synthetic scoped grants, revocation and recovery."""

    def __init__(self, path: str | Path):
        self.store = AppendOnlySQLiteStore(path)
        self.connection = self.store.connection
        self.connection.executescript(AUTH_SCHEMA)

    def close(self) -> None:
        self.store.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    def _append_authorization_event(
        self,
        connection: sqlite3.Connection,
        authorization_id: str,
        event_type: str,
        scope: str,
        occurred_at: str,
        details: dict[str, Any],
    ) -> dict[str, Any]:
        last = connection.execute(
            "SELECT sequence,event_hash FROM authorization_events ORDER BY sequence DESC LIMIT 1"
        ).fetchone()
        sequence = int(last[0]) + 1 if last else 1
        previous = str(last[1]) if last else ZERO_HASH
        envelope = {
            "sequence": sequence,
            "authorization_id": authorization_id,
            "event_type": event_type,
            "scope": scope,
            "occurred_at": occurred_at,
            "details": details,
            "previous_event_hash": previous,
        }
        digest = hashlib.sha256(canonical_json_bytes(envelope)).hexdigest()
        event_id = f"auth_evt_{digest}"
        connection.execute(
            """INSERT INTO authorization_events
               (sequence,event_id,authorization_id,event_type,scope,occurred_at,
                details_json,previous_event_hash,event_hash)
               VALUES(?,?,?,?,?,?,?,?,?)""",
            (sequence,event_id,authorization_id,event_type,scope,occurred_at,
             canonical_json_bytes(details).decode("utf-8"),previous,digest),
        )
        return {"sequence": sequence, "event_id": event_id, "event_hash": digest}

    def grant(self, authorization_id: str, scope: str, issued_at: str, expires_at: str) -> None:
        if not authorization_id or not scope:
            raise AuthorizationError("authorization_id and scope are required")
        issued, expires = _utc(issued_at), _utc(expires_at)
        if expires <= issued:
            raise AuthorizationError("authorization expiry must follow issuance")
        self.connection.execute("BEGIN IMMEDIATE")
        try:
            self.connection.execute(
                "INSERT INTO write_authorizations(authorization_id,scope,issued_at,expires_at) VALUES(?,?,?,?)",
                (authorization_id,scope,issued_at,expires_at),
            )
            self._append_authorization_event(
                self.connection,authorization_id,"granted",scope,issued_at,
                {"expires_at":expires_at},
            )
            self.connection.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def revoke(self, authorization_id: str, revoked_at: str, reason: str) -> None:
        if not reason.strip():
            raise AuthorizationError("revocation reason is required")
        revoked_time = _utc(revoked_at)
        self.connection.execute("BEGIN IMMEDIATE")
        try:
            grant = self.connection.execute(
                "SELECT scope,issued_at FROM write_authorizations WHERE authorization_id=?",
                (authorization_id,),
            ).fetchone()
            if grant is None:
                raise AuthorizationError("cannot revoke an unknown authorization")
            if revoked_time < _utc(grant[1]):
                raise AuthorizationError("revocation cannot precede authorization issuance")
            existing = self.connection.execute(
                "SELECT 1 FROM authorization_events WHERE authorization_id=? AND event_type='revoked'",
                (authorization_id,),
            ).fetchone()
            if existing is not None:
                raise AuthorizationError("authorization is already revoked")
            self._append_authorization_event(
                self.connection,authorization_id,"revoked",grant[0],revoked_at,
                {"reason":reason},
            )
            self.connection.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                self.connection.execute("ROLLBACK")
            raise

    def append_batch(
        self,
        records,
        *,
        authorization_id: str,
        scope: str,
        now: str,
    ) -> list[dict[str, Any]]:
        batch = list(records)
        if not batch:
            return []
        now_time = _utc(now)

        def guard(connection: sqlite3.Connection) -> None:
            grant = connection.execute(
                "SELECT scope,issued_at,expires_at FROM write_authorizations WHERE authorization_id=?",
                (authorization_id,),
            ).fetchone()
            if grant is None:
                raise AuthorizationError("write authorization is missing")
            if grant[0] != scope:
                raise AuthorizationError("write authorization scope mismatch")
            if now_time < _utc(grant[1]) or now_time >= _utc(grant[2]):
                raise AuthorizationError("write authorization is not currently valid")
            events = connection.execute(
                "SELECT occurred_at FROM authorization_events WHERE authorization_id=? AND event_type='revoked'",
                (authorization_id,),
            ).fetchall()
            if any(_utc(row[0]) <= now_time for row in events):
                raise AuthorizationError("write authorization has been revoked")

        def audit(connection: sqlite3.Connection, emitted: list[dict[str, Any]]) -> None:
            self._append_authorization_event(
                connection,authorization_id,"batch_appended",scope,now,
                {
                    "record_count":len(emitted),
                    "new_event_ids":[x["event_id"] for x in emitted if not x["idempotent_replay"]],
                    "replayed_event_ids":[x["event_id"] for x in emitted if x["idempotent_replay"]],
                },
            )

        return self.store.append_batch(batch,transaction_guard=guard,transaction_audit=audit)

    def verify_authorization_chain(self) -> dict[str, Any]:
        rows = self.connection.execute(
            """SELECT sequence,event_id,authorization_id,event_type,scope,occurred_at,
                      details_json,previous_event_hash,event_hash
               FROM authorization_events ORDER BY sequence"""
        ).fetchall()
        expected, previous, errors = 1, ZERO_HASH, []
        for row in rows:
            sequence,event_id,auth_id,event_type,scope,occurred_at,details_raw,prior,stored = row
            try:
                details = json.loads(details_raw)
                envelope = {
                    "sequence":sequence,"authorization_id":auth_id,"event_type":event_type,
                    "scope":scope,"occurred_at":occurred_at,"details":details,
                    "previous_event_hash":previous,
                }
                actual = hashlib.sha256(canonical_json_bytes(envelope)).hexdigest()
            except Exception as exc:
                errors.append(f"sequence {sequence}: invalid authorization event: {exc}")
                continue
            if sequence != expected:
                errors.append(f"authorization sequence gap: expected {expected}, got {sequence}")
            if prior != previous:
                errors.append(f"authorization sequence {sequence}: predecessor hash mismatch")
            if stored != actual or event_id != f"auth_evt_{stored}":
                errors.append(f"authorization sequence {sequence}: event digest mismatch")
            expected += 1
            previous = stored
        return {"valid":not errors,"event_count":len(rows),"head_hash":previous,"errors":errors}

    def is_revoked(self, authorization_id: str, now: str) -> bool:
        now_time = _utc(now)
        rows = self.connection.execute(
            "SELECT occurred_at FROM authorization_events WHERE authorization_id=? AND event_type='revoked'",
            (authorization_id,),
        ).fetchall()
        return any(_utc(row[0]) <= now_time for row in rows)

    def backup_to(self, destination: str | Path) -> dict[str, Any]:
        target_path = Path(destination)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target = sqlite3.connect(str(target_path))
        try:
            self.connection.backup(target)
            integrity = target.execute("PRAGMA integrity_check").fetchone()[0]
        finally:
            target.close()
        return {"path":str(target_path),"integrity":str(integrity)}

    def restore_backup(self, backup_path: str | Path, destination: str | Path) -> dict[str, Any]:
        source = sqlite3.connect(str(backup_path))
        target_path = Path(destination)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target = sqlite3.connect(str(target_path))
        try:
            source.backup(target)
            integrity = target.execute("PRAGMA integrity_check").fetchone()[0]
        finally:
            source.close()
            target.close()
        return {"path":str(target_path),"integrity":str(integrity)}

