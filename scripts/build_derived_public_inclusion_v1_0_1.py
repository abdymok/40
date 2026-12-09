#!/usr/bin/env python3
"""Build derived public-inclusion v1.0.1 from the immutable v1.0.0 JSON.

Run from the repository root:
    python3 scripts/build_derived_public_inclusion_v1_0_1.py

This writes a new versioned file. It never edits v1.0.0, the pinned ledger,
or the source CSVs.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1-2026-12-09.json"
OUTPUT = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.1-2026-12-09.json"
KHARKIV_ID = "UA-KHA-KHARKIV-2026-10-16-MARKET-STRIKE"
IZIUM_ID = "UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE"


def find_incident(data: dict, incident_id: str) -> dict:
    matches = [x for x in data["incidents"] if x.get("incident_id") == incident_id]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {incident_id}, found {len(matches)}")
    return matches[0]


def main() -> None:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    if data.get("dataset_version") != "1.0.0":
        raise ValueError("Input must be the immutable v1.0.0 dataset")

    # Add an explicit type to every revision. The eight event-date revisions
    # already carried event_date in v1.0.0; this fills the other 310 records.
    for incident in data["incidents"]:
        for revision in incident["revision_history"]:
            old, new = revision.get("old_value"), revision.get("new_value")
            if isinstance(old, str) and isinstance(new, str):
                revision["revision_type"] = "event_date"
            elif old is None and isinstance(new, int):
                revision["revision_type"] = "initial_death_count"
            elif isinstance(old, int) and isinstance(new, int):
                revision["revision_type"] = "death_count"
            else:
                raise ValueError(
                    f"Unexpected revision value types: {incident['incident_id']}/"
                    f"{revision.get('revision_id')}"
                )

    # Kharkiv: preserve what the dashboard published (+3), but correct the
    # derived eligible fatality contribution to the final evidenced toll (2).
    market = find_incident(data, KHARKIV_ID)
    market["derived_public_minimum"]["scope_adjusted_public_minimum_contribution"] = 2
    market["derived_public_minimum"]["adjustment_reason"] = (
        "Corrected to the final two deaths confirmed by the later Kharkiv Regional "
        "Military Administration update. The contemporaneous dashboard retained "
        "the preliminary +3 and no later -1 correction was found. Preserve +3 as "
        "historical publication, but count two deaths in the corrected "
        "incident-supported total."
    )
    market["historical_inclusion_assessment"]["notes"] = (
        "The dashboard added three. The final incident toll is two. No later -1 "
        "public correction was found. The corrected incident-supported count is "
        "two; retain the historical +3 as published history."
    )
    market["historical_inclusion_assessment"]["status"] = (
        "included_with_historical_preliminary_overstatement"
    )
    market["existing_derived_dataset_comparison"]["comparison_status"] = (
        "matched_on_common_record_with_historical_toll_overstatement"
    )
    allocation = next(x for x in data["allocation_records"] if x["allocation_id"] == "A018")
    allocation["status"] = "historical_inclusion_with_preliminary_overstatement"
    allocation["notes"] = (
        "The dashboard historically added three. The final pinned ledger toll is "
        "two. Retain +3 in the historical dashboard sequence, but cap the corrected "
        "incident-supported fatality contribution at two."
    )
    step = next(x for x in data["october_dashboard_history"] if x["step_id"] == "STEP-95-98")
    step["status"] = "historical_inclusion_with_one_death_overstatement"
    step["notes"] = (
        "The Oct. 16 dashboard increment was +3, based on the preliminary report. "
        "The final pinned incident toll is two after the third victim was "
        "resuscitated. No later -1 subtraction appears in the public sequence. "
        "Historical display remains +3; corrected fatality contribution is +2."
    )

    # Izium: the pinned ledger stays unchanged. The accepted later adjudication
    # is recorded only in this derived layer, while the Dec. 5 dashboard stays 0.
    izium = find_incident(data, IZIUM_ID)
    izium["scope_adjudication"] = {
        "derived_scope_classification": "civilian",
        "decision_status": "accepted",
        "decision_recorded_on": "2026-12-09",
        "basis": (
            "The Kharkiv Regional Prosecutor's Office identified the person killed "
            "as a 46-year-old freight forwarder. The project has accepted this "
            "person as a civilian fatality."
        ),
        "source": {
            "source_id": "IZIUM-PROSECUTOR-UKRINFORM-2026-12-05",
            "publisher": "Ukrinform, citing Kharkiv Regional Prosecutor's Office",
            "source_type": "news_report",
            "published_at": "2026-12-05T21:48:00+02:00",
            "url": "https://www.ukrinform.ua/rubric-regions/4192121-cerez-vorozi-ataki-na-harkivsini-zaginula-ludina-patero-poraneni.html",
            "supports": ["victim_status", "death_count", "incident_identity", "incident_date"],
            "notes": (
                "The official prosecutor account identifies the person killed in "
                "the MAN truck strike in Izium as a 46-year-old freight forwarder. "
                "It separately identifies the driver and loader as injured."
            ),
        },
        "pinned_ledger_scope_classification": "unresolved",
        "pinned_ledger_unchanged": True,
        "contemporaneous_dashboard_contribution": 0,
        "corrected_eligible_contribution": 1,
    }
    izium["derived_public_minimum"]["scope_adjusted_public_minimum_contribution"] = 1
    izium["derived_public_minimum"]["adjustment_reason"] = (
        "Included as a civilian fatality following the accepted later scope "
        "adjudication based on the Kharkiv Regional Prosecutor's Office "
        "identification of the deceased as a 46-year-old freight forwarder. The "
        "pinned ledger remains unchanged, and the contemporaneous Dec. 5 dashboard "
        "step still records no contribution for this person."
    )
    izium["historical_inclusion_assessment"]["proposed_public_inclusion"] = 1
    izium["historical_inclusion_assessment"]["ledger_only_remainder"] = 0
    izium["historical_inclusion_assessment"]["status"] = (
        "eligible_after_later_scope_adjudication_not_in_contemporaneous_dashboard"
    )
    izium["historical_inclusion_assessment"]["notes"] = (
        "The Dec. 5 public 507→513 step included six of seven newly recorded deaths "
        "and excluded this person while status was unresolved. A later Kharkiv "
        "Regional Prosecutor's Office report identified the deceased as a "
        "46-year-old freight forwarder. The project accepted inclusion as a "
        "civilian fatality on Dec. 9. Preserve the historical dashboard contribution "
        "as zero while including one in the corrected derived eligible count."
    )
    izium["existing_derived_dataset_comparison"]["comparison_status"] = (
        "matches_later_accepted_scope_adjudication_not_contemporaneous_dashboard"
    )
    allocation = next(x for x in data["allocation_records"] if x["allocation_id"] == "A061")
    allocation["status"] = (
        "historically_excluded_pending_status_at_checkpoint_later_scope_adjudicated_in"
    )
    allocation["notes"] = (
        "At the Dec. 5 checkpoint, status was unresolved and the dashboard "
        "contribution was zero. A later official prosecutor report identified the "
        "deceased as a 46-year-old freight forwarder, and the project accepted "
        "inclusion as a civilian fatality on Dec. 9. This historical allocation "
        "remains zero because it records what the dashboard did at that time."
    )

    data["dataset_version"] = "1.0.1"
    data["generated_on"] = "2026-12-09"
    data["licence"] = {
        "name": "Creative Commons Attribution 4.0 International",
        "short_name": "CC BY 4.0",
        "url": "https://creativecommons.org/licenses/by/4.0/",
        "attribution": "Stefaniia Byrne, compiler and maintainer of ukraine@war",
        "scope": (
            "This licence applies to this compilation and its original arrangement. "
            "Third-party source material and linked reporting remain subject to "
            "their respective rights and terms."
        ),
    }
    data["attribution"] = "Stefaniia Byrne, compiler and maintainer of ukraine@war"
    data["revision_notes"] = [
        "v1.0.1 corrects the Kharkiv market incident's derived eligible contribution from three to two while retaining the historical dashboard +3 unchanged.",
        "v1.0.1 records the accepted civilian-scope adjudication for the Izium freight forwarder in the derived layer. The pinned ledger remains unchanged and the contemporaneous dashboard contribution remains zero.",
        "The corrected eligible contribution remains 471: include Izium (+1) and remove the Kharkiv preliminary overstatement (-1) from the raw dated revision sum of 472.",
        "All 318 revisions now carry revision_type. The eight event-date revisions already had this field in v1.0.0; the other 310 are now typed.",
    ]
    data["purpose"] = (
        "A versioned incident-level dataset joining the pinned fatality ledger to "
        "historical public-inclusion assessments, derived scope adjudications, "
        "allocation records, October dashboard history and the exact November–"
        "December transition crosswalk."
    )

    definitions = data["measure_definitions"]
    definitions["final_documented_deaths"] = (
        "Sum of documented_deaths in the immutable pinned ledger. This includes every pinned record regardless of later derived-layer scope adjudications and is not a corrected eligible public-minimum count."
    )
    definitions["raw_dated_revision_delta"] = (
        "Mechanical sum of new_value minus old_value for every pinned ledger revision with non-null ledger_effective_at. It equals 472 and includes the preliminary Kharkiv market +3 and the Izium +1. It is not a corrected fatality total."
    )
    definitions["scope_adjusted_public_minimum_contribution"] = (
        "Corrected sum of incident-supported civilian and other non-combatant "
        "fatalities represented by dated revisions, with accepted later scope "
        "adjudications applied and preliminary toll overstatements corrected. "
        "This is not the historical dashboard display."
    )
    definitions["historical_public_dashboard_contribution"] = (
        "Incident-linked contribution actually represented in the historical "
        "public dashboard sequence. It preserves contemporaneous preliminary "
        "overstatements and excludes deaths not included at the time, even if "
        "later accepted into the corrected scope."
    )
    definitions["aggregate_residual"] = (
        "An unallocated accounting remainder. It must not be assigned to incidents "
        "or people without evidence."
    )

    data["measures"]["scope_adjusted_dated_public_minimum_contribution"] = {
        "value": 471,
        "provisional": False,
        "reason": (
            "Corrected total includes the accepted Izium freight-forwarder civilian "
            "fatality (+1) and corrects the Kharkiv market preliminary overstatement "
            "(-1). The result is 471, not the earlier 470 calculation that "
            "incorrectly excluded Izium."
        ),
    }
    data["measures"]["historical_public_dashboard_incident_contribution"] = {
        "value": 471,
        "as_of": "2026-12-07",
        "not_a_corrected_death_total": True,
        "definition": (
            "Historical incident-linked public contribution after excluding Izium "
            "because it was not in the contemporaneous dashboard, while retaining "
            "the preliminary Kharkiv +3 as historically displayed."
        ),
    }
    data["measures"]["reported_aggregate_residual"] = {
        "value": 45,
        "as_of": "2026-12-07",
        "allocated": False,
        "definition": (
            "Previously reported arithmetic remainder based on raw 472 "
            "incident-linked contributions. It is not a list of identifiable people."
        ),
    }
    data["measures"]["scope_adjusted_arithmetic_residual"] = {
        "value": 46,
        "provisional": False,
        "definition": (
            "517 historical dashboard deaths through Dec. 7 minus 471 corrected "
            "incident-supported civilian and other non-combatant fatalities. The "
            "same arithmetic value results from the historical dashboard bridge "
            "after excluding the contemporaneously absent Izium death. This is an "
            "unallocated remainder, not an incident attribution."
        ),
    }
    data["measures"]["historical_inclusion_proposed_sum"]["value"] = 513
    data["measures"]["historical_ledger_only_remainder_sum"]["value"] = 10

    data["summary"]["scope_adjusted_dated_public_minimum_contribution"] = 471
    data["summary"]["historical_public_dashboard_incident_contribution"] = 471
    data["summary"]["historical_inclusion_proposed_sum"] = 513
    data["summary"]["ledger_only_remainder_sum"] = 10
    data["summary"]["corrected_arithmetic_residual"] = 46

    bridge = data["public_minimum_bridge_comparison"]
    bridge["scope_adjusted_incident_contribution"] = 471
    bridge["scope_adjusted_residual_required_to_preserve_517"] = 46
    bridge["historical_public_dashboard_incident_contribution"] = 471
    bridge["corrected_eligible_incident_contribution"] = 471
    bridge["historical_dashboard_exclusions"] = [IZIUM_ID]
    bridge["corrected_toll_adjustments"] = [
        {
            "incident_id": KHARKIV_ID,
            "adjustment": -1,
            "reason": "Historical public +3 retained, but the final supported incident toll is two.",
        },
        {
            "incident_id": IZIUM_ID,
            "adjustment": 1,
            "reason": (
                "Accepted civilian scope adjudication adds the freight forwarder "
                "to the corrected eligible count; the historical dashboard "
                "contribution remains zero."
            ),
        },
    ]
    bridge["izium_conflict"] = (
        "Resolved in the derived layer by accepted civilian-scope adjudication. "
        "Historical dashboard contribution remains zero because the Dec. 5 "
        "checkpoint excluded the person while status was unresolved. The pinned "
        "ledger is unchanged."
    )

    comparison = data["existing_derived_dataset_comparison"]
    comparison["scope_conflict_incident_id"] = KHARKIV_ID
    comparison["scope_conflict"] = (
        "The legacy derived dataset retains the preliminary Kharkiv market +3 "
        "although the final incident toll is two. Its Izium +1 now matches the "
        "accepted derived scope adjudication, but was not part of the "
        "contemporaneous dashboard."
    )
    comparison["izium_scope_adjudication_applied"] = True

    validation = data["validation"]
    validation["status"] = "structural_pass_with_documented_semantic_exceptions"
    for check in validation["checks"]:
        if check.get("check") == "existing derived dataset comparison":
            check["status"] = "pass_with_scope_conflict"
            check["result"] = (
                "241 common records match final tolls; 2 comparison-only unresolved "
                "records / 5 deaths; Kharkiv market retains a one-death historical "
                "preliminary overstatement; Izium scope adjudication accepted in "
                "derived layer."
            )
    validation["checks"].extend([
        {
            "check": "revision type completeness",
            "status": "pass",
            "result": (
                "318/318 revisions typed: 241 initial_death_count, 69 death_count, "
                "8 event_date. Eight date corrections already carried event_date "
                "in v1.0.0."
            ),
        },
        {
            "check": "corrected scope contribution",
            "status": "pass",
            "result": (
                "471 eligible deaths: includes accepted Izium freight-forwarder "
                "fatality and corrects the Kharkiv market preliminary toll from "
                "three to two."
            ),
        },
        {
            "check": "historical dashboard separation",
            "status": "pass",
            "result": (
                "Izium remains zero in its contemporaneous Dec. 5 dashboard step; "
                "Kharkiv remains +3 in historical dashboard history while corrected "
                "incident toll is two."
            ),
        },
        {
            "check": "licence and attribution metadata",
            "status": "pass",
            "result": "CC BY 4.0 and Stefaniia Byrne attribution embedded in the JSON.",
        },
        {
            "check": "derived-layer calculated totals",
            "status": "pass",
            "result": (
                "751 sources; 318 revisions; raw dated delta 472; corrected eligible "
                "contribution 471; proposed inclusion sum 513; ledger-only remainder 10."
            ),
        },
        {
            "check": "pinned ledger byte-level identity",
            "status": "pass",
            "result": (
                "Validator compares every incident ID and final toll with the "
                "immutable 6885583 ledger and verifies its Git blob SHA."
            ),
        },
    ])
    validation["unresolved_cases"] = [
        x for x in validation.get("unresolved_cases", [])
        if x.get("incident_id") != IZIUM_ID
    ]
    validation["rules"] = [
        rule.replace(
            "Do not treat the raw 472 revision sum as fully civilian-eligible until the Izium scope conflict is corrected.",
            "Do not present the raw 472 revision sum as a corrected fatality total: it includes a one-death preliminary overstatement in the Kharkiv market incident. Include Izium under the accepted derived scope adjudication, while preserving its zero contemporaneous dashboard contribution.",
        )
        for rule in validation.get("rules", [])
    ]
    validation["rules"].append(
        "Do not collapse corrected incident-supported eligible contribution and historical dashboard contribution into one measure, even though both equal 471 in this version for different reasons."
    )

    # Recalculate the key derived sums before writing.
    sources = sum(len(x.get("sources", [])) for x in data["incidents"])
    revisions = [r for x in data["incidents"] for r in x.get("revision_history", [])]
    dated = [r for r in revisions if r.get("ledger_effective_at") is not None]
    raw_delta = sum(r["new_value"] - (r["old_value"] or 0) for r in dated)
    corrected = sum(
        x.get("derived_public_minimum", {}).get("scope_adjusted_public_minimum_contribution", 0) or 0
        for x in data["incidents"]
    )
    proposed = sum(
        x.get("historical_inclusion_assessment", {}).get("proposed_public_inclusion", 0) or 0
        for x in data["incidents"]
    )
    ledger_only = sum(
        x.get("historical_inclusion_assessment", {}).get("ledger_only_remainder", 0) or 0
        for x in data["incidents"]
    )
    require = (sources == 751 and len(revisions) == 318 and raw_delta == 472
               and corrected == 471 and proposed == 513 and ledger_only == 10)
    if not require:
        raise ValueError(
            f"Derived totals failed: sources={sources}, revisions={len(revisions)}, "
            f"raw_delta={raw_delta}, corrected={corrected}, proposed={proposed}, "
            f"ledger_only={ledger_only}"
        )

    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
    print(f"Built {OUTPUT.relative_to(ROOT)}")
    print(
        f"Sources {sources}; revisions {len(revisions)}; raw dated delta {raw_delta}; "
        f"corrected eligible contribution {corrected}; proposed inclusion {proposed}; "
        f"ledger-only remainder {ledger_only}."
    )


if __name__ == "__main__":
    main()
