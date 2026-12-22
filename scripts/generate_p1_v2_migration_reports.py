#!/usr/bin/env python3
"""Generate blocked, read-only RPT-01..RPT-10 candidate reports from pinned inputs."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, subprocess
from pathlib import Path
from typing import Any

try:
    from scripts.p1_v2_digest import canonical_json_bytes
    from scripts.run_p1_v2_migration_report_schema_fixtures import build_report, build_row
except ModuleNotFoundError:
    from p1_v2_digest import canonical_json_bytes
    from run_p1_v2_migration_report_schema_fixtures import build_report, build_row

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
BASELINE_COMMIT = "813c45758ad3189427a41ec732064dcecc67ecba"
REPORT_CONTRACT = "fatality-ledger/P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md"
AUDIT_CSVS = {
    "p_inventory": "fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv",
    "p_bridge": "fatality-ledger/p1-audit/P-609-616-CROSSWALK-2026-12-22.csv",
    "partial": "fatality-ledger/p1-audit/PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv",
    "revision_map": "fatality-ledger/p1-audit/IMPLICIT-REVISION-MAP-2026-12-21.csv",
    "revision_status": "fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv",
    "event_dates": "fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv",
    "null_dates": "fatality-ledger/p1-audit/NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv",
    "initial_records": "fatality-ledger/p1-audit/INITIAL-RECORD-CROSSWALK-2026-12-21.csv",
    "delayed_timing": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv",
}
AUDIT_DOCS = {
    "timing_audit": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md",
    "compatibility": "fatality-ledger/p1-audit/MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md",
}
SCHEMA_PATHS = [
    "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json",
    "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-publication-attempt-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json",
]
BASELINE_PATHS = ["fatality-ledger/incidents.json", "fatality-ledger/incident-ledger.csv", "method/index.html"]
CURRENT_PATHS = ["fatality-ledger/incidents.json", "fatality-ledger/incident-ledger.csv", "method/index.html"]

def git_bytes(root: Path, commit: str, path: str) -> bytes:
    p = subprocess.run(["git", "-C", str(root), "show", f"{commit}:{path}"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if p.returncode:
        raise RuntimeError(f"cannot read {commit}:{path}: " + p.stderr.decode("utf-8", errors="replace"))
    return p.stdout

def make_pin(root: Path, commit: str, path: str, role: str):
    raw = git_bytes(root, commit, path)
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    return {
        "repository": "abdymok/40", "commit": commit, "path": path,
        "blob_sha": blob, "byte_sha256": hashlib.sha256(raw).hexdigest(),
        "byte_length": len(raw), "artifact_role": role,
    }, raw

def parse_csv(raw: bytes):
    return list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))

def split_refs(value):
    return [x.strip() for x in value.split(";") if x.strip()] if value else []

def pin_id(pin):
    return f"pin:{pin['commit'][:12]}:{pin['path']}"

def row_base(kind, row_id, refs):
    row = build_row(kind, row_id)
    row["source_refs"] = list(dict.fromkeys(refs))
    row["target_refs"] = []
    return row

def make_issue(issue_id, category, subjects, description, action, evidence, materiality="high"):
    row = row_base("issue", issue_id, evidence)
    row.update({
        "row_status": "exception", "issue_id": issue_id, "subject_refs": subjects,
        "issue_category": category, "unknown_or_conflict": description,
        "materiality": materiality, "gate_impact": "migration", "current_status": "unresolved",
        "evidence_refs": evidence, "action_required": action, "owner_ref": None,
        "resolution_ref": None, "blocks_migration": True,
    })
    return row

def parse_temporal(value, force_unknown=False, precision_hint=None):
    raw = value.strip() if isinstance(value, str) else ""
    out = {"value_kind": "unknown", "date_value": None, "datetime_value": None,
           "interval_start": None, "interval_end": None,
           "original_expression": raw or "Not established in pinned evidence.",
           "precision": precision_hint or "unknown", "timezone_status": "unknown"}
    if not raw or force_unknown:
        return out
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        out.update({"value_kind": "date", "date_value": raw, "precision": "date",
                    "timezone_status": "not_applicable"})
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", raw):
        out.update({"value_kind": "datetime", "datetime_value": raw, "precision": "second",
                    "timezone_status": "offset_recorded_not_normalized"})
    return out

def parse_compatibility_table(markdown, source_ref):
    output = []
    for line in markdown.splitlines():
        if not line.startswith("| COMP-"):
            continue
        cells = [x.strip().strip(chr(96)) for x in line.strip().strip("|").split("|")]
        if len(cells) != 11:
            raise ValueError(f"bad compatibility table row: {cells[:2]}")
        cid, ctype, interface, version, expected, observed, result, test_ref, evidence, impact, action = cells
        result = result.lower().replace(" ", "_")
        status = {"compatible":"matched", "incompatible":"exception",
                  "not_tested":"preserved", "not_applicable":"not_applicable"}[result]
        row = row_base("compatibility", cid, [source_ref])
        row.update({
            "row_status": status, "consumer_id": cid, "consumer_type": ctype,
            "legacy_interface": interface, "v1_version_or_commit": version,
            "expected_input_contract": expected, "observed_input_contract": observed,
            "compatibility_result": result,
            "test_ref": None if test_ref.lower() == "null" else "test:" + test_ref,
            "evidence_refs": [evidence] if evidence and evidence.lower() != "null" else [],
            "impact": impact, "required_action": action,
        })
        output.append(row)
    return output


def source_ids_for_incident(incident):
    return [s.get("source_id") for s in incident.get("sources", []) if isinstance(s, dict) and s.get("source_id")]

def build_timing_rows(incidents, delayed_rows, p_inventory, pin_refs):
    by_id = {i["incident_id"]: i for i in incidents}
    revision_by_id = {
        r.get("revision_id"): (i, r)
        for i in incidents for r in (i.get("revision_history") or [])
        if isinstance(r, dict) and r.get("revision_id")
    }
    p_by_incident = {}
    for p in p_inventory:
        for iid in split_refs(p.get("incident_ids")):
            p_by_incident.setdefault(iid, []).append(p)
    cases = []
    for item in delayed_rows:
        iid, suffix = item["incident_id"], item["revision_id_suffix"]
        rev = next((r for rid, (parent, r) in revision_by_id.items()
                    if parent.get("incident_id") == iid and (rid == suffix or rid.endswith(suffix))), {})
        cases.append({
            "case_id": f"timing-case:{iid}:{suffix}", "incident_id": iid,
            "event_date": item.get("event_date") or by_id[iid].get("incident_date"),
            "death_date": item.get("death_date") or None,
            "first_report": item.get("first_reported_at_or_best_available") or None,
            "source_ids": split_refs(item.get("evidence_source_ids")),
            "revision": rev, "p_treatment": item.get("historical_P_treatment", ""),
            "p_rows": p_by_incident.get(iid, []),
        })
    for iid, label, death_date, death_time in [
        ("UA-KHE-KHERSON-2026-10-06-DOCTOR-ZIMIN-DRONE-CAR", "Zimin initial record", None, None),
        ("UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN", "Artur Avagyan initial record", "2026-12-21", "01:45"),
    ]:
        incident = by_id[iid]
        cases.append({
            "case_id": "timing-case:" + label.lower().replace(" ", "-"),
            "incident_id": iid, "event_date": incident.get("incident_date"),
            "death_date": death_date, "death_time": death_time,
            "first_report": None, "source_ids": source_ids_for_incident(incident),
            "revision": (incident.get("revision_history") or [{}])[0],
            "p_treatment": label, "p_rows": p_by_incident.get(iid, []),
        })

    roles = ["event_occurrence", "death_occurrence", "source_publication",
             "first_report", "ledger_recording", "A_checkpoint", "P_checkpoint"]
    output = []
    for case_no, case in enumerate(cases, 1):
        incident = by_id[case["incident_id"]]
        source_map = {s.get("source_id"): s for s in incident.get("sources", []) if isinstance(s, dict)}
        sources = [source_map[sid] for sid in case["source_ids"] if sid in source_map]
        publications = sorted([s.get("published_at") for s in sources if s.get("published_at")])
        publication = publications[0] if publications else None
        first_report = case.get("first_report")
        if "Zimin" in case["case_id"]:
            publication = "2026-11-17T10:06:00+02:00"
            first_report = publication + " (first recovered report)"
        if "Artur" in case["case_id"]:
            publication = first_report = "2026-12-21"
        p_dates = [r.get("as_of_date") for r in case.get("p_rows", []) if r.get("as_of_date")]
        p_as_of = sorted(p_dates)[-1] if p_dates else (
            "2026-12-20" if "excluded" in case.get("p_treatment", "").lower()
            or "through P=609" in case.get("p_treatment", "") else None
        )
        values = {
            "event_occurrence": parse_temporal(case.get("event_date")),
            "death_occurrence": parse_temporal(case.get("death_date")),
            "source_publication": parse_temporal(
                publication,
                force_unknown=bool(publication and ("2026-10-23T" in publication or "2026-10-25T" in publication)),
                precision_hint="stored source expression; offset not normalized"),
            "first_report": parse_temporal(
                first_report,
                force_unknown=bool(first_report and any(x in first_report.lower()
                    for x in ("offset needs verification", "time not recovered", "by "))),
                precision_hint="best available first-report expression"),
            "ledger_recording": parse_temporal(
                "legacy recorded_at=" + str(case["revision"].get("recorded_at", "")) +
                "; mapping to v2 ledger_recording not approved",
                force_unknown=True, precision_hint="legacy field mapping not approved"),
            "A_checkpoint": parse_temporal(
                "A is NOT_COMPUTED at the pinned source snapshot",
                force_unknown=True, precision_hint="not computed"),
            "P_checkpoint": parse_temporal(
                p_as_of or case.get("p_treatment"),
                force_unknown=not bool(p_as_of),
                precision_hint="checkpoint as-of date" if p_as_of else "historical P treatment; date unknown"),
        }
        for role in roles:
            row_id = f"TIMING-{case_no:02d}-{role}"
            row = row_base("timing", row_id, [
                pin_refs["delayed_timing"], pin_refs["timing_audit"],
                *[f"source:{sid}" for sid in case["source_ids"]],
            ])
            row.update({
                "case_ref": case["case_id"],
                "incident_ref": "legacy-incident:" + case["incident_id"],
                "timing_assertion_ref": row_id,
                "temporal_role": role,
                **values[role],
                "supersedes_ref": None,
            })
            if role == "death_occurrence" and case.get("death_time") and case.get("death_date"):
                row.update({
                    "value_kind": "datetime", "date_value": None,
                    "datetime_value": case["death_date"] + "T" + case["death_time"] + ":00+02:00",
                    "original_expression": case["death_date"] + " " + case["death_time"] + " Kyiv local time",
                    "precision": "minute", "timezone_status": "source-reported Kyiv local time; offset preserved",
                })
            output.append(row)
    return output

def make_report(report_type, report_id, run_id, generated_at, rows, totals,
                source_pins, target_pins, issue_code, issue_description):
    report = build_report(report_type, report_id, rows, totals)
    report.update({
        "report_schema_version": "1.0-proposed", "report_id": report_id,
        "migration_run_id": run_id, "generated_at": generated_at, "status": "blocked",
        "source_pins": [{k:p[k] for k in ("repository","commit","path","blob_sha","byte_sha256")} for p in source_pins],
        "target_pins": target_pins, "methodology_ref": REPORT_CONTRACT,
        "row_count": len(rows), "rows": rows, "totals": totals,
        "limitations": [
            "Read-only candidate report generated from pinned legacy and audit artifacts.",
            "No target v2 record was generated; target_refs remain empty.",
            "Proposed schemas and mapping plan are not frozen or approved.",
            "Report-specific acceptance remains NOT_RUN; this report does not certify migration.",
        ],
        "issues": [{
            "issue_code": issue_code, "severity": "fatal", "row_refs": [],
            "description": issue_description, "blocking": True,
        }],
        "acceptance": {
            "criteria_version": "1.0-proposed",
            "checks": [{
                "check_id": report_id + "-ACCEPTANCE",
                "expected": "All report-specific acceptance criteria executed and independently reviewed.",
                "actual": None, "result": "not_run", "evidence_refs": [],
            }],
            "result": "not_run",
        },
    })
    return report
