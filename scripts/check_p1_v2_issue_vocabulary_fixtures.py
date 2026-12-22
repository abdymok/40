#!/usr/bin/env python3
"""Run the bounded Decision 157 issue/vocabulary semantic fixture subset.

This is not the complete v2 semantic validator. It evaluates only the
issue-event sequence/projection/resolution and vocabulary membership,
uniqueness, immutability and supersession cases represented by IVOC fixtures.
Synthetic frozen-manifest digest verification is executed; production manifest
verification and storage-level append-only proof remain explicit NOT_RUN gates.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.p1_v2_digest import DigestProfileError, PROFILE_ID, verify_record_digest

ERROR_SEVERITY = {
    "V2-ISS-001": "error",
    "V2-ISS-002": "error",
    "V2-ISS-003": "error",
    "V2-SCH-003": "error",
    "V2-REF-001": "error",
    "V2-ISS-001": "error",
    "V2-VOC-001": "error",
    "V2-VOC-002": "error",
    "V2-VOC-003": "fatal",
    "V2-VOC-004": "blocker",
}


def _finding(code: str, fixture_id: str, description: str) -> dict[str, str]:
    return {
        "code": code,
        "severity": ERROR_SEVERITY[code],
        "fixture_id": fixture_id,
        "description": description,
    }


def _typed_ref_key(ref: Any) -> tuple[str, str] | None:
    if not isinstance(ref, dict):
        return None
    record_type, record_id = ref.get("record_type"), ref.get("record_id")
    if isinstance(record_type, str) and isinstance(record_id, str):
        return record_type, record_id
    return None


EVENT_CHANGE_CONTRACTS = {
    "opened": ({"status", "materiality", "affected_gates", "unknown_or_conflict"}, "open"),
    "triaged": ({"status", "next_action"}, "under_review"),
    "evidence_added": ({"evidence_refs_added"}, None),
    "resolved": ({"status", "resolution_refs", "resolution_rationale"}, "resolved"),
    "reopened": ({"status", "reopen_reason", "resolution_event_id"}, "open"),
}


def evaluate_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    fixture_id = str(fixture.get("id", fixture.get("fixture_id", "UNIDENTIFIED")))
    records = fixture.get("records", [])
    if not isinstance(records, list):
        records = []
    events = [r for r in records if isinstance(r, dict) and r.get("record_type") == "issue_event"]
    entries = [r for r in records if isinstance(r, dict) and r.get("record_type") == "vocabulary_entry"]
    manifests = [r for r in records if isinstance(r, dict) and r.get("record_type") == "vocabulary_release_manifest"]
    findings: list[dict[str, str]] = []
    checks_not_run: list[str] = []
    manifest_digest_checked = False

    # The fixture pack is a single synthetic dataset. Duplicate IDs are
    # detected before building maps so no record is silently overwritten.
    event_ids = [e.get("issue_event_id") for e in events]
    if len(event_ids) != len(set(event_ids)):
        findings.append(_finding("V2-ISS-001", fixture_id, "Duplicate issue-event ID in the fixture event set."))

    entries_by_id: dict[str, dict[str, Any]] = {}
    for entry in entries:
        entry_id = entry.get("vocab_entry_id")
        if isinstance(entry_id, str) and entry_id not in entries_by_id:
            entries_by_id[entry_id] = entry

    manifests_by_release: dict[str, dict[str, Any]] = {}
    for manifest in manifests:
        release_id = manifest.get("release_id")
        if isinstance(release_id, str) and release_id not in manifests_by_release:
            manifests_by_release[release_id] = manifest

    # A vocabulary code is unique within a vocabulary name in each release.
    for manifest in manifests:
        release_id = manifest.get("release_id")
        for group in manifest.get("entries", []):
            if not isinstance(group, dict):
                continue
            vocabulary_name = group.get("vocabulary_name")
            codes: dict[str, str] = {}
            for entry_id in group.get("entry_ids", []):
                entry = entries_by_id.get(entry_id)
                if not entry or entry.get("vocabulary_name") != vocabulary_name:
                    continue
                code = entry.get("code")
                if not isinstance(code, str):
                    continue
                if code in codes:
                    findings.append(_finding(
                        "V2-VOC-002",
                        fixture_id,
                        f"Duplicate code {code!r} in vocabulary {vocabulary_name!r}, release {release_id!r}.",
                    ))
                else:
                    codes[code] = entry_id

    # Resolve each event kind against the exact release manifest pinned by
    # that event. A draft manifest can support membership tests, but cannot
    # satisfy a frozen/released integrity gate.
    for event in events:
        release_id = event.get("vocabulary_release_id")
        manifest = manifests_by_release.get(release_id)
        kind = event.get("event_kind")
        member_ids: set[str] = set()
        if manifest:
            for group in manifest.get("entries", []):
                if isinstance(group, dict) and group.get("vocabulary_name") == "issue_event_kind":
                    member_ids.update(x for x in group.get("entry_ids", []) if isinstance(x, str))
        resolved = any(
            entry_id in entries_by_id
            and entries_by_id[entry_id].get("vocabulary_name") == "issue_event_kind"
            and entries_by_id[entry_id].get("code") == kind
            and entries_by_id[entry_id].get("status") == "active"
            for entry_id in member_ids
        )
        if not resolved:
            findings.append(_finding(
                "V2-VOC-001",
                fixture_id,
                f"Issue event kind {kind!r} is not active in its exact pinned vocabulary release {release_id!r}.",
            ))

    # Decision 157 binds each event kind to exactly its approved payload shape.
    for event in events:
        kind = event.get("event_kind")
        change = event.get("change")
        contract = EVENT_CHANGE_CONTRACTS.get(kind)
        if contract is None:
            findings.append(_finding(
                "V2-VOC-001", fixture_id,
                f"Issue event {event.get('issue_event_id')!r} uses an event kind absent from the pinned vocabulary release.",
            ))
            continue
        if not isinstance(change, dict):
            findings.append(_finding(
                "V2-SCH-003", fixture_id,
                f"Issue event {event.get('issue_event_id')!r} has a non-object change payload.",
            ))
            continue
        required_fields, required_status = contract
        missing_fields = sorted(required_fields - set(change))
        wrong_status = required_status is not None and change.get("status") != required_status
        bad_evidence = False
        if kind == "evidence_added":
            refs = change.get("evidence_refs_added")
            bad_evidence = (
                not isinstance(refs, list)
                or not refs
                or any(_typed_ref_key(ref) is None for ref in refs)
            )
        if missing_fields:
            findings.append(_finding(
                "V2-SCH-003", fixture_id,
                f"Issue event {event.get('issue_event_id')!r} ({kind!r}) is missing required payload fields {missing_fields!r}.",
            ))
        if wrong_status:
            findings.append(_finding(
                "V2-VOC-001", fixture_id,
                f"Issue event {event.get('issue_event_id')!r} ({kind!r}) uses status {change.get('status')!r}; expected {required_status!r}.",
            ))
        if bad_evidence:
            findings.append(_finding(
                "V2-REF-001", fixture_id,
                f"Issue event {event.get('issue_event_id')!r} ({kind!r}) must add one or more valid typed evidence references.",
            ))

    # Check event sequence and predecessor chain independently per issue.
    by_issue: dict[str, list[dict[str, Any]]] = {}
    for event in events:
        issue_id = event.get("issue_id")
        if isinstance(issue_id, str):
            by_issue.setdefault(issue_id, []).append(event)
    for issue_id, issue_events in by_issue.items():
        ordered = sorted(issue_events, key=lambda e: (e.get("sequence", 0), str(e.get("issue_event_id", ""))))
        sequences = [e.get("sequence") for e in ordered]
        if ordered:
            opened_events = [e for e in ordered if e.get("event_kind") == "opened"]
            if ordered[0].get("event_kind") != "opened" or len(opened_events) != 1:
                findings.append(_finding(
                    "V2-ISS-001", fixture_id,
                    f"Issue {issue_id!r} must have exactly one opened event at sequence 1.",
                ))
        last_resolution_id = None
        for event in ordered:
            kind = event.get("event_kind")
            if kind == "resolved":
                last_resolution_id = event.get("issue_event_id")
            elif kind == "reopened":
                supplied_resolution_id = event.get("change", {}).get("resolution_event_id") if isinstance(event.get("change"), dict) else None
                if not last_resolution_id or supplied_resolution_id != last_resolution_id:
                    findings.append(_finding(
                        "V2-ISS-001", fixture_id,
                        f"Issue {issue_id!r} reopened event must reference the exact preceding resolution event.",
                    ))
        if sequences != list(range(1, len(ordered) + 1)):
            findings.append(_finding(
                "V2-ISS-001", fixture_id,
                f"Issue {issue_id!r} event sequence is not contiguous from 1.",
            ))
        for index, event in enumerate(ordered):
            expected_prior = None if index == 0 else ordered[index - 1].get("issue_event_id")
            if event.get("prior_event_id") != expected_prior:
                findings.append(_finding(
                    "V2-ISS-001", fixture_id,
                    f"Issue {issue_id!r} event {event.get('issue_event_id')!r} does not link to its immediate predecessor.",
                ))

        for event in ordered:
            if event.get("event_kind") != "resolved":
                continue
            change = event.get("change", {})
            resolution_refs = change.get("resolution_refs", []) if isinstance(change, dict) else []
            rationale = change.get("resolution_rationale") if isinstance(change, dict) else None
            evidence_keys = {_typed_ref_key(ref) for ref in event.get("evidence_refs", [])}
            resolution_keys = {_typed_ref_key(ref) for ref in resolution_refs}
            if (
                not resolution_refs
                or not isinstance(rationale, str)
                or not rationale.strip()
                or not event.get("evidence_refs")
                or None in evidence_keys
                or not resolution_keys.issubset(evidence_keys)
            ):
                findings.append(_finding(
                    "V2-ISS-003", fixture_id,
                    f"Issue {issue_id!r} resolution lacks matching evidence references and rationale.",
                ))

    projection = fixture.get("projection")
    if by_issue:
        if len(by_issue) != 1:
            findings.append(_finding("V2-ISS-002", fixture_id, "Issue projection is ambiguous across multiple issue histories."))
        else:
            issue_id, issue_events = next(iter(by_issue.items()))
            ordered = sorted(issue_events, key=lambda e: (e.get("sequence", 0), str(e.get("issue_event_id", ""))))
            terminal = ordered[-1]
            replay: dict[str, Any] = {}
            replay_evidence: list[dict[str, str]] = []
            seen_evidence: set[tuple[str, str]] = set()

            def add_evidence(ref: Any) -> None:
                key = _typed_ref_key(ref)
                if key is not None and key not in seen_evidence:
                    seen_evidence.add(key)
                    replay_evidence.append({"record_type": key[0], "record_id": key[1]})

            for event in ordered:
                change = event.get("change", {})
                if not isinstance(change, dict):
                    continue
                kind = event.get("event_kind")
                event_refs = event.get("evidence_refs", [])
                if isinstance(event_refs, list):
                    for ref in event_refs:
                        add_evidence(ref)
                if kind == "opened":
                    replay.update({"status": "open", "materiality": change.get("materiality"),
                        "affected_gates": change.get("affected_gates"),
                        "unknown_or_conflict": change.get("unknown_or_conflict"),
                        "next_action": None, "resolution_refs": [], "resolution_rationale": None})
                elif kind == "triaged":
                    replay["status"] = "under_review"
                    replay["next_action"] = change.get("next_action")
                elif kind == "evidence_added":
                    refs = change.get("evidence_refs_added", [])
                    if isinstance(refs, list):
                        for ref in refs:
                            add_evidence(ref)
                elif kind == "resolved":
                    replay.update({"status": "resolved", "next_action": None,
                        "resolution_refs": change.get("resolution_refs", []),
                        "resolution_rationale": change.get("resolution_rationale")})
                elif kind == "reopened":
                    replay.update({"status": "open", "next_action": None,
                        "resolution_refs": [], "resolution_rationale": None})

            replay["evidence_refs"] = replay_evidence
            replay["updated_by_event_id"] = terminal.get("issue_event_id")
            issue_records = [r for r in records if isinstance(r, dict) and
                r.get("record_type") == "issue" and r.get("issue_id") == issue_id]
            if len(issue_records) != 1:
                findings.append(_finding("V2-ISS-002", fixture_id,
                    f"Issue {issue_id!r} must have exactly one materialized issue projection."))
            else:
                issue_record = issue_records[0]
                mismatched = [field for field, expected_value in replay.items()
                    if issue_record.get(field) != expected_value]
                if mismatched:
                    findings.append(_finding("V2-ISS-002", fixture_id,
                        f"Issue {issue_id!r} materialized projection differs from event replay for fields {sorted(mismatched)!r}."))

            if isinstance(projection, dict):
                projection_expected = {"issue_id": issue_id, "terminal_event_id": terminal.get("issue_event_id"), **replay}
                mismatched = [field for field, actual_value in projection.items()
                    if field in projection_expected and actual_value != projection_expected[field]]
                if mismatched:
                    findings.append(_finding("V2-ISS-002", fixture_id,
                        f"Stored issue projection differs from event replay for fields {sorted(mismatched)!r}."))

    # Explicitly supplied vocabulary code lookups must resolve within the
    # exact pinned release, not merely somewhere in the dataset.
    record_value = fixture.get("record_value")
    pinned_release = fixture.get("pinned_release")
    if isinstance(record_value, dict) and isinstance(pinned_release, str):
        manifest = manifests_by_release.get(pinned_release)
        vocabulary_name, code = record_value.get("vocabulary_name"), record_value.get("code")
        member_ids: set[str] = set()
        if manifest:
            for group in manifest.get("entries", []):
                if isinstance(group, dict) and group.get("vocabulary_name") == vocabulary_name:
                    member_ids.update(x for x in group.get("entry_ids", []) if isinstance(x, str))
        found = any(
            entry_id in entries_by_id
            and entries_by_id[entry_id].get("vocabulary_name") == vocabulary_name
            and entries_by_id[entry_id].get("code") == code
            for entry_id in member_ids
        )
        if not found:
            findings.append(_finding(
                "V2-VOC-001", fixture_id,
                f"Code {code!r} is absent from {vocabulary_name!r} in pinned release {pinned_release!r}.",
            ))

    # Historical deprecated codes remain resolvable only if the exact old
    # release manifest still contains the entry ID.
    if isinstance(pinned_release, str):
        manifest = manifests_by_release.get(pinned_release)
        if manifest:
            pinned_ids = {
                entry_id
                for group in manifest.get("entries", [])
                if isinstance(group, dict)
                for entry_id in group.get("entry_ids", [])
                if isinstance(entry_id, str)
            }
            for entry in entries:
                if entry.get("introduced_in") == pinned_release and entry.get("vocab_entry_id") not in pinned_ids:
                    findings.append(_finding(
                        "V2-VOC-001", fixture_id,
                        f"Vocabulary entry {entry.get('vocab_entry_id')!r} is not present in its pinned release manifest.",
                    ))

    # An in-place before/after change to the same vocabulary entry is fatal.
    before, after = fixture.get("before"), fixture.get("after")
    if isinstance(before, dict) and isinstance(after, dict):
        if before.get("vocab_entry_id") == after.get("vocab_entry_id") and before != after:
            findings.append(_finding(
                "V2-VOC-003", fixture_id,
                "An existing vocabulary entry changed in place instead of receiving a new superseding ID.",
            ))

    # A semantic revision must use a new entry ID and preserve its predecessor.
    for entry in entries:
        predecessor_id = entry.get("supersedes_entry_id")
        if predecessor_id is None:
            continue
        predecessor = entries_by_id.get(predecessor_id)
        if (
            not predecessor
            or predecessor.get("vocab_entry_id") == entry.get("vocab_entry_id")
            or predecessor.get("vocabulary_name") != entry.get("vocabulary_name")
        ):
            findings.append(_finding(
                "V2-VOC-003", fixture_id,
                f"Vocabulary supersession {entry.get('vocab_entry_id')!r} does not preserve a valid predecessor.",
            ))

    if fixture.get("release_state") == "frozen":
        manifest = manifests_by_release.get(pinned_release)
        if not manifest or not isinstance(manifest.get("content_hash"), str):
            findings.append(_finding(
                "V2-VOC-004", fixture_id,
                "Frozen vocabulary release has no verifiable manifest digest.",
            ))
        else:
            manifest_digest_checked = True
            try:
                digest_valid = (
                    manifest.get("content_hash_profile") == PROFILE_ID
                    and verify_record_digest(manifest)
                )
            except DigestProfileError:
                digest_valid = False
            if not digest_valid:
                findings.append(_finding(
                    "V2-VOC-004",
                    fixture_id,
                    "Frozen vocabulary release manifest digest does not verify under the pinned RFC 8785 JCS/SHA-256 profile.",
                ))

    if fixture.get("history_assertion"):
        checks_not_run.append("append_only_storage_mutation_harness")

    # Deduplicate identical findings while retaining deterministic order.
    unique: dict[tuple[str, str], dict[str, str]] = {}
    for finding in findings:
        unique[(finding["code"], finding["description"])] = finding
    findings = sorted(unique.values(), key=lambda f: (f["code"], f["fixture_id"], f["description"]))

    if any(f["severity"] in {"error", "fatal"} for f in findings):
        actual = "REJECT"
    elif any(f["severity"] == "blocker" for f in findings) or checks_not_run:
        actual = "BLOCK"
    else:
        actual = "PASS"

    return {
        "fixture_id": fixture_id,
        "expected": fixture.get("expected"),
        "actual": actual,
        "matched": actual == fixture.get("expected"),
        "findings": findings,
        "checks_not_run": sorted(set(checks_not_run)),
        "manifest_digest_checked": manifest_digest_checked,
    }


def run(fixture_path: Path) -> tuple[dict[str, Any], int]:
    pack = json.loads(fixture_path.read_text(encoding="utf-8"))
    fixtures = pack.get("fixtures", [])
    results = [evaluate_fixture(f) for f in fixtures if isinstance(f, dict)]
    mismatches = [r for r in results if not r["matched"]]
    summary = {
        "runner": "p1-v2-issue-vocabulary-semantic-fixture-check",
        "runner_version": "0.1.0-proposed",
        "fixture_pack": fixture_path.name,
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "outcome_counts": {
            outcome: sum(1 for r in results if r["actual"] == outcome)
            for outcome in ("PASS", "REJECT", "BLOCK")
        },
        "mismatches": mismatches,
        "results": results,
        "append_only_storage_proof": "NOT_RUN",
        "synthetic_manifest_digest_checks": sum(1 for r in results if r["manifest_digest_checked"]),
        "synthetic_manifest_digest_verification": (
            "EXECUTED" if any(r["manifest_digest_checked"] for r in results) else "NOT_RUN"
        ),
        "production_manifest_digest_verification": "NOT_RUN",
        "cross_record_target_existence": "NOT_RUN",
        "production_registry_mutated": False,
        "fixture_pack_execution_status_mutated": False,
        "read_only": True,
        "full_v2_semantic_validator": "NOT_IMPLEMENTED",
    }
    return summary, 1 if mismatches else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fixture",
        type=Path,
        default=Path("fatality-ledger/fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json"),
    )
    args = parser.parse_args()
    summary, exit_code = run(args.fixture)
    json.dump(summary, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
