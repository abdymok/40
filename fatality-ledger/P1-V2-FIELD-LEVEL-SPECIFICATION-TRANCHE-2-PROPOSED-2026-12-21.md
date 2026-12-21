# V2 FIELD-LEVEL SPECIFICATION — TRANCHE 2 (PROPOSED)
**Date:** 21 December 2026  
**Status:** PROPOSAL ONLY — NOT IMPLEMENTED OR APPROVED FOR PRODUCTION  
**Companion:** `P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-1-PROPOSED-2026-12-21.md`

This tranche specifies proposed fields and invariants for fatality units, count cohorts, scope decisions/allocations, historical P checkpoints/contributions/transitions and timing assertions. It implements no records and changes no D/A/P values.

## 1. Fatality-unit record — `record_type: fatality_unit`

ID: `fatality_unit_id`, prefix `funit_`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `fatality_unit`. |
| `fatality_unit_id` | string | yes | Stable opaque prefixed UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `evidence_refs` | array[string] | yes | One or more claim IDs or claim-source-link IDs directly supporting the individual death; exact reference namespace must be selected consistently by implementation. |
| `created_at` | string | yes | Ledger creation time, distinct from event/death time. |
| `created_by` | string or null | yes | Actor if known; otherwise null with issue record if material. |

No name or other public personal identifier is required. A unit is permitted only where evidence independently supports one individual death. One unit represents exactly one death. Do not create a unit from an aggregate count or a synthetic allocation remainder.

## 2. Count-cohort record — `record_type: count_cohort`

ID: `cohort_id`, prefix `coh_`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `count_cohort`. |
| `cohort_id` | string | yes | Stable opaque prefixed UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `quantity` | integer | yes | Positive integer only. |
| `basis` | string | yes | Source-supported explanation of group/count basis. |
| `evidence_refs` | array[string] | yes | Claim or source-link references supporting the group quantity. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `created_by` | string or null | yes | Actor if known. |
| `supersedes_cohort_id` | string or null | yes | Prior cohort explicitly replaced by reassessment; null for original cohort. |

A cohort is not a collection of synthetic person IDs. A cohort split/merge/quantity change creates new records with explicit lineage and evidence; it never edits the old cohort. A death cannot be represented in both an individual unit and a cohort. Where identities are partially known, individually supported units and a non-overlapping residual cohort are separate.

**Open constraint:** exact machine-checkable representation of overlap across cohorts and individual units requires an explicit membership/partition model. Until that model is selected, any record set where overlap cannot be ruled out is a validation blocker, not presumed valid.

## 3. Scope-decision record — `record_type: scope_decision`

ID: `decision_id`, prefix `sdec_`. Authoritative append-only JSONL sidecar proposed at `fatality-ledger/scope_decisions.jsonl`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `scope_decision`. |
| `decision_id` | string | yes | Stable opaque `sdec_` UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `status` | enum | yes | `pending` or `adjudicated`; no record means `not_assessed`. |
| `allocation_coverage` | enum or null | yes | `complete` or `incomplete` when decision exists; null only when there is no decision projection. |
| `documented_deaths_at_decision` | integer or null | yes | D snapshot; non-negative integer if established, null only if provenance is unavailable and a blocker is recorded. |
| `documented_deaths_evidence_ref` | string or null | yes | Exact evidence-ledger state/revision reference; null only with blocker. |
| `decided_at` | string | yes | Timestamp of decision, RFC 3339 with offset only if supported. |
| `rationale` | string | yes | Explicit reasoned disposition. |
| `evidence_refs` | array[string] | yes | Claim/claim-source evidence refs relevant to the decision. |
| `allocations` | array[object] | yes | Explicit allocation records; may be empty only where no quantity is yet allocated and status/coverage explain why. |
| `supersedes_decision_id` | string or null | yes | Prior decision for this incident; null for first decision. |
| `recorded_by` | string or null | yes | Actor identifier if known. |

### Allocation object

| Field | Type | Required | Contract |
|---|---|---:|---|
| `allocation_id` | string | yes | Stable opaque `alloc_` UUID. |
| `disposition` | enum | yes | `accepted`, `excluded`, `pending`. |
| `quantity` | integer | yes | Positive integer; zero prohibited. |
| `basis` | string | yes | Reason for this allocation. |
| `evidence_refs` | array[string] | yes | Supporting claims/source links. |
| `fatality_unit_refs` | array[string] | yes | Supported unit IDs, empty only when allocation is cohort-based or identity is not established. |
| `cohort_refs` | array[string] | yes | Supported cohort IDs, empty only when allocation is unit-based or no cohort is established. |

