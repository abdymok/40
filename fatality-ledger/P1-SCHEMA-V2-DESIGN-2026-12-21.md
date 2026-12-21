# P1 fatality ledger v2 — schema and sidecar design proposal

**Status:** Design proposal for review; not implementation  
**Decision authority:** Approved P1 decision record, merged in PR #301  
**Prepared:** 21 December 2026  
**Canonical data status:** Unchanged. This document adds no schema, sidecar, migration or validator code.

## 1. Design goals

The v2 model must answer three different questions without conflating them:

- **D — documented deaths:** what the evidence ledger records.
- **A — accepted contribution:** what the register accepts under its scope rules at the present adjudication state.
- **P — public minimum:** what the project actually published at a dated checkpoint.

The incident ledger remains the evidence record. Scope adjudication belongs with the incident/death allocation. Historical public-minimum membership belongs in a separate append-only checkpoint sidecar. Revision history remains immutable and gains explicit semantics only through a separately audited migration.

Compatibility requirements:

1. Preserve all existing incident IDs and source IDs.
2. Preserve `incident_date` as the event/attack date; do not rename it.
3. Preserve the existing `documented_deaths` field as D.
4. Do not reinterpret or overwrite legacy `ledger_effective_at` values.
5. Keep existing public paths and exports compatible until a separately approved migration and release.
6. No automatic inference of civilian status, individual identity, or historical P membership from incident date, report date, chronology appearance, or a numeric difference.

## 2. Proposed architecture

Three logical layers, with distinct ownership:

| Layer | Canonical object | Owns | Does not own |
|---|---|---|---|
| Evidence | `incidents.json` | D, incident identity, sources, revision history, event date | Historical published P |
| Current adjudication | Per-incident scope allocation in v2 incident record | Accepted / excluded / pending quantities and A-effective dates | Historical published P |
| Publication history | `public-minimum/checkpoints.jsonl` (proposed) | Exact published P checkpoints and incident-level attribution | Current D or current A |

The sidecar is append-only. Each published checkpoint is a self-contained snapshot of the public-minimum composition as it stood when published. A later reassessment is a new event; it does not edit an earlier checkpoint.

The precise physical filenames can be adjusted during implementation, but the separation of responsibilities is a design invariant.

## 3. Incident-level scope adjudication

### 3.1 Proposed shape

Add an optional `scope_adjudication` object to each incident. It is not a replacement for the existing `scope_classification`; the latter remains the broad incident classification, while the new object records the actual quantity decision used to calculate A.

Proposed fields:

- `status`: `not_assessed`, `pending`, or `adjudicated`.
- `adjudicated_at`: date or date-time when the current decision was made; null while not assessed or pending.
- `decision_id`: stable unique identifier for this adjudication version.
- `rationale`: concise explanation.
- `evidence_source_ids`: source IDs supporting the decision.
- `allocations`: one or more quantity allocations, each with a stable allocation ID, quantity, disposition, basis and evidence references.
- `supersedes_decision_id`: prior decision ID for a reassessment; null for the first decision.

Each allocation disposition is one of:
- `accepted` — contributes to A;
- `excluded` — documented in D but outside A;
- `pending` — unresolved; remains in D but contributes neither to A nor P.

Allocation quantities are positive integers. Where the evidence supports person-level identification, an allocation may reference a stable fatality-unit ID. Where identities are not available or not necessary, the allocation may be a count-based cohort with a mandatory rationale. The model must not manufacture names or identities.

### 3.2 Invariants

- Sum of allocation quantities must equal `documented_deaths` for a fully allocated incident.
- If the evidence does not yet permit a complete partition, the incident remains `pending` or `not_assessed`; it must not receive an invented residual allocation.
- A = sum of quantities with disposition `accepted` across current adjudications.
- Pending and excluded quantities remain in D but contribute zero to A.
- An incident-wide status cannot conceal a partial decision. A partial incident has multiple allocations or an explicit accepted quantity plus a documented remainder.
- Reassessment creates a new decision ID and points to the prior decision. The prior decision remains available in the audit history.

