#!/usr/bin/env python3
"""Synthetic D/A/P non-mutation contract checks for identity and claim operations.

This checker compares supplied before/after measure snapshots. It does not
execute production operations or prove production integration non-mutation.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

FIXTURE_PATH = Path(
    "fatality-ledger/fixtures/v2-evidence-model/"
    "dap-nonmutation-operation-fixtures-v0.1.0-proposed.json"
)
ALLOWED_OPERATIONS = {
    "incident_identity_match",
    "incident_identity_merge",
    "incident_identity_split",
    "claim_supersession",
    "claim_reassessment",
    "source_reassessment",
    "source_relationship_reassessment",
}
MEASURES = ("D", "A", "P")
FORBIDDEN_OPERATION_FIELDS = {
    "D", "A", "P", "d_delta", "a_delta", "p_delta",
    "documented_deaths_delta", "additional_deaths_delta", "public_minimum_delta",
}


def _valid_measures(value: Any) -> bool:
    return (
        isinstance(value, dict)
        and set(value) == set(MEASURES)
        and all(type(value[key]) is int and value[key] >= 0 for key in MEASURES)
    )


def evaluate(fixture: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    operation = fixture.get("operation") or {}
    operation_type = operation.get("operation_type")
    if operation_type not in ALLOWED_OPERATIONS:
        issues.append("operation_type is not an approved identity/claim/source operation")
    forbidden = sorted(FORBIDDEN_OPERATION_FIELDS.intersection(operation))
    if forbidden:
        issues.append("operation record directly carries protected measure fields: " + ", ".join(forbidden))

    before = fixture.get("before_measures")
    after = fixture.get("after_measures")
    if not _valid_measures(before):
        issues.append("before_measures must contain non-negative integer D, A and P values")
    if not _valid_measures(after):
        issues.append("after_measures must contain non-negative integer D, A and P values")

    if issues:
        actual = "REJECT"
        changed = []
    else:
        changed = [key for key in MEASURES if before[key] != after[key]]
        if not changed:
            actual = "PASS"
        elif operation.get("separate_adjudication_ref"):
            actual = "BLOCKED"
            issues.append(
                "protected measures changed; separate adjudication reference requires "
                "independent validation and cannot be credited to this operation"
            )
        else:
            actual = "REJECT"
            issues.append(
                "identity/claim/source operation changed protected measures without "
                "a separate explicit adjudication"
            )

    expected = fixture.get("expected_state")
    return {
        "fixture_id": fixture.get("fixture_id") or "UNIDENTIFIED",
        "operation_type": operation_type,
        "expected": expected,
        "actual": actual,
        "matched": actual == expected,
        "changed_measures": changed,
        "issues": issues,
    }


def run(path: Path = FIXTURE_PATH) -> tuple[dict[str, Any], int]:
    pack = json.loads(path.read_text(encoding="utf-8"))
    results = [evaluate(item) for item in pack.get("fixtures", [])]
    counts = dict(sorted(Counter(item["actual"] for item in results).items()))
    summary = {
        "runner": "p1-v2-dap-nonmutation-operation-subset",
        "runner_version": "0.1.0-proposed",
        "scope": "synthetic before/after D/A/P snapshot comparison; production operation integration not executed",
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
        "production_operation_integration_proof": "NOT_RUN",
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
