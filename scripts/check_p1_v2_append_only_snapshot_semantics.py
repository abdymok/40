#!/usr/bin/env python3
"""Bounded synthetic snapshot checks for append-only record preservation.

This compares two supplied record-set snapshots. It proves only that the
synthetic after-snapshot retains each prior record unchanged and adds records;
it does not prove persistence-layer immutability or production history integrity.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.check_p1_v2_cross_record_references import PRIMARY_ID_FIELDS
from scripts.p1_v2_digest import canonical_json_bytes

FIXTURE_PATH = Path(
    "fatality-ledger/fixtures/v2-evidence-model/"
    "append-only-history-snapshot-fixtures-v0.1.0-proposed.json"
)


def _index_snapshot(records: Any, label: str) -> tuple[dict[tuple[str, str], bytes], list[str], str | None]:
    issues: list[str] = []
    if not isinstance(records, list):
        return {}, [f"{label} snapshot must be an array"], None

    indexed: dict[tuple[str, str], bytes] = {}
    global_ids: dict[str, str] = {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            issues.append(f"{label} record at index {index} must be an object")
            continue
        record_type = record.get("record_type")
        if not isinstance(record_type, str) or not record_type:
            issues.append(f"{label} record at index {index} has no record_type")
            continue
        id_field = PRIMARY_ID_FIELDS.get(record_type, f"{record_type}_id")
        record_id = record.get(id_field)
        if not isinstance(record_id, str) or not record_id:
            issues.append(f"{label} {record_type} record at index {index} has no {id_field}")
            continue
        key = (record_type, record_id)
        if key in indexed:
            issues.append(f"{label} snapshot contains duplicate {record_type} ID {record_id}")
            continue
        other_type = global_ids.get(record_id)
        if other_type is not None and other_type != record_type:
            issues.append(
                f"{label} snapshot reuses ID {record_id} across {other_type} and {record_type}"
            )
            continue
        global_ids[record_id] = record_type
        try:
            indexed[key] = canonical_json_bytes(record)
        except Exception as exc:
            issues.append(f"{label} record {record_type}:{record_id} is not canonicalizable: {exc}")

    try:
        snapshot_digest = hashlib.sha256(canonical_json_bytes(records)).hexdigest()
    except Exception as exc:
        issues.append(f"{label} snapshot is not canonicalizable: {exc}")
        snapshot_digest = None
    return indexed, issues, snapshot_digest


def evaluate_transition(fixture: dict[str, Any]) -> dict[str, Any]:
    before, before_issues, before_digest = _index_snapshot(
        fixture.get("before_records"), "before"
    )
    after, after_issues, after_digest = _index_snapshot(
        fixture.get("after_records"), "after"
    )
    issues = before_issues + after_issues
    deleted = sorted(f"{kind}:{rid}" for kind, rid in before if (kind, rid) not in after)
    mutated = sorted(
        f"{kind}:{rid}"
        for (kind, rid), prior_bytes in before.items()
        if (kind, rid) in after and after[(kind, rid)] != prior_bytes
    )
    appended = sorted(f"{kind}:{rid}" for kind, rid in after if (kind, rid) not in before)

    if deleted:
        issues.append("prior records were deleted: " + ", ".join(deleted))
    if mutated:
        issues.append("prior records were mutated: " + ", ".join(mutated))

    actual = "REJECT" if issues else "PASS"
    expected = fixture.get("expected_state")
    return {
        "fixture_id": fixture.get("fixture_id") or "UNIDENTIFIED",
        "expected": expected,
        "actual": actual,
        "matched": actual == expected,
        "before_record_count": len(before),
        "after_record_count": len(after),
        "preserved_record_count": sum(
            1 for key, value in before.items() if after.get(key) == value
        ),
        "appended_record_count": len(appended),
        "deleted_records": deleted,
        "mutated_records": mutated,
        "appended_records": appended,
        "before_snapshot_sha256": before_digest,
        "after_snapshot_sha256": after_digest,
        "issues": issues,
    }


def run(path: Path = FIXTURE_PATH) -> tuple[dict[str, Any], int]:
    pack = json.loads(path.read_text(encoding="utf-8"))
    results = [evaluate_transition(item) for item in pack.get("fixtures", [])]
    counts = dict(sorted(Counter(item["actual"] for item in results).items()))
    summary = {
        "runner": "p1-v2-append-only-snapshot-semantic-subset",
        "runner_version": "0.1.0-proposed",
        "scope": "synthetic before/after record-set comparison using RFC 8785 canonical JSON",
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": sum(item["matched"] for item in results),
        "outcome_counts": counts,
        "unexpected_outcomes": [
            {
                "fixture_id": item["fixture_id"],
                "expected": item["expected"],
                "actual": item["actual"],
                "issues": item["issues"],
            }
            for item in results if not item["matched"]
        ],
        "results": results,
        "production_storage_mutation_proof": "NOT_RUN",
        "production_data_mutated": False,
        "read_only": True,
    }
    return summary, 0 if not summary["unexpected_outcomes"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=FIXTURE_PATH)
    args = parser.parse_args()
    result, code = run(args.fixture)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