Illustrative shape (not a final JSON Schema):

```json
{
  "scope_adjudication": {
    "status": "adjudicated",
    "decision_id": "SCOPE-INCIDENT-001-V1",
    "adjudicated_at": "2026-12-21",
    "supersedes_decision_id": null,
    "rationale": "Evidence supports the accepted and excluded quantities described below.",
    "evidence_source_ids": ["SOURCE-001", "SOURCE-002"],
    "allocations": [
      {
        "allocation_id": "ALLOC-001-A",
        "quantity": 2,
        "disposition": "accepted",
        "basis": "civilian status established",
        "fatality_unit_ids": [],
        "evidence_source_ids": ["SOURCE-001"]
      },
      {
        "allocation_id": "ALLOC-001-E",
        "quantity": 1,
        "disposition": "excluded",
        "basis": "military status established",
        "fatality_unit_ids": [],
        "evidence_source_ids": ["SOURCE-002"]
      }
    ]
  }
}
```

### 3.3 Izium pending-scope example

Canonical incident: `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE`.

- D = 1.
- Scope remains unresolved.
- Proposed v2 allocation: one quantity with disposition `pending`.
- Current A contribution = 0.
- P contribution = 0 unless a separately evidenced historical checkpoint shows otherwise; the approved decision record says this death is not in the public minimum while unresolved.

This case must be explicitly represented as pending, not silently folded into an accepted incident total. If later adjudicated, a new scope decision supersedes the pending decision; it does not rewrite any old P checkpoint.

## 4. Partial inclusion: quantity allocations

The nine existing partial-inclusion incidents / 19 deaths must be migrated from their actual source audit trail, not reconstructed from aggregate arithmetic.

For each incident, the migration report must show:

- D: current documented toll;
- A: accepted quantity under the approved current scope decision;
- pending quantity;
- excluded quantity;
- each historical P contribution by checkpoint;
- source evidence and rationale for every split;
- any unallocated remainder and why it cannot yet be classified.

Where the 19 deaths can be distinguished individually, use fatality-unit references. Where the source material supports only a count, use quantity allocations and explicitly record that the split is count-based. The schema must support both without pretending that an anonymous count is a list of identified individuals.

No migration may proceed until the nine incident IDs, the 19-death allocation, and the audit provenance have been extracted and independently reconciled.

## 5. Historical public-minimum sidecar

### 5.1 Proposed checkpoint record

Proposed JSONL file: `fatality-ledger/public-minimum/checkpoints.jsonl`.

Each line is one immutable checkpoint record:

- `checkpoint_id`: stable unique identifier.
- `published_at`: exact publication date-time, with timezone.
- `as_of_date`: human-facing cutoff date.
- `displayed_total`: the P value actually published.
- `opening_carry_forward`: any explicitly documented opening subtotal, with its provenance; zero only when that is what the publication methodology establishes.
- `contributions`: incident-level entries for the checkpoint, including `incident_id`, `quantity`, `decision` (`included`, `partial`, `excluded`, `unresolved`), source IDs, rationale and effective date.
- `methodology_ref`: reference to the contemporaneous method/version.
- `publication_ref`: URL, commit or archived artifact proving what was published.
- `reconciled_at` and `reconciliation_status`: whether the composition has been reproduced from surviving evidence.

The sum of opening carry-forward plus incident contributions must equal `displayed_total` for a fully reconciled checkpoint. If the evidence does not support a full allocation, preserve the displayed total and mark the composition `legacy_unallocated` or `partially_reconciled`; never invent incident membership to force equality.

A checkpoint records the public state at that time, not today's best understanding of the incident ledger.

### 5.2 Later corrections and reassessments

Proposed second append-only file: `fatality-ledger/public-minimum/reassessments.jsonl`.

A reassessment record references the original `checkpoint_id` and affected incident/contribution. It records:

