#!/usr/bin/env python3
"""Capture exact raw legacy revision tokens from the mapping plan's pinned source.

This is a read-only provenance artifact. It verifies exact Git blob and byte
SHA-256 pins, then records presence-aware token digests. It never emits v2
target records or changes canonical data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.p1_v2_digest import strict_json_loads
from scripts.p1_v2_raw_token_capture import capture_json_pointers

CAPTURE_FIELDS = (
    "revision_id",
    "old_value",
    "new_value",
    "ledger_effective_at",
    "recorded_at",
    "reason",
    "revision_type",
    "source_ids",
)


class RevisionCaptureError(ValueError):
    pass


def git_blob_sha1(raw: bytes) -> str:
    header = f"blob {len(raw)}\0".encode("ascii")
    return hashlib.sha1(header + raw).hexdigest()


def build_capture_report(raw_source_bytes: bytes, source_pin: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(source_pin, dict):
        raise RevisionCaptureError("source_pin must be an object")
    commit = source_pin.get("commit")
    path = source_pin.get("path")
    expected_blob = source_pin.get("blob_sha")
    expected_sha256 = source_pin.get("content_sha256")
    if not all(isinstance(x, str) and x.strip() for x in (commit, path, expected_blob, expected_sha256)):
        raise RevisionCaptureError("source pin requires commit, path, blob_sha and content_sha256")

    actual_blob = git_blob_sha1(raw_source_bytes)
    actual_sha256 = hashlib.sha256(raw_source_bytes).hexdigest()
    pin_checks = {
        "git_blob_sha1": {"expected": expected_blob, "actual": actual_blob, "match": actual_blob == expected_blob},
        "byte_sha256": {"expected": expected_sha256, "actual": actual_sha256, "match": actual_sha256 == expected_sha256},
    }
    if not all(item["match"] for item in pin_checks.values()):
        raise RevisionCaptureError("pinned source bytes do not match the mapping-plan source pin")

    incidents = strict_json_loads(raw_source_bytes)
    if not isinstance(incidents, list):
        raise RevisionCaptureError("pinned incident source must be a JSON array")

    requests: list[dict[str, str]] = []
    row_specs: list[dict[str, Any]] = []
    for incident_index, incident in enumerate(incidents):
        if not isinstance(incident, dict):
            raise RevisionCaptureError(f"incident row {incident_index} is not an object")
        incident_id = incident.get("incident_id")
        if not isinstance(incident_id, str) or not incident_id:
            raise RevisionCaptureError(f"incident row {incident_index} has no incident_id")
        revisions = incident.get("revision_history", [])
        if revisions is None:
            revisions = []
        if not isinstance(revisions, list):
            raise RevisionCaptureError(f"incident {incident_id} revision_history is not an array")
        for revision_index, revision in enumerate(revisions):
            if not isinstance(revision, dict):
                raise RevisionCaptureError(f"revision row {incident_id}[{revision_index}] is not an object")
            row_specs.append({
                "incident_id": incident_id,
                "revision_index": revision_index,
                "legacy_revision_id": revision.get("revision_id"),
                "request_start": len(requests),
            })
            for field in CAPTURE_FIELDS:
                requests.append({
                    "pointer": f"/{incident_index}/revision_history/{revision_index}/{field}",
                    "source_record_id": incident_id,
                })

    captures = capture_json_pointers(
        raw_source_bytes,
        requests,
        source_commit=commit,
        source_file_path=path,
    )
    if len(captures) != len(requests):
        raise RevisionCaptureError("capture count does not match requested field count")

    rows = []
    counts = {field: Counter() for field in CAPTURE_FIELDS}
    for row_spec in row_specs:
        start = row_spec["request_start"]
        row_captures = {}
        for offset, field in enumerate(CAPTURE_FIELDS):
            capture = captures[start + offset]
            row_captures[field] = capture
            counts[field][capture["presence_state"]] += 1
        rows.append({
            "incident_id": row_spec["incident_id"],
            "revision_index": row_spec["revision_index"],
            "legacy_revision_id": row_spec["legacy_revision_id"],
            "raw_captures": row_captures,
        })

    field_counts = {
        field: {
            "present": counts[field]["present"],
            "explicit_null": counts[field]["explicit_null"],
            "absent": counts[field]["absent"],
        }
        for field in CAPTURE_FIELDS
    }
    return {
        "report_type": "pinned_legacy_revision_raw_token_capture",
        "report_version": "1.0-proposed",
        "status": "PASS",
        "source_pin": {
            "repository": "abdymok/40",
            "commit": commit,
            "path": path,
            "blob_sha": actual_blob,
            "byte_sha256": actual_sha256,
            "verification": "PASS",
        },
        "incident_count": len(incidents),
        "revision_row_count": len(rows),
        "capture_field_count": len(CAPTURE_FIELDS),
        "capture_count": len(captures),
        "field_presence_counts": field_counts,
        "token_digest_count": sum(1 for item in captures if item["raw_token_sha256"] is not None),
        "rows": rows,
        "mapping_execution": "NOT_RUN",
        "target_v2_records_generated": False,
        "production_data_mutated": False,
        "read_only": True,
    }


def load_pinned_source(plan_path: Path) -> tuple[dict[str, Any], bytes]:
    plan = strict_json_loads(plan_path.read_bytes())
    if not isinstance(plan, dict):
        raise RevisionCaptureError("mapping plan must be a JSON object")
    source_pin = plan.get("source_pin")
    if not isinstance(source_pin, dict):
        raise RevisionCaptureError("mapping plan has no source_pin")
    commit, path = source_pin.get("commit"), source_pin.get("path")
    if not isinstance(commit, str) or not isinstance(path, str):
        raise RevisionCaptureError("source pin commit/path are invalid")
    try:
        raw = subprocess.run(
            ["git", "show", f"{commit}:{path}"],
            cwd=ROOT,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        ).stdout
    except subprocess.CalledProcessError as exc:
        raise RevisionCaptureError(
            f"cannot retrieve exact pinned source {commit}:{path}: "
            + exc.stderr.decode("utf-8", errors="replace")
        ) from exc
    return source_pin, raw


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--plan",
        type=Path,
        default=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"),
    )
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    try:
        source_pin, raw = load_pinned_source(args.plan)
        report = build_capture_report(raw, source_pin)
        expected_counts = {
            "revision_id": {"present": 375, "explicit_null": 0, "absent": 0},
            "old_value": {"present": 85, "explicit_null": 290, "absent": 0},
            "new_value": {"present": 375, "explicit_null": 0, "absent": 0},
            "ledger_effective_at": {"present": 314, "explicit_null": 61, "absent": 0},
            "recorded_at": {"present": 375, "explicit_null": 0, "absent": 0},
            "reason": {"present": 375, "explicit_null": 0, "absent": 0},
            "revision_type": {"present": 57, "explicit_null": 0, "absent": 318},
            "source_ids": {"present": 375, "explicit_null": 0, "absent": 0},
        }
        if report["incident_count"] != 291 or report["revision_row_count"] != 375:
            raise RevisionCaptureError("pinned source population differs from the reconciled 291-incident / 375-revision baseline")
        if report["field_presence_counts"] != expected_counts:
            raise RevisionCaptureError("raw field presence counts differ from the pinned revision census")
    except (RevisionCaptureError, ValueError, OSError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2))
        return 1
    rendered = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "incident_count": report["incident_count"],
        "revision_row_count": report["revision_row_count"],
        "capture_count": report["capture_count"],
        "field_presence_counts": report["field_presence_counts"],
        "source_pin_verification": report["source_pin"]["verification"],
        "output": str(args.json_out) if args.json_out else None,
        "mapping_execution": report["mapping_execution"],
        "target_v2_records_generated": report["target_v2_records_generated"],
        "production_data_mutated": report["production_data_mutated"],
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
