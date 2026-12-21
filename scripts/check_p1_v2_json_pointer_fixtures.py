#!/usr/bin/env python3
"""Bounded RFC 6901 JSON Pointer syntax and synthetic-document fixture checker.

This validates the Decision 156 pointer grammar and resolves paths only
against the synthetic documents carried in JPOI fixtures. It does not verify
production source/target pins, evaluate transformation DSLs, or certify
migration. Pointer-specific findings intentionally have no invented stable
error code; the approved catalogue has no pointer-specific code.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


class PointerError(ValueError):
    def __init__(self, rule: str, message: str):
        super().__init__(message)
        self.rule = rule


def decode_token(token: str) -> str:
    decoded: list[str] = []
    index = 0
    while index < len(token):
        char = token[index]
        if char != "~":
            decoded.append(char)
            index += 1
            continue
        if index + 1 >= len(token) or token[index + 1] not in {"0", "1"}:
            raise PointerError("invalid_tilde_escape", "A tilde must be followed by 0 or 1.")
        decoded.append("~" if token[index + 1] == "0" else "/")
        index += 2
    return "".join(decoded)


def resolve_pointer(document: Any, pointer: str) -> Any:
    if not isinstance(pointer, str) or pointer == "":
        raise PointerError("empty_pointer", "The empty root pointer is not a field path.")
    if not pointer.startswith("/"):
        raise PointerError("not_json_pointer", "A field path must be a non-empty RFC 6901 pointer beginning with '/'.")
    raw_tokens = pointer[1:].split("/")
    tokens = [decode_token(token) for token in raw_tokens]
    if any(token == "*" for token in tokens):
        raise PointerError("wildcard_token", "Wildcard pointer tokens are not permitted.")

    current = document
    for token in tokens:
        if isinstance(current, dict):
            if token not in current:
                raise PointerError("unresolved_target", f"Object property {token!r} does not exist.")
            current = current[token]
        elif isinstance(current, list):
            if token == "-":
                raise PointerError("append_token", "The '-' append token is not permitted.")
            if not re.fullmatch(r"(?:0|[1-9][0-9]*)", token):
                rule = "array_index_leading_zero" if re.fullmatch(r"0[0-9]+", token) else "array_index_invalid"
                raise PointerError(rule, f"Array index {token!r} is not an exact non-negative decimal index.")
            array_index = int(token)
            if array_index >= len(current):
                raise PointerError("unresolved_target", f"Array index {array_index} is outside the available range.")
            current = current[array_index]
        else:
            raise PointerError("unresolved_target", "The pointer attempts to traverse a scalar value.")
    return current


def evaluate_pointer_case(fixture: dict[str, Any]) -> dict[str, Any]:
    fixture_id = fixture.get("fixture_id", "UNIDENTIFIED")
    document = fixture.get("document")
    pointers = fixture.get("pointers")
    if not isinstance(pointers, list):
        pointers = [fixture.get("pointer")]
    outcomes = []
    for pointer in pointers:
        try:
            value = resolve_pointer(document, pointer)
            expected_value = fixture.get("expected_value")
            if expected_value is not None and value != expected_value:
                raise PointerError("resolved_value_mismatch", "The pointer resolved, but not to the expected synthetic value.")
            outcomes.append({
                "pointer": pointer,
                "status": "PASS",
                "resolved_value": value,
                "rule": None,
                "message": None,
            })
        except PointerError as exc:
            outcomes.append({
                "pointer": pointer,
                "status": "REJECT",
                "resolved_value": None,
                "rule": exc.rule,
                "message": str(exc),
            })
    actual = "PASS" if outcomes and all(x["status"] == "PASS" for x in outcomes) else "REJECT"
    return {
        "fixture_id": fixture_id,
        "expected": fixture.get("expected_outcome"),
        "actual": actual,
        "matched": actual == fixture.get("expected_outcome"),
        "pointer_results": outcomes,
    }


def run(fixture_path: Path) -> tuple[dict[str, Any], int]:
    pack = json.loads(fixture_path.read_text(encoding="utf-8"))
    fixtures = pack.get("fixtures", [])
    results = [evaluate_pointer_case(f) for f in fixtures if isinstance(f, dict)]
    mismatches = [r for r in results if not r["matched"]]
    summary = {
        "runner": "p1-v2-json-pointer-fixture-check",
        "runner_version": "0.1.0-proposed",
        "fixture_pack": fixture_path.name,
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "mismatches": mismatches,
        "results": results,
        "production_source_target_pin_resolution": "NOT_RUN",
        "mapping_transformation_execution": "NOT_RUN",
        "migration_certification": "NOT_RUN",
        "fixture_pack_execution_status_mutated": False,
        "read_only": True,
        "stable_error_code_assigned": False,
    }
    return summary, 1 if mismatches else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fixture",
        type=Path,
        default=Path("fatality-ledger/fixtures/v2-evidence-model/json-pointer-mapping-path-fixtures-v0.1.0-proposed.json"),
    )
    args = parser.parse_args()
    summary, exit_code = run(args.fixture)
    json.dump(summary, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
