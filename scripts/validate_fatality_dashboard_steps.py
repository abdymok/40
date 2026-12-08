#!/usr/bin/env python3
"""Validate arithmetic and continuity in the historical fatality dashboard steps."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

PATH = Path("fatality-reconciliation/checkpoints.csv")
NUMERIC = re.compile(r"(-?[0-9][0-9,]*)")

def number(value: str):
    match = NUMERIC.search(value or "")
    return int(match.group(1).replace(",", "")) if match else None

def main() -> int:
    with PATH.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    errors = []
    seen_commits = set()
    previous_after = None

    for row in rows:
        step = row["step_id"]
        sha = row["commit_sha"]
        if sha in seen_commits:
            errors.append(f"{step}: duplicate commit SHA {sha}")
        seen_commits.add(sha)

        before = number(row["displayed_before"])
        after = number(row["displayed_after"])
        change = number(row["dashboard_change"])
        distinct = number(row["distinct_new_death_units"])
        remainder_text = row["unmatched_remainder"]

        if row["continuity_status"] == "continuous" and previous_after is not None:
            if before != previous_after:
                errors.append(
                    f"{step}: starts at {before}, previous checkpoint ended at {previous_after}"
                )
        elif row["continuity_status"] not in {
            "baseline", "continuous", "gap_not_yet_audited", "reset"
        }:
            errors.append(f"{step}: unknown continuity_status {row['continuity_status']}")

        if before is not None and after is not None and change is not None:
            if after - before != change:
                errors.append(
                    f"{step}: dashboard_change {change} != displayed_after - displayed_before {after-before}"
                )

        if remainder_text not in ("", "not_applicable") and change is not None and distinct is not None:
            remainder = number(remainder_text)
            if remainder is None or change - distinct != remainder:
                errors.append(
                    f"{step}: unmatched_remainder {remainder_text} != change - distinct_new_death_units ({change-distinct})"
                )

        if after is not None:
            previous_after = after

    if errors:
        print("Fatality dashboard step validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    gaps = sum(row["continuity_status"] == "gap_not_yet_audited" for row in rows)
    print(
        f"Fatality dashboard step validation passed: {len(rows)} rows, "
        f"{len(seen_commits)} unique commits, {gaps} explicitly labelled gaps."
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