### Scope-decision invariants

- Complete coverage: sum of accepted + excluded + pending allocations equals the D snapshot exactly.
- Incomplete coverage: allocated sum must not exceed D; positive remainder is derived as `unallocated_quantity = D - allocated_sum`; never persisted as an allocation or disposition.
- D=0 is permitted only with a traceable zero-D evidence snapshot; allocation array must be empty and coverage complete. This is a proposed edge-case rule requiring maintainer confirmation.
- A equals the sum of accepted quantities in the current valid decisions only. Pending, excluded and unallocated quantities never contribute.
- Current projection must point to the unique terminal decision for that incident and agree with its allocations/status/coverage.
- Supersession chains are per incident, acyclic and unbranched.
- A complete decision cannot contain a null D snapshot. An incomplete decision with unknown D cannot pass allocation arithmetic and is a migration/certification blocker.
- Unit/cohort links must resolve and must not double-count. If allocation cardinality cannot be demonstrated, block rather than infer.

## 4. Historical P checkpoint — `record_type: p_checkpoint`

ID: `checkpoint_id`, prefix `pchk_`. Proposed path: `fatality-ledger/public-minimum/checkpoints.jsonl`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `p_checkpoint`. |
| `checkpoint_id` | string | yes | Stable opaque `pchk_` UUID. |
| `published_at` | string or null | yes | Actual publication timestamp with supported precision; null if unknown. |
| `published_date` | string or null | yes | Date-only publication evidence where only date is known; preserve precision. |
| `as_of_date` | string or null | yes | Explicit data cutoff date where known. |
| `displayed_total` | integer | yes | Actual P value published; non-negative integer. |
| `method_ref` | string or null | yes | Exact method/version reference where known. |
| `publication_evidence_refs` | array[string] | yes | URL/commit/archive/artifact references proving the publication. |
| `opening_carry_forward_quantity` | integer or null | yes | Only if explicitly documented; null means unknown, not zero. |
| `opening_carry_forward_evidence_refs` | array[string] | yes | Evidence for opening carry-forward; empty if unknown. |
| `reconciliation_status` | enum | yes | `reconciled`, `partially_reconciled`, `legacy_unallocated`. |
| `reconciliation_note` | string | yes | Explains composition and known gaps. |
| `created_at` | string | yes | Ledger recording time. |
| `created_by` | string or null | yes | Actor if known. |

Checkpoint total is the historical publication fact. It is never recalculated from current A or from an incomplete composition. A partially reconciled checkpoint preserves the displayed total and separately identifies supported incident contributions and aggregate/unallocated amounts. Unknown opening composition is null/unknown, never fabricated zero.

## 5. Incident-level P contribution — `record_type: p_contribution`

ID: `pcon_` + UUID. One record links one incident to one specific checkpoint.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `p_contribution`. |
| `contribution_id` | string | yes | Stable opaque `pcon_` UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `checkpoint_id` | string | yes | Exact published checkpoint. |
| `incremental_quantity` | integer or null | yes | Supported contribution in the identified checkpoint transition; null if unknown. If known, non-negative. |
| `cumulative_quantity` | integer or null | yes | Supported total incident membership at this checkpoint; null if unknown. If known, non-negative. |
| `membership_status` | enum | yes | `included`, `partially_included`, `excluded`, `indeterminate`, `unreconciled`. |
| `evidence_refs` | array[string] | yes | Exact publication/claim evidence supporting each known quantity and membership status. |
| `prior_contribution_id` | string or null | yes | Prior contribution for same incident at preceding checkpoint, if linked. |
| `rationale` | string | yes | Explains the membership and quantity evidence or uncertainty. |
| `created_at` | string | yes | Ledger creation timestamp. |

Incremental and cumulative quantities are independent facts and may each be unknown. Never infer either from the other, D, A, event dates, residual arithmetic or a later total. A cumulative quantity is not added again as a new contribution. Excluded is not the same as unknown; indeterminate is not encoded as included zero; unreconciled is not an exclusion.

## 6. P checkpoint transition — `record_type: p_transition`