- reassessment ID and recorded timestamp;
- prior decision/contribution;
- new finding and evidence;
- whether the project issued a public correction;
- correction publication timestamp and reference, if any;
- resulting corrected figure, if publicly issued.

The original checkpoint is never overwritten. If a correction is published, it is a new public event linked to the old checkpoint. The original number remains visible as the number actually reported at the time.

### 5.3 Worked arithmetic at 20 December

The pinned P0 handoff records:

| Measure | Value | Interpretation |
|---|---:|---|
| D | 658 | Documented deaths in 285 incident records |
| Legacy exported A label | 658 | Not accepted as a v2 adjudicated total |
| P | 608 | Public minimum through 20 December |
| D − P | 50 | Arithmetic difference only; not a case list |

The approved decision record establishes that the one Izium death remains in D but outside A and P while scope is unresolved. Therefore A cannot exceed 657 before the nine partial cases are revalidated. The v2 A value must be computed from allocations; 657 is an upper bound, not a certified total.

The P checkpoint remains 608. Do not subtract Izium from the historical P unless the checkpoint evidence shows it was actually included. Do not infer the 50-death difference as 50 uncounted or excluded deaths.

## 6. Delayed-death chronology

The existing `incident_date` remains the event date. Add a separate optional `fatality_timing` array to represent distinct death cohorts within an incident.

Proposed timing fields per cohort:

- `timing_id`: stable identifier;
- `quantity`: number of deaths sharing the timing facts;
- `injury_date`: date or null;
- `death_date`: date or null;
- `first_reported_at`: date-time or date, if known;
- `ledger_recorded_at`: when the project first entered this death/cohort in the canonical ledger;
- `accepted_effective_at`: when this quantity began contributing to current A, or null while not accepted;
- `evidence_source_ids`: sources supporting the dates.

Event date is inherited from the parent incident; it is not repeated or overwritten in the cohort. A delayed death remains attached to the original incident. If dates differ among deaths in one incident, use separate timing cohorts. If the date is unknown, preserve null and explain the reason; never substitute the report date for the death date.

The current legacy `ledger_effective_at` remains a historical field during migration. It must not be silently repurposed as `ledger_recorded_at`, `accepted_effective_at` or P-effective date.

### Zimin worked example

For Yuriy Zimin's incident:

- event date: 6 October 2026 (existing `incident_date`);
- injury date: unknown unless a source establishes it;
- death date: 16 November 2026;
- first reported: 17 November 2026;
- ledger recorded/effective in the legacy record: 18 November 2026.

The migration must preserve the source-supported distinction between report date and ledger-entry date. It must not create a new incident dated 16 November. The exact meaning of the old 18 November `ledger_effective_at` must be verified from the revision/audit record before mapping it to a v2 date field.

## 7. Revision history: preserve first, classify second

Do not replace the existing `revision_type` values in place as a first step. Introduce a normalized `revision_kind` only after the row-by-row mapping of all 318 implicit legacy revisions is complete.

Proposed normalized vocabulary:

- `initial_record`
- `fatality_count_increase`
- `fatality_count_decrease`
- `delayed_death`
- `event_date_correction`
- `source_evidence_update`
- `scope_adjudication`
- `public_minimum_attribution`
- `other` (mandatory explanation)

Every migrated revision retains its original `revision_id`, `recorded_at`, old/new values, reason, source IDs and legacy `revision_type`. The normalized kind is additive metadata. The nine event-date changes receive explicit manual review; numeric old/new values alone are not sufficient to infer a revision kind.

### Null effective dates

The 61 audited null `ledger_effective_at` values remain a separate review queue:

- 37 were described in the prior audit as established historical exclusions;
- 24 had no sufficient explanation.

Reconfirm the 37/24 split against the current canonical ledger and evidence. Add explicit historical-public-membership disposition only when the checkpoint evidence supports it. An established exclusion is not the same as an unresolved historical inclusion. A null date by itself proves neither.

