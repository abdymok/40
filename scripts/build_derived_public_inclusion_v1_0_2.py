#!/usr/bin/env python3
"""Build the v1.0.2 operational register from the frozen v1.0.1 source.

Run from repository root:
    python3 scripts/build_derived_public_inclusion_v1_0_2.py
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.1-2026-12-09.json"
OUTPUT = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.2-2026-12-09.json"
ACCEPTED_SCOPES = {
    "civilian", "non_combatant_security_personnel",
    "non_combatant_emergency_personnel", "mixed_non_combatant",
}

def main() -> int:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    if data.get("dataset_version") != "1.0.1":
        raise ValueError("Builder input must be the frozen v1.0.1 dataset.")

    for incident in data["incidents"]:
        adjudication = incident.get("scope_adjudication", {})
        scope = (
            adjudication.get("derived_scope_classification")
            if adjudication.get("decision_status") == "accepted"
            else incident.get("scope_classification")
        )
        toll = incident["documented_deaths"]
        accepted = scope in ACCEPTED_SCOPES
        old = incident.get("historical_inclusion_assessment", {})
        shown = old.get("public_contribution_shown")
        shown = shown if isinstance(shown, int) and shown >= 0 else 0

        if shown > 0:
            historical_status = "included"
        elif (
            str(old.get("status", "")).startswith("established_exclusion")
            or old.get("status") == "eligible_after_later_scope_adjudication_not_in_contemporaneous_dashboard"
        ):
            historical_status = "excluded"
        else:
            historical_status = "indeterminate"

        demonstrably_included = min(shown, toll)
        incident["final_ledger_toll"] = {
            "value": toll,
            "source": "pinned_fatality_ledger",
            "source_commit": data["source_snapshot"]["commit_sha"],
        }
        incident["accepted_incident_contribution"] = {
            "value": toll if accepted else 0,
            "status": "accepted" if accepted else "indeterminate",
            "scope_classification": scope,
            "basis": (
                "Accepted derived-layer scope adjudication; pinned ledger remains unchanged."
                if adjudication.get("decision_status") == "accepted"
                else "Carried from pinned ledger scope classification."
            ),
            "note": (
                "Current accepted register contribution. This is not a claim about historical dashboard display."
                if accepted
                else "Scope remains unresolved in the pinned ledger and no accepted derived adjudication is recorded."
            ),
        }
        incident["historical_dashboard_inclusion"] = {
            "status": historical_status,
            "displayed_contribution": shown,
            "accepted_incident_deaths_demonstrably_included": demonstrably_included,
            "indeterminate_remainder": (
                toll if historical_status == "indeterminate"
                else max(0, toll - demonstrably_included)
            ),
            "displayed_excess": max(0, shown - toll),
            "evidence_status": old.get("verification", "not_established"),
            "evidence_strength": old.get("evidence_strength", "not_recorded"),
            "checkpoint_step_ids": old.get("checkpoint_step_ids", []),
            "source_assessment_status": old.get("status"),
            "notes": old.get("notes", ""),
        }

    ledger_total = sum(x["final_ledger_toll"]["value"] for x in data["incidents"])
    accepted_total = sum(x["accepted_incident_contribution"]["value"] for x in data["incidents"])
    if len(data["incidents"]) != 241 or ledger_total != 567 or accepted_total != 567:
        raise ValueError(
            f"Unexpected carried-forward totals: incidents={len(data['incidents'])}, "
            f"ledger={ledger_total}, accepted={accepted_total}"
        )

    status_counts = {}
    for incident in data["incidents"]:
        status = incident["historical_dashboard_inclusion"]["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
    indeterminate_remainder = sum(
        x["historical_dashboard_inclusion"]["indeterminate_remainder"]
        for x in data["incidents"]
    )
    displayed_sum = sum(
        x["historical_dashboard_inclusion"]["displayed_contribution"]
        for x in data["incidents"]
    )

    data["dataset_version"] = "1.0.2"
    data["generated_on"] = "2026-12-09"
    data["status"] = "operational_working_version_pending_independent_review"
    data["purpose"] = (
        "Operational incident-level fatality register for ongoing updates through the "
        "2026-12-31 project closure, with separate final ledger toll, currently accepted "
        "incident contribution and historical dashboard inclusion assessments. Historical "
        "dashboard bridge calculations are retained as legacy working analysis and are not "
        "operational totals."
    )
    data["operational_model"] = {
        "version": "1.0.2",
        "intended_use": (
            "Working incident register and structured source for maps, timelines, regional "
            "summaries, searchable views and other illustrations."
        ),
        "as_of": "2026-12-09",
        "measure_separation": {
            "final_ledger_toll": (
                "The documented_deaths value carried from the pinned ledger. It preserves "
                "the source ledger total and does not change when derived scope decisions change."
            ),
            "accepted_incident_contribution": (
                "The currently accepted contribution of this incident to the working register "
                "after applying any accepted derived-layer scope adjudication. It is not a "
                "historical dashboard display."
            ),
            "historical_dashboard_inclusion": (
                "A separate assessment of what dated repository snapshots and supporting "
                "evidence establish was publicly displayed. Status is included, excluded or "
                "indeterminate. Displayed excess and indeterminate remainder remain explicit."
            ),
        },
        "historical_status_vocabulary": ["included", "excluded", "indeterminate"],
        "visualization_guidance": {
            "documented_fatality_map": (
                "Use accepted_incident_contribution.value for the current accepted register "
                "view, and disclose the measure and as-of date."
            ),
            "ledger_reference_map": (
                "Use final_ledger_toll.value when illustrating the pinned ledger exactly."
            ),
            "historical_dashboard_reconstruction": (
                "Use historical_dashboard_inclusion.displayed_contribution and status. Never "
                "substitute the current accepted contribution."
            ),
            "uncertainty": (
                "Show indeterminate records or amounts distinctly. Do not convert indeterminate "
                "to zero or treat it as exclusion."
            ),
        },
        "update_policy": [
            "Append new incident records without changing the pinned source ledger in place.",
            "Add new source records with unique source_id values and explicit supports.",
            "Record every toll change as a revision with old_value, new_value, recorded_at, reason and source_ids.",
            "Update final_ledger_toll only when the pinned ledger source snapshot is deliberately refreshed in a new version.",
            "Keep accepted scope adjudications in the derived layer and preserve the original pinned scope classification.",
            "Do not infer historical dashboard inclusion from revision arithmetic alone.",
            "Preserve indeterminate historical inclusion until snapshot evidence supports a change.",
        ],
        "limitations": [
            "Historical inclusion statuses are a normalized first-pass migration from v1.0.1 assessments, not a fresh incident-by-incident snapshot audit.",
            "Historical bridge totals and residuals in legacy measures remain under review and must not be presented as validated aggregate findings.",
            "This version is a working dataset, not the final December 31 closure release.",
        ],
    }
    data["measures_status"] = "legacy_under_review_not_operational"
    data["legacy_historical_bridge_notice"] = (
        "The measures and public_minimum_bridge_comparison inherited from v1.0.1 are preserved "
        "for audit continuity only. Their 471 and 46 figures are not validated operational "
        "totals and must not be used as headline or visualization totals."
    )
    data["summary"].update({
        "operational_incidents": len(data["incidents"]),
        "operational_final_ledger_deaths": ledger_total,
        "operational_accepted_incident_contribution": accepted_total,
        "historical_inclusion_status_counts": status_counts,
        "historical_indeterminate_death_remainder": indeterminate_remainder,
        "historical_dashboard_displayed_contribution_sum": displayed_sum,
    })
    data.setdefault("revision_notes", []).append({
        "date": "2026-12-09",
        "version": "1.0.2",
        "change": (
            "Added normalized operational measure separation to each incident: final_ledger_toll, "
            "accepted_incident_contribution and historical_dashboard_inclusion. Added explicit "
            "included/excluded/indeterminate status, display-versus-toll separation, visualization "
            "guidance and update policy."
        ),
        "limitation": (
            "The historical status is a first-pass normalization of v1.0.1's existing assessments. "
            "It is not a replacement for the separate snapshot-based bridge audit. Legacy aggregate "
            "bridge measures are retained but marked under review."
        ),
    })

    OUTPUT.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Built {OUTPUT.relative_to(ROOT)}")
    print(
        f"Incidents: {len(data['incidents'])}; ledger deaths: {ledger_total}; "
        f"accepted contribution: {accepted_total}; historical statuses: {status_counts}; "
        f"indeterminate remainder: {indeterminate_remainder}."
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
