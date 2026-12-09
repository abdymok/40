#!/usr/bin/env python3
"""Independently validate the derived public-inclusion JSON against its pinned ledger.

Run from the repository root:
    python3 scripts/validate_derived_public_inclusion.py

The validator does not generate or modify the JSON. It recalculates the principal
counts, checks revision typing and adjudicated cases, and compares every incident
ID and final toll with the immutable ledger commit recorded in the dataset.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.1-2026-12-09.json"
PINNED_COMMIT = "68855837c35f465ff0401ca0467486eb43a3c81a"
PINNED_PATH = "fatality-ledger/incidents.json"
KHARKIV_ID = "UA-KHA-KHARKIV-2026-10-16-MARKET-STRIKE"
IZIUM_ID = "UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE"


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def git_show(revision: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "show", f"{revision}:{path}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        raise ValidationError(
            f"Cannot read pinned source {revision}:{path}. "
            "Run this script in a full repository clone containing the pinned commit. "
            + result.stderr.decode("utf-8", errors="replace").strip()
        )
    return result.stdout


def git_blob_sha(content: bytes) -> str:
    header = f"blob {len(content)}".encode("ascii") + bytes([0])
    return hashlib.sha1(header + content).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=DEFAULT_DATA, help="JSON file to validate")
    args = parser.parse_args()

    data_path = args.file if args.file.is_absolute() else ROOT / args.file
    data = json.loads(data_path.read_text(encoding="utf-8"))

    require(data.get("dataset_version") == "1.0.1", "dataset_version must be 1.0.1")
    require(data.get("source_snapshot", {}).get("commit_sha") == PINNED_COMMIT,
            "source snapshot commit does not match the pinned ledger commit")
    require(data.get("licence", {}).get("short_name") == "CC BY 4.0",
            "missing CC BY 4.0 licence metadata")
    require(data.get("licence", {}).get("url") == "https://creativecommons.org/licenses/by/4.0/",
            "incorrect licence URL")
    require("Stefaniia Byrne" in data.get("attribution", ""),
            "missing compiler attribution")

    incidents = data.get("incidents", [])
    incident_ids = [x.get("incident_id") for x in incidents]
    require(len(incidents) == 241, f"expected 241 incidents, found {len(incidents)}")
    require(len(set(incident_ids)) == len(incident_ids), "duplicate or missing incident IDs")
    require(sum(x.get("documented_deaths", 0) for x in incidents) == 567,
            "pinned documented-death total is not 567")

    sources = [s for incident in incidents for s in incident.get("sources", [])]
    source_ids = [s.get("source_id") for s in sources]
    require(len(sources) == 751, f"expected 751 source records, found {len(sources)}")
    require(len(set(source_ids)) == len(source_ids), "duplicate source IDs")
    bad_urls = [
        s.get("source_id", "(unknown)")
        for s in sources
        if not isinstance(s.get("url"), str)
        or urlparse(s["url"]).scheme not in ("http", "https")
        or not urlparse(s["url"]).netloc
    ]
    require(not bad_urls, "invalid source URLs: " + ", ".join(bad_urls[:10]))

    revisions = [r for incident in incidents for r in incident.get("revision_history", [])]
    require(len(revisions) == 318, f"expected 318 revisions, found {len(revisions)}")
    revision_ids = [r.get("revision_id") for r in revisions]
    require(len(set(revision_ids)) == len(revision_ids), "duplicate revision IDs")
    type_counts = {}
    for revision in revisions:
        kind = revision.get("revision_type")
        type_counts[kind] = type_counts.get(kind, 0) + 1
        if kind == "initial_death_count":
            require(revision.get("old_value") is None and isinstance(revision.get("new_value"), int),
                    f"invalid initial death-count revision: {revision.get('revision_id')}")
        elif kind == "death_count":
            require(isinstance(revision.get("old_value"), int) and isinstance(revision.get("new_value"), int),
                    f"non-numeric death-count revision: {revision.get('revision_id')}")
        elif kind == "event_date":
            require(isinstance(revision.get("old_value"), str) and isinstance(revision.get("new_value"), str),
                    f"non-string event-date revision: {revision.get('revision_id')}")
            require(revision.get("ledger_effective_at") is None,
                    f"event-date correction must not enter death-count rollup: {revision.get('revision_id')}")
        else:
            raise ValidationError(f"missing or unknown revision_type on {revision.get('revision_id')}")
    require(type_counts == {
        "initial_death_count": 241,
        "death_count": 69,
        "event_date": 8,
    }, f"unexpected revision type counts: {type_counts}")

    dated = [r for r in revisions if r.get("ledger_effective_at") is not None]
    require(len(dated) == 259, f"expected 259 dated revisions, found {len(dated)}")
    require(all((r.get("old_value") is None or isinstance(r.get("old_value"), int)) and isinstance(r.get("new_value"), int) for r in dated),
            "a dated revision contains a non-numeric value")
    raw_delta = sum(r["new_value"] - (r["old_value"] or 0) for r in dated)
    require(raw_delta == 472, f"raw dated revision delta should be 472, found {raw_delta}")

    corrected = sum(
        x.get("derived_public_minimum", {}).get("scope_adjusted_public_minimum_contribution", 0) or 0
        for x in incidents
    )
    proposed = sum(
        x.get("historical_inclusion_assessment", {}).get("proposed_public_inclusion", 0) or 0
        for x in incidents
    )
    shown = sum(
        x.get("historical_inclusion_assessment", {}).get("public_contribution_shown", 0) or 0
        for x in incidents
    )
    ledger_only = sum(
        x.get("historical_inclusion_assessment", {}).get("ledger_only_remainder", 0) or 0
        for x in incidents
    )
    require(corrected == 471, f"corrected eligible contribution should be 471, found {corrected}")
    require(proposed == 513, f"proposed inclusion sum should be 513, found {proposed}")
    require(shown == 522, f"historical contribution-shown sum should be 522, found {shown}")
    require(ledger_only == 10, f"ledger-only remainder sum should be 10, found {ledger_only}")

    by_id = {x["incident_id"]: x for x in incidents}
    market = by_id.get(KHARKIV_ID)
    require(market is not None, "Kharkiv market incident missing")
    require(market["documented_deaths"] == 2, "Kharkiv market final toll must be two")
    require(market["derived_public_minimum"]["scope_adjusted_public_minimum_contribution"] == 2,
            "Kharkiv corrected eligible contribution must be two")
    require(market["historical_inclusion_assessment"]["public_contribution_shown"] == 3,
            "Kharkiv historical public display must remain three")
    require(market["historical_inclusion_assessment"]["public_excess"] == 1,
            "Kharkiv historical overstatement must remain explicit")

    izium = by_id.get(IZIUM_ID)
    require(izium is not None, "Izium incident missing")
    adjudication = izium.get("scope_adjudication", {})
    require(adjudication.get("derived_scope_classification") == "civilian",
            "Izium freight-forwarder civilian adjudication missing")
    require(adjudication.get("pinned_ledger_unchanged") is True,
            "Izium adjudication must not rewrite the pinned ledger")
    require(izium["derived_public_minimum"]["scope_adjusted_public_minimum_contribution"] == 1,
            "Izium must contribute one to corrected eligible scope")
    require(izium["historical_inclusion_assessment"]["public_contribution_shown"] == 0,
            "Izium contemporaneous dashboard contribution must remain zero")

    bridge = data.get("public_minimum_bridge_comparison", {})
    require(bridge.get("reported_total_through_dec_7") == 517, "historical Dec. 7 total must remain 517")
    require(bridge.get("scope_adjusted_incident_contribution") == 471,
            "corrected incident contribution must be 471")
    require(bridge.get("scope_adjusted_residual_required_to_preserve_517") == 46,
            "corrected residual must be 46")
    require(517 - corrected == 46, "corrected residual arithmetic does not reconcile")

    allocations = data.get("allocation_records", [])
    allocation_ids = [x.get("allocation_id") for x in allocations]
    require(len(allocations) == 138 and len(set(allocation_ids)) == 138,
            "allocation records must contain 138 unique IDs")
    transitions = data.get("dashboard_transitions", [])
    require(len(transitions) == 140, f"expected 140 dashboard transitions, found {len(transitions)}")

    pinned_bytes = git_show(PINNED_COMMIT, PINNED_PATH)
    pinned = json.loads(pinned_bytes.decode("utf-8"))
    pinned_by_id = {x.get("incident_id"): x for x in pinned}
    require(len(pinned_by_id) == 241, "pinned ledger does not contain 241 unique incidents")
    require(git_blob_sha(pinned_bytes) == data["source_artifacts"][0]["blob_sha"],
            "pinned ledger blob SHA does not match dataset source_artifacts")
    require(set(pinned_by_id) == set(by_id), "incident IDs differ from the pinned ledger")
    mismatches = [
        incident_id for incident_id, record in by_id.items()
        if record.get("documented_deaths") != pinned_by_id[incident_id].get("documented_deaths")
    ]
    require(not mismatches, "final toll differs from pinned ledger: " + ", ".join(mismatches[:10]))

    print("Derived public-inclusion validation passed.")
    print(f"Incidents: {len(incidents)} | documented deaths: 567 | sources: {len(sources)}")
    print(f"Revisions: {len(revisions)} | typed: {type_counts} | dated delta: {raw_delta}")
    print(f"Corrected eligible contribution: {corrected} | historical shown: {shown}")
    print(f"Proposed inclusion: {proposed} | ledger-only remainder: {ledger_only}")
    print("Kharkiv historical +3 / corrected 2: pass")
    print("Izium accepted civilian inclusion / historical dashboard 0: pass")
    print("Pinned ledger identity, tolls and blob SHA: pass")
    print("Historical 517 - corrected 471 = unallocated residual 46: pass")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValidationError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