Do not fill nulls with incident date, report date, revision recorded date, or an inferred checkpoint date.

## 8. Validator requirements

The v2 validator suite should be divided into structural, semantic and historical-publication checks.

### Structural
- Validate v2 incident records and sidecar JSONL against versioned schemas.
- Require stable unique decision, allocation, timing, checkpoint, reassessment and revision IDs.
- Require every referenced incident and source ID to exist.
- Enforce date/date-time formats and timezone policy.

### Semantic
- D equals `documented_deaths`.
- Fully allocated adjudications partition D exactly; incomplete allocations are explicitly pending/unassessed and cannot silently contribute to A.
- A equals the sum of current accepted allocations only.
- Accepted quantities cannot exceed D; allocation quantities are positive integers.
- Pending and excluded quantities contribute zero to A.
- Partial decisions cannot be represented by a single incident-wide included/excluded Boolean.
- Delayed-death cohorts remain attached to their original incident.
- A revision's normalized kind must have a rationale and evidence appropriate to the kind.

### Historical P
- Each checkpoint's incident references resolve.
- Contributions are non-negative integers and cannot exceed the relevant documented toll without an explicit correction/aggregation rationale.
- Reconciled checkpoint composition sums exactly to its displayed total, including documented carry-forward.
- Unreconciled historical checkpoints retain their actual displayed total and carry an explicit reconciliation status.
- Reassessment records reference existing checkpoints and never mutate them.
- A public correction is a new record with its own publication evidence.
- The 20 December 2026 checkpoint remains P=608 unless a documented public correction is separately approved.

### Compatibility and release
- Existing v1 records validate during the transition period.
- Existing CSV/JSON consumers and Ladder exports remain byte-compatible until a separate release is approved.
- No production dashboard changes until migration, reconciliation and release pin are approved together.

## 9. Migration gates and required reports

Schema design approval is not migration approval. The following artifacts are mandatory before touching canonical data:

1. **Legacy revision map:** all 318 implicit revisions classified, with the nine event-date revisions manually reviewed.
2. **Null effective-date report:** all 61 cases individually classified as established exclusion, unresolved or other evidence-backed outcome.
3. **Partial-inclusion map:** exact nine incident IDs and 19-death allocation, with source audit provenance.
4. **Pending-scope report:** Izium explicitly represented as D=1, A=0, P=0 while unresolved; any other pending-scope incidents enumerated.
5. **Historical checkpoint inventory:** every recoverable published P checkpoint, actual displayed total, publication evidence, current reconciliation status and known unallocated components.
6. **Zimin mapping:** source-backed timing fields and explanation of legacy effective-date semantics.
7. **Before/after arithmetic report:** D, A and P independently calculated; all differences explained without balancing adjustments.
8. **Compatibility test report:** old public paths, existing exports, Ladder consumers and validators remain functional.

## 10. Proposed implementation order

After this design is approved:

1. Finalize JSON Schemas and sidecar schemas in a documentation/schema-only PR.
2. Build read-only audit scripts and produce the seven migration reports above; no writes to canonical data.
3. Review and approve the migration report and exact mapping rules.
4. Implement migration in a separate PR, preserving a reversible copy and stable IDs.
5. Add/enable semantic and historical-P validators.
6. Reconcile all checkpoints and compute D/A/P independently.
7. Only then regenerate dependent exports and dashboards from one pinned release snapshot.

P3 physical export reorganisation remains deferred until after 31 December 2026. Do not move or delete public export paths during this work.

## 11. Explicit non-actions in this design PR

- No edits to `incidents.json` or any incident record.
- No edits to the current `incident.schema.json`.
- No public-minimum sidecar files created.
- No revision records classified or rewritten.
- No effective dates filled or reinterpreted.
- No changes to D, A, P, the public dashboard, Ladder export or Black Square.
- No physical export or URL migration.

**This is a proposed technical design only. It requires review before schema implementation, audit-script execution that writes files, or canonical-data migration.**
