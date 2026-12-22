# P1 v2 event-date correction timing-assertion proposal — 22 December 2026

Status: DESIGN POLICY APPROVED 2026-12-22 / NINE SOURCE-REVIEWED CORRECTIONS / NO TARGET RECORDS GENERATED
Source correction audit: `fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-AUDIT-2026-12-21.md`
Source crosswalk: `fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv`
Target schema: `p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json`, `$defs.timing_assertion`

## Recommended representation

For each of the nine source-reviewed corrections, represent the date history as a two-node `event_time` assertion chain:

1. An initial date assertion containing the original `incident_date` from the pinned legacy source snapshot. It is retained as historical and marked superseded by the correction.
2. A corrected date assertion containing the audited corrected date. It references the initial assertion through `supersedes_timing_assertion_id` and is the single active `event_time` assertion for that incident.

This is preferred to retaining only the corrected date plus an untyped raw revision note because the proposed timing schema already has an explicit supersession field. The chain makes the prior and current date assertions independently inspectable while keeping exactly one active event date. The legacy revision annotation and this audit crosswalk still preserve the original revision payload, revision ID, sources and exact raw values; the timing chain does not replace that provenance.

## Nine corrections

| Incident | Original event date | Corrected event date | Public-minimum treatment |
|---|---|---|---|
| Kramatorsk, Oct. 26 record | 26 Oct | 25 Oct | No P change established |
| Kramatorsk, Oct. 27 record | 27 Oct | 26 Oct | No P change established |
| Sukhanivka | 27 Oct | 26 Oct | No P change established |
| Novodonetske | 28 Oct | 27 Oct | No P change established |
| Shabelkivka | 16 Nov | 17 Nov | P addition remains effective 18 Nov |
| Yasnohirka | 16 Nov | 17 Nov | P addition remains effective 18 Nov |
| Dnipro office strike | 2 Dec | 1 Dec | P addition remains effective 2 Dec |
| Nikopol district | 2 Dec | 1 Dec | P addition remains effective 2 Dec |
| Kamianske railway infrastructure | 16 Dec | 15 Dec | Existing P effective date remains 15 Dec |

All nine are date corrections only. No documented-death count changes. No P contribution or effective date moves. The event date and the date a death entered the public minimum are separate temporal facts.

## Required target shape (not generated)

The proposal implies 18 timing assertions: nine initial assertions and nine corrected assertions, with nine active corrected assertions after supersession. For each assertion:

- `subject_type=incident`; `subject_id` must be the allocated `inc_` incident entity ID, never the legacy incident string.
- `temporal_role=event_time`; `value_kind=date`; `date_value` is the exact ISO date.
- `datetime_value`, `interval_start`, `interval_end` are null.
- `original_wording` is null unless the source explicitly supplies a distinct textual date expression.
- `evidence_refs` resolve to source-version or claim records after source identity and version mapping is approved.
- The corrected assertion's `supersedes_timing_assertion_id` points to the initial assertion; the initial assertion has no superseded predecessor.
- `recorded_at` and `recorded_by` follow the approved migration-transaction provenance rule, not the historical revision timestamp.

The nine target incident IDs and eighteen timing assertion IDs remain unallocated. The current proposal checker builds a read-only plan with null target IDs and does not generate records.

## Validation and boundaries

The read-only checker verifies the exact nine incident/revision pairs and original/corrected dates against the pinned audit crosswalk; it rejects any count change or altered P treatment. Synthetic tests verify one active corrected assertion per chain, explicit supersession, and no ID allocation or target generation.

The current schema's `supersedes_timing_assertion_id` supports this representation, but schema validation alone does not prove evidence completeness or semantic acceptance. Before execution, approve the mapping and ensure each assertion's evidence refs resolve to pinned source versions. The nine corrections remain excluded from any D/A/P recalculation.

No source incident date, revision, public-minimum contribution, canonical ledger, export, dashboard or downstream output is modified by this proposal.

## Maintainer approval — 22 December 2026

Approved by the maintainer in the project conversation on 22 December 2026.

- APPROVED: one-time opaque UUIDv4 incident primary-ID allocation policy, with a single all-or-nothing allocation transaction and a committed 291-row manifest used for every replay.
- APPROVED: two-assertion event-time supersession chain for each of the nine audited date corrections (18 planned assertions; nine active corrected dates).
- This approves the design policies only. It does not authorize allocating IDs, generating target records, running a migration, modifying canonical data, changing D/A/P, freezing schemas, merging PR #384, or publishing.
- Incident ID allocation remains separately gated pending explicit execution authorization and completion of schema/field-mapping approval.
- Timing assertion IDs and target records remain ungenerated pending the same downstream construction and execution gates.
