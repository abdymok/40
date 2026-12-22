#!/usr/bin/env python3
"""Inventory the 70 migration acceptance specifications without executing them."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PACK_SPECS = [
    ("fatality-ledger/fixtures/v2-evidence-model/legacy-mapping-cardinality-transformation-fixtures-v0.1.0-proposed.json",
     "legacy-mapping-cardinality-and-transformation-acceptance", ("MAPC",)),
    ("fatality-ledger/fixtures/v2-evidence-model/authorization-validity-revocation-audit-fixtures-v0.1.0-proposed.json",
     "authorization-validity-revocation-audit", ("AVRA",)),
    ("fatality-ledger/fixtures/v2-evidence-model/atomic-publication-transaction-recovery-fixtures-v0.1.0-proposed.json",
     "atomic-publication-transaction-recovery", ("PATR",)),
    ("fatality-ledger/fixtures/v2-evidence-model/publication-release-controls-fixtures-v0.1.0-proposed.json",
     "checkpoint-publication-release-controls", ("PRLC",)),
    ("fatality-ledger/fixtures/v2-evidence-model/incident-attribution-fixtures-v0.1.0-proposed.json",
     "P1-V2-INCIDENT-ATTRIBUTION-CLAIM-CONTRACT", ("IATR",)),
    ("fatality-ledger/fixtures/v2-evidence-model/public-minimum-transition-identity-fixtures-v0.1.0-proposed.json",
     "P1-V2-PUBLIC-MINIMUM-TRANSITION-IDENTITY-ORDERING-IDEMPOTENCY", ("PTIO",)),
    ("fatality-ledger/fixtures/v2-evidence-model/reassessment-A-certification-fixtures-v0.1.0-proposed.json",
     "reassessment-and-A-certification-acceptance", ("REAS", "ACER")),
]
ID_RE = re.compile(r"^([A-Z0-9]+)-([0-9]{3})$")


def validate_pack_set(pack_docs: list[tuple[str, dict[str, Any]]]) -> dict[str, Any]:
    issues: list[dict[str, str]] = []

    def add(code: str, path: str, message: str) -> None:
        issues.append({"code": code, "path": path, "message": message})

    if len(pack_docs) != len(PACK_SPECS):
        add("MAI-001", "/", f"expected exactly {len(PACK_SPECS)} acceptance packs; got {len(pack_docs)}")

    seen_paths: set[str] = set()
    seen_ids: set[str] = set()
    outcomes = {"PASS": 0, "REJECT": 0}
    total = 0
    pack_summaries = []

    expected_by_path = {path: (name, prefixes) for path, name, prefixes in PACK_SPECS}
    for path, pack in pack_docs:
        if path in seen_paths:
            add("MAI-002", path, "acceptance pack path is duplicated")
        seen_paths.add(path)
        expected = expected_by_path.get(path)
        if expected is None:
            add("MAI-003", path, "unexpected acceptance pack path")
            expected_name, prefixes = None, ()
        else:
            expected_name, prefixes = expected
        if not isinstance(pack, dict):
            add("MAI-004", path, "acceptance pack must be a JSON object")
            continue
        if pack.get("fixture_pack") != expected_name:
            add("MAI-005", path, f"fixture_pack must equal {expected_name!r}")
        if pack.get("execution_status") != "NOT_RUN":
            add("MAI-006", path, "scenario pack must remain explicitly NOT_RUN")
        fixtures = pack.get("fixtures")
        if not isinstance(fixtures, list):
            add("MAI-007", path, "fixtures must be an array")
            fixtures = []
        if len(fixtures) != 10:
            add("MAI-008", path, f"each acceptance pack must contain exactly 10 scenarios; got {len(fixtures)}")

        pack_ids = []
        for index, fixture in enumerate(fixtures):
            base = f"{path}#/fixtures/{index}"
            if not isinstance(fixture, dict):
                add("MAI-009", base, "scenario must be an object")
                continue
            scenario_id = fixture.get("fixture_id") or fixture.get("id")
            if not isinstance(scenario_id, str) or not scenario_id:
                add("MAI-010", base, "scenario ID is required")
                continue
            if scenario_id in seen_ids:
                add("MAI-011", base, f"duplicate scenario ID: {scenario_id}")
            seen_ids.add(scenario_id)
            pack_ids.append(scenario_id)
            match = ID_RE.fullmatch(scenario_id)
            if not match or match.group(1) not in prefixes:
                add("MAI-012", base, f"scenario ID must use one of the pack prefixes {prefixes}")
            outcome = fixture.get("expected_outcome", fixture.get("expected"))
            if outcome not in {"PASS", "REJECT"}:
                add("MAI-013", base, "expected outcome must be PASS or REJECT")
            else:
                outcomes[outcome] += 1
            criterion = fixture.get("acceptance_criterion") or fixture.get("description")
            if not isinstance(criterion, str) or not criterion.strip():
                add("MAI-014", base, "scenario acceptance criterion/description is required")
            for forbidden in ("actual_outcome", "execution_result", "executed_at", "run_result"):
                if forbidden in fixture:
                    add("MAI-015", base + "/" + forbidden, "inventory must not claim an execution result")
            if "records" in fixture or "record_payload" in fixture:
                add("MAI-016", base, "scenario-only acceptance specification must not masquerade as an executed record-bearing fixture")
        total += len(fixtures)
        pack_summaries.append({
            "path": path,
            "fixture_pack": pack.get("fixture_pack"),
            "scenario_count": len(fixtures),
            "execution_status": pack.get("execution_status"),
            "scenario_ids": pack_ids,
        })

    expected_paths = {path for path, _, _ in PACK_SPECS}
    if seen_paths != expected_paths:
        add("MAI-017", "/", f"pack path set mismatch; missing={sorted(expected_paths-seen_paths)}, extra={sorted(seen_paths-expected_paths)}")

    if total != 70:
        add("MAI-018", "/", f"expected 70 scenario specifications; got {total}")
    if len(seen_ids) != 70:
        add("MAI-019", "/", f"expected 70 unique scenario IDs; got {len(seen_ids)}")
    if outcomes != {"PASS": 37, "REJECT": 33}:
        add("MAI-020", "/outcomes", f"expected 37 PASS and 33 REJECT specifications; got {outcomes}")

    failures = issues
    return {
        "runner": "p1-v2-migration-acceptance-inventory",
        "runner_version": "0.1.0-proposed",
        "state": "PASS" if not failures else "FAIL",
        "inventory_only": True,
        "scenario_execution_status": "NOT_RUN",
        "scenarios_executed": 0,
        "scenario_spec_count": total,
        "unique_scenario_id_count": len(seen_ids),
        "expected_outcome_specifications": outcomes,
        "pack_count": len(pack_summaries),
        "packs": pack_summaries,
        "issues": issues,
        "production_data_mutated": False,
        "target_generation_authorized": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    args = parser.parse_args()
    pack_docs = []
    for relative, _, _ in PACK_SPECS:
        path = args.repo_root / relative
        pack_docs.append((relative, json.loads(path.read_text(encoding="utf-8"))))
    result = validate_pack_set(pack_docs)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