ID: `ptrans_` + UUID. A transition connects two consecutive published checkpoints where the source history supports that relationship.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `p_transition`. |
| `transition_id` | string | yes | Stable opaque `ptrans_` UUID. |
| `from_checkpoint_id` | string | yes | Preceding published checkpoint. |
| `to_checkpoint_id` | string | yes | Succeeding published checkpoint. |
| `transition_type` | enum | yes | `addition`, `withdrawal`, `public_correction`. |
| `quantity` | integer or null | yes | Non-negative quantity if evidenced; null if unexplained/unknown. Do not encode withdrawal as a negative addition. |
| `incident_contribution_refs` | array[string] | yes | Incident contributions supported for this transition; may be empty where aggregate/unallocated. |
| `aggregate_component_quantity` | integer or null | yes | Explicit aggregate/unallocated/unattributed component only where evidenced; null if unknown. |
| `publication_evidence_refs` | array[string] | yes | Evidence of the actual before/after publication and transition. |
| `rationale` | string | yes | Explains transition and unresolved portions. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `supersedes_transition_id` | string or null | yes | Explicit replacement/correction lineage; never overwrite. |

Transitions preserve both checkpoint totals. They are not required to explain the entire arithmetic difference if evidence is insufficient. No incident is invented to balance a transition. Transition ordering must follow the actual publication sequence; missing or ambiguous intermediate checkpoints are blockers to asserting consecutiveness.

## 7. Timing assertion — `record_type: timing_assertion`

ID: `time_` + UUID. Proposed path: `fatality-ledger/timing_assertions.jsonl`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `timing_assertion`. |
| `timing_assertion_id` | string | yes | Stable opaque `time_` UUID. |
| `subject_type` | enum | yes | `incident`, `fatality_unit`, `count_cohort`, `source`, `claim`, `scope_decision`, `p_checkpoint`. |
| `subject_id` | string | yes | Exact ID matching subject_type. |
| `temporal_role` | enum | yes | `event_time`, `death_time`, `source_publication_time`, `retrieval_time`, `ledger_recording_time`, `accepted_contribution_effective_time`, `p_publication_time`. |
| `value_kind` | enum | yes | `date`, `datetime`, `interval`, `unknown`. |
| `date_value` | string or null | yes | ISO date only for date precision. |
| `datetime_value` | string or null | yes | RFC 3339 with explicit offset only when supported. |
| `interval_start` | string or null | yes | Start endpoint only where interval evidence exists. |
| `interval_end` | string or null | yes | End endpoint only where interval evidence exists. |
| `original_wording` | string or null | yes | Source's original temporal wording if preserved. |
| `evidence_refs` | array[string] | yes | Source-version/claim references supporting assertion. |
| `supersedes_timing_assertion_id` | string or null | yes | Prior assertion explicitly corrected; null for first. |
| `recorded_at` | string | yes | Ledger recording timestamp. |
| `recorded_by` | string or null | yes | Actor if known. |

Exactly one value representation is active according to `value_kind`: date uses `date_value`; datetime uses `datetime_value`; interval uses both endpoints; unknown has all value fields null. Interval endpoints must be ordered and use compatible precision. Conflicting assertions remain separate; correction appends a new assertion and links the prior one. Timing never establishes identity, attribution, scope or P membership. No injury field or injury cohort exists.

## 8. Open design points and validation blockers

- The precise cohort partition/membership model needed to prove no overlap between individual units and cohorts is unresolved.
- Allocation-to-unit/cohort cardinality and whether mixed unit/cohort references may coexist in one allocation require a formal rule.
- D=0 edge-case behavior above is proposed and requires maintainer approval before implementation.
- P checkpoint arithmetic for aggregate/unallocated components needs exact invariants without forcing unknowns to zero.
- P transition direction/quantity semantics for withdrawals and corrections need approved machine-readable representation; this tranche does not infer signed arithmetic.
- Timing interval inclusivity, open-ended intervals, and multi-zone ambiguity need explicit rules.
- Stable ID namespace/UUID generation, concurrency and append-only enforcement require implementation-level controls.

Affected contracts remain provisional until these points are resolved and encoded in executable schemas/fixtures. Decision 32 remains FAIL / NOT YET COMPLETE.

## 9. Explicit non-actions

No production records, IDs, sidecars, JSON Schema, validators, migrations, exports or public pages are created or changed. No scope adjudication, D/A/P recalculation, A certification, historical P reconstruction, PR merge or release is authorized.
