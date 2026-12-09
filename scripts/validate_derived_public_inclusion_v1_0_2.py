#!/usr/bin/env python3
"""Validate core invariants of the v1.0.2 operational derived register.

Run from repository root:
    python3 scripts/validate_derived_public_inclusion_v1_0_2.py
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.2-2026-12-09.json"
ALLOWED_HISTORICAL = {"included", "excluded", "indeterminate"}
ALLOWED_SCOPE = {
    "civilian", "non_combatant_security_personnel",
    "non_combatant_emergency_personnel", "mixed_non_combatant"
}

def fail(message: str) -> None:
    raise ValueError(message)

def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if data.get("dataset_version") != "1.0.2":
        fail("dataset_version must be 1.0.2")
    incidents = data.get("incidents", [])
    ids = [x.get("incident_id") for x in incidents]
    if len(ids) != len(set(ids)) or not all(ids):
        fail("incident IDs must be present and unique")
    if len(incidents) != 241:
        fail(f"expected 241 carried-forward incidents, found {len(incidents)}")
    if sum(x["final_ledger_toll"]["value"] for x in incidents) != 567:
        fail("final ledger tolls must sum to pinned snapshot total 567")
    if sum(x["documented_deaths"] for x in incidents) != 567:
        fail("carried-forward documented_deaths must sum to 567")
    source_ids, revision_ids = [], []
    for incident in incidents:
        toll = incident["final_ledger_toll"]["value"]
        accepted = incident["accepted_incident_contribution"]
        historical = incident["historical_dashboard_inclusion"]
        if toll != incident["documented_deaths"]:
            fail(f"final ledger toll mismatch: {incident['incident_id']}")
        if accepted["status"] == "accepted":
            if accepted["value"] != toll or accepted["scope_classification"] not in ALLOWED_SCOPE:
                fail(f"invalid accepted contribution: {incident['incident_id']}")
        elif accepted["status"] == "indeterminate":
            if accepted["value"] != 0:
                fail(f"unresolved accepted contribution must not be silently counted: {incident['incident_id']}")
        else:
            fail(f"unknown accepted contribution status: {incident['incident_id']}")
        if historical["status"] not in ALLOWED_HISTORICAL:
            fail(f"invalid historical inclusion status: {incident['incident_id']}")
        amounts = [
            historical["displayed_contribution"],
            historical["accepted_incident_deaths_demonstrably_included"],
            historical["indeterminate_remainder"],
            historical["displayed_excess"],
        ]
        if any(not isinstance(v, int) or v < 0 for v in amounts):
            fail(f"historical inclusion amounts must be non-negative integers: {incident['incident_id']}")
        if historical["accepted_incident_deaths_demonstrably_included"] > toll:
            fail(f"demonstrably included amount exceeds final toll: {incident['incident_id']}")
        if historical["indeterminate_remainder"] > toll:
            fail(f"indeterminate remainder exceeds final toll: {incident['incident_id']}")
        if historical["status"] == "excluded" and historical["accepted_incident_deaths_demonstrably_included"] != 0:
            fail(f"excluded incident cannot have included deaths: {incident['incident_id']}")
        if historical["status"] == "indeterminate" and historical["accepted_incident_deaths_demonstrably_included"] != 0:
            fail(f"indeterminate incident cannot assert included deaths: {incident['incident_id']}")
        for source in incident.get("sources", []):
            source_ids.append(source.get("source_id"))
            url = source.get("url", "")
            parsed = urlparse(url)
            if not source.get("source_id") or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                fail(f"invalid source record in {incident['incident_id']}")
        for revision in incident.get("revision_history", []):
            revision_ids.append(revision.get("revision_id"))
            if not revision.get("revision_id"):
                fail(f"missing revision ID in {incident['incident_id']}")
            if not isinstance(revision.get("new_value"), (int, str)):
                fail(f"invalid revision value in {incident['incident_id']}")
    if len(source_ids) != len(set(source_ids)):
        fail("source IDs must be globally unique")
    if len(revision_ids) != len(set(revision_ids)):
        fail("revision IDs must be globally unique")
    if len(source_ids) != 751:
        fail(f"expected 751 carried-forward source records, found {len(source_ids)}")
    if len(revision_ids) != 318:
        fail(f"expected 318 carried-forward revisions, found {len(revision_ids)}")
    licence = data.get("licence", {})
    if licence.get("short_name") != "CC BY 4.0" or licence.get("url") != "https://creativecommons.org/licenses/by/4.0/":
        fail("licence metadata missing or incorrect")
    if "Stefaniia Byrne" not in data.get("attribution", ""):
        fail("attribution missing")
    if data.get("measures_status") != "legacy_under_review_not_operational":
        fail("legacy aggregate measures must remain explicitly non-operational")
    print("v1.0.2 operational validation passed.")
    print(f"Incidents: {len(incidents)} | ledger deaths: 567 | sources: {len(source_ids)} | revisions: {len(revision_ids)}")
    print("Historical inclusion statuses and measure separation: pass")
    print("Legacy bridge figures excluded from operational totals: pass")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
