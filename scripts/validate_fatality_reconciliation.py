#!/usr/bin/env python3
"""Validate the historical fatality reconciliation draft's internal arithmetic."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINTS = ROOT / "fatality-reconciliation" / "checkpoints.csv"
ALLOCATIONS = ROOT / "fatality-reconciliation" / "incident-allocations.csv"


def number(value: str) -> int | None:
    value = (value or "").strip().replace(",", "")
    if not value:
        return None
    match = re.search(r"-?\d+", value)
    return int(match.group()) if match else None


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    errors: list[str] = []
    checkpoints = read(CHECKPOINTS)
    allocations = read(ALLOCATIONS)

    seen_commits: dict[str, str] = {}
    october = [r for r in checkpoints if r["checkpoint_date"].startswith("2026-10-")]
    for row in october:
        sha = row["commit_sha"].strip()
        if sha:
            if sha in seen_commits:
                errors.append(
                    f"duplicate commit {sha}: {seen_commits[sha]} and {row['checkpoint_id']}"
                )
            seen_commits[sha] = row["checkpoint_id"]

    # The checkpoint file is ordered chronologically and preserves explicit
    # breaks as pending/indeterminate rows. Never silently repair a broken chain.
    for previous, current in zip(october, october[1:]):
        prior_after = number(previous["public_figure_after"])
        current_before = number(current["public_figure_before"])
        if prior_after is None or current_before is None:
            continue
        if prior_after != current_before:
            errors.append(
                f"continuity break {previous['checkpoint_id']} -> "
                f"{current['checkpoint_id']}: {prior_after} != {current_before}"
            )

    for row in allocations:
        proposed = number(row.get("proposed_public_inclusion", ""))
        allocated = number(row.get("ledger_toll_for_allocation", ""))
        if proposed is not None and allocated is not None and proposed > allocated:
            errors.append(
                f"inclusion exceeds allocation toll: {row['allocation_id']} "
                f"({proposed} > {allocated})"
            )

    # Split rows must not repeat a whole-incident public toll.
    slices: dict[str, list[dict[str, str]]] = {}
    for row in allocations:
        if row["record_type"] == "incident_slice" and row["incident_id"]:
            slices.setdefault(row["incident_id"], []).append(row)
    for incident_id, rows in slices.items():
        values = [
            r["public_toll_shown"].strip()
            for r in rows if r.get("public_toll_shown", "").strip()
        ]
        if len(values) > 1:
            errors.append(
                f"whole-incident public toll repeated across split rows: {incident_id}"
            )

    if errors:
        print("Fatality reconciliation validation FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Fatality reconciliation structural validation passed: "
        f"{len(october)} October checkpoints, {len(allocations)} allocation rows, "
        f"{len(seen_commits)} unique linked commits."
    )
    print("Signed negative remainders and indeterminate statuses are permitted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
