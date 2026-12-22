#!/usr/bin/env python3
"""Execute the bounded synthetic Decision 158/159 canonical-digest fixtures."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.p1_v2_digest import (
    DigestProfileError,
    PROFILE_ID,
    assert_safe_integer_paths,
    canonical_json_bytes,
    compute_record_digest,
    digest_canonical_bytes,
    source_bytes_sha256,
    strict_json_loads,
)

def _evaluate(fixture: dict[str, Any]) -> dict[str, Any]:
    fixture_id = fixture.get("id", "UNIDENTIFIED")
    operation = fixture.get("operation")
    actual_override = None
    try:
        if operation == "canonicalize_equal":
            left, right = fixture["test_records"]
            left_bytes, right_bytes = canonical_json_bytes(_without_digest(left)), canonical_json_bytes(_without_digest(right))
            left_digest = compute_record_digest(left)
            right_digest = compute_record_digest(right)
            passed = left_bytes == right_bytes and left_digest == right_digest
            passed = passed and left_bytes.decode("utf-8") == fixture["expected_canonical"]
            passed = passed and left_digest == fixture["expected_digest"]
        elif operation == "unicode_distinct":
            records = fixture["test_records"]
            canonical = [canonical_json_bytes(_without_digest(item)).decode("utf-8") for item in records]
            digests = [compute_record_digest(item) for item in records]
            passed = canonical == fixture["expected_canonical"] and digests == fixture["expected_digests"]
            passed = passed and canonical[0] != canonical[1] and digests[0] != digests[1]
        elif operation == "canonical_expected":
            record = fixture["record"]
            canonical = canonical_json_bytes(_without_digest(record)).decode("utf-8")
            digest = compute_record_digest(record, fixture.get("integer_semantic_paths", []))
            passed = canonical == fixture["expected_canonical"] and digest == fixture["expected_digest"]
        elif operation == "strict_parse_rejects_duplicate":
            try:
                strict_json_loads(fixture["raw_json"])
            except DigestProfileError:
                passed = True
            else:
                passed = False
            actual_override = "REJECT" if passed else "FAIL"
        elif operation == "canonical_distinct":
            records = fixture["test_records"]
            canonical = [canonical_json_bytes(_without_digest(item)).decode("utf-8") for item in records]
            digests = [compute_record_digest(item) for item in records]
            passed = canonical == fixture["expected_canonical"] and digests == fixture["expected_digests"]
            passed = passed and canonical[0] != canonical[1] and digests[0] != digests[1]
        elif operation == "digest_exclusion_equal":
            records = fixture["test_records"]
            digests = [compute_record_digest(item) for item in records]
            passed = digests[0] == digests[1] == fixture["expected_digest"]
        elif operation == "domain_separation":
            canonical = fixture["canonical_payload"].encode("utf-8")
            digests = [digest_canonical_bytes(record_type, canonical) for record_type in fixture["record_types"]]
            passed = digests == fixture["expected_digests"] and digests[0] != digests[1]
        elif operation == "safe_integer_reject":
            try:
                assert_safe_integer_paths(fixture["value"], fixture["integer_semantic_paths"])
            except DigestProfileError:
                passed = True
            else:
                passed = False
            actual_override = "REJECT" if passed else "FAIL"
        elif operation == "source_bytes_separate":
            raw_values = [value.encode("utf-8") for value in fixture["source_bytes"]]
            source_digests = [source_bytes_sha256(value) for value in raw_values]
            record_digest = compute_record_digest(fixture["record"])
            passed = source_digests == fixture["expected_source_digests"]
            passed = passed and source_digests[0] != source_digests[1]
            passed = passed and record_digest == fixture["expected_record_digest"]
        else:
            raise DigestProfileError(f"Unknown fixture operation: {operation!r}")
        actual = actual_override or ("PASS" if passed else "FAIL")
        detail = "Expected canonicalization/digest behavior observed." if passed else "Observed result differs from the pinned expected vector."
    except DigestProfileError as exc:
        actual, detail = "REJECT", str(exc)
    except (KeyError, TypeError, ValueError, IndexError) as exc:
        actual, detail = "FAIL", f"Malformed fixture or unexpected evaluation error: {exc}"
    return {
        "fixture_id": fixture_id,
        "expected": fixture.get("expected"),
        "actual": actual,
        "matched": actual == fixture.get("expected"),
        "detail": detail,
    }


def _without_digest(record: dict[str, Any]) -> dict[str, Any]:
    digest_names = {
        "issue_event": "event_hash",
        "vocabulary_release_manifest": "content_hash",
        "validation_run_report": "result_digest",
    }
    result = dict(record)
    digest_name = digest_names.get(record.get("record_type"))
    if digest_name:
        result.pop(digest_name, None)
    return result


def run(fixture_path: Path) -> tuple[dict[str, Any], int]:
    pack = strict_json_loads(fixture_path.read_bytes())
    fixtures = pack.get("fixtures", [])
    results = [_evaluate(item) for item in fixtures if isinstance(item, dict)]
    mismatches = [item for item in results if not item["matched"]]
    summary = {
        "runner": "p1-v2-canonical-json-digest-fixture-check",
        "runner_version": "0.1.0",
        "profile": PROFILE_ID,
        "fixture_pack": fixture_path.name,
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "outcome_counts": {
            outcome: sum(1 for item in results if item["actual"] == outcome)
            for outcome in ("PASS", "REJECT", "FAIL")
        },
        "mismatches": mismatches,
        "results": results,
        "source_byte_hashing_separate": True,
        "production_manifest_verification": "NOT_RUN",
    }
    return summary, 1 if mismatches else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "fixture",
        nargs="?",
        type=Path,
        default=Path("fatality-ledger/fixtures/v2-evidence-model/canonical-json-digest-profile-fixtures-v0.1.0-proposed.json"),
    )
    args = parser.parse_args()
    summary, code = run(args.fixture)
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
