# V2 FIELD-LEVEL SPECIFICATION — TRANCHE 2 (PROPOSED)
**Date:** 21 December 2026  
**Status:** PROPOSAL ONLY — NOT IMPLEMENTED OR APPROVED FOR PRODUCTION  
**Companion:** `P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-1-PROPOSED-2026-12-21.md`

This tranche specifies proposed fields and invariants for fatality units, count cohorts, scope decisions/allocations, historical P checkpoints/contributions/transitions and timing assertions. It implements no records and changes no D/A/P values.

## 1. Fatality-unit record — `record_type: fatality_unit`

ID: `fatality_unit_id`, prefix `funit_`. Add required `partition_id` (`part_` ID) identifying the partition in which this unit is first introduced.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `fatality_unit`. |
| `fatality_unit_id` | string | yes | Stable opaque prefixed UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `evidence_refs` | array[typed_reference] | yes | One or more references to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
| `created_at` | string | yes | Ledger creation time, distinct from event/death time. |
| `created_by` | string or null | yes | Actor if known; otherwise null with issue record if material. |

No name or other public personal identifier is required. A unit is permitted only where evidence independently supports one individual death. One unit represents exactly one death. Do not create a unit from an aggregate count or a synthetic allocation remainder.

## 2. Count-cohort record — `record_type: count_cohort`

ID: `cohort_id`, prefix `coh_`. Add required `partition_id` (`part_` ID) identifying the partition in which this cohort is first introduced.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `count_cohort`. |
| `cohort_id` | string | yes | Stable opaque prefixed UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `quantity` | integer | yes | Positive integer only. |
| `basis` | string | yes | Source-supported explanation of group/count basis. |
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
| `partition_id` | string | yes | Exact `part_` partition in which this cohort is first introduced. |
| `created_at` | string | yes | Ledger creation timestamp.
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
| `count_partition_id` | string | yes | Exact current `part_` partition for this decision. |
| `status` | enum | yes | `pending` or `adjudicated`; no record means `not_assessed`. |
| `approval_status` | enum | yes | `approved` or `not_approved`; adjudicated status alone is not approval. | 
| `approved_at` | string or null | yes | Approval timestamp; required when approved. | 
| `approved_by` | string or null | yes | Explicit approving actor/authority; required when approved. | 
| `approval_ref` | evidence_locator or typed reference or null | yes | Exact approval evidence/reference; required when approved. | 
| `allocation_coverage` | enum or null | yes | `complete` or `incomplete` when decision exists; null only when there is no decision projection. |
| `documented_deaths_at_decision` | integer or null | yes | D snapshot; non-negative integer if established, null only if provenance is unavailable and a blocker is recorded. |
| `documented_deaths_evidence_ref` | string or null | yes | Exact evidence-ledger state/revision reference; null only with blocker. |
| `decided_at` | string | yes | Timestamp of decision, RFC 3339 with offset only if supported. |
| `rationale` | string | yes | Explicit reasoned disposition. |
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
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
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
| `component_refs` | array[typed component reference] | yes | Non-empty array. Each object has exactly `component_type` (`fatality_unit` or `count_cohort`) and `component_id` with the matching `funit_` or `coh_` namespace. |

### Scope-decision invariants

- Complete coverage: sum of accepted + excluded + pending allocations equals the D snapshot exactly.
- Incomplete coverage: allocated sum must not exceed D; positive remainder is derived as `unallocated_quantity = D - allocated_sum`; never persisted as an allocation or disposition.
- D=0 is permitted only with a traceable zero-D evidence snapshot; allocation array must be empty and coverage complete. This is a proposed edge-case rule requiring maintainer confirmation.
- A equals the sum of accepted quantities in the current valid decisions only. For A certification, the decision must be adjudicated and explicitly approved; its bound partition must be confirmed. Pending, excluded and unallocated quantities never contribute.
- Current projection must point to the unique terminal decision for that incident and agree with its allocations/status/coverage.
- Supersession chains are per incident, acyclic and unbranched.
- An approved decision must be adjudicated and carry approved_at, approved_by and approval_ref. A pending or not_approved decision is not eligible for A certification. A complete decision cannot contain a null D snapshot. An incomplete decision with unknown D cannot pass allocation arithmetic and is a migration/certification blocker.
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
| `publication_evidence_refs` | array[evidence_locator] | yes | Exact external locators for the actual publication artifact(s); each item follows §13.4. |
| `opening_carry_forward_quantity` | integer or null | yes | Only if explicitly documented; null means unknown, not zero. |
| `opening_carry_forward_evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link` records supporting the opening carry-forward; each item has exactly `record_type` and `record_id`. |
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
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
| `prior_contribution_id` | string or null | yes | Prior contribution for same incident at preceding checkpoint, if linked. |
| `rationale` | string | yes | Explains the membership and quantity evidence or uncertainty. |
| `created_at` | string | yes | Ledger creation timestamp. |

Incremental and cumulative quantities are independent facts and may each be unknown. Never infer either from the other, D, A, event dates, residual arithmetic or a later total. A cumulative quantity is not added again as a new contribution. Excluded is not the same as unknown; indeterminate is not encoded as included zero; unreconciled is not an exclusion.

## 6. P checkpoint transition — `record_type: p_transition`

ID: `transition_id`, prefix `ptrans_`. One immutable transition links consecutive checkpoints in one publication series. It records P arithmetic and lineage; it is not a release-authorization or publication-attempt record.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `p_transition`. |
| `transition_id` | string | yes | Globally unique immutable `ptrans_` UUID. |
| `publication_series_id` | string | yes | Explicit identity of the one P publication series. |
| `from_checkpoint_id` | string | yes | Exact predecessor checkpoint. |
| `to_checkpoint_id` | string | yes | Exact successor checkpoint. |
| `transition_type` | enum | yes | `addition`, `withdrawal`, `reattribution`, `correction`; must agree with total/component movements. |
| `idempotency_key` | string | yes | Immutable key scoped to publication series and predecessor checkpoint. |
| `signed_total_delta` | integer | yes | Positive adds to P; negative withdraws; zero leaves total unchanged. |
| `component_deltas` | array[object] | yes | Explicit signed component movements; each row identifies component kind, optional incident contribution, signed integer or unknown quantity, evidence and rationale. |
| `composition_status` | enum | yes | `complete`, `partial`, `unknown`. |
| `publication_evidence_refs` | array[evidence_locator] | yes | Exact external locators for relevant before/after public artifacts; each follows §13.4. |
| `rationale` | string | yes | Explains the transition and unresolved portions. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `created_by` | string or null | yes | Actor if known. |
| `supersedes_transition_id` | string or null | yes | Explicit correction lineage; never overwrite or reuse the prior ID/key. |

The successor checkpoint total equals predecessor total plus signed delta and is non-negative. A predecessor has at most one accepted successor in a publication series. Identical canonical content replayed with the same idempotency key returns the original result; changed content under that key is a conflict. Stale/missing predecessors, out-of-order transitions, duplicate application and competing successors are rejected or quarantined for explicit reconciliation. When composition is complete, known component deltas sum exactly to the total. Partial/unknown composition preserves known movements and an explicit unknown/unallocated residual; it is not forced to balance. A zero total delta with reattribution requires evidenced offsetting component movements; a zero delta without component movements is a no-change transition, not reattribution. A correction is a new transition with explicit lineage.

Decisions 143–145 separately govern authorization, release transaction commit, recovery and audit. This transition schema does not itself assert that a checkpoint was publicly released.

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
| `evidence_refs` | array[typed_reference] | yes | References to `source_version`, `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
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


## 10. Proposed partition and allocation-cardinality addendum (maintainer review required)

This addendum resolves the two foundational open points in §§2–3 as a concrete proposal. It is not an approved schema decision and must not be treated as production authority until the maintainer accepts or revises it.

### 10.1 Count partition — new record family

Proposed record type: `count_partition`; stable opaque ID prefix `part_`.

A count partition is a versioned, incident-specific statement of the mutually exclusive components used to represent the incident's documented-death count at one identified D snapshot. It is the machine-checkable boundary between individual fatality units, non-overlapping count cohorts and any documented but not yet represented remainder.

Proposed fields:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `count_partition`. |
| `partition_id` | string | yes | Stable opaque `part_` UUID. |
| `incident_id` | string | yes | Existing incident ID. |
| `documented_deaths_snapshot` | integer or null | yes | Non-negative D snapshot; null only if unavailable and a blocker is recorded. |
| `fatality_unit_refs` | array[string] | yes | Distinct unit IDs included in this partition. |
| `cohort_refs` | array[string] | yes | Distinct cohort IDs included in this partition. |
| `coverage` | enum | yes | `complete` or `incomplete`. |
| `partition_status` | enum | yes | `provisional`, `confirmed`, `blocked`, `superseded`. |
| `partition_basis` | string | yes | Explicit explanation of why components are mutually exclusive and collectively account for the represented quantity. |
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |
| `supersedes_partition_id` | string or null | yes | Prior partition for this incident; null for first. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `created_by` | string or null | yes | Actor if known. |

Partition invariants:

1. Every referenced unit and cohort exists, belongs to the same incident and is included at most once in the partition. The combined unit/cohort reference set is unique.
2. Each unit contributes exactly one. Each cohort contributes its declared positive integer quantity. Component total is derived, never independently entered.
3. The partition's components must be evidenced as pairwise disjoint. Distinct IDs do not prove distinct deaths. If evidence cannot establish non-overlap, status is `blocked`; the validator must not infer disjointness from different IDs, dates, names, source rows or arithmetic.
4. A component may belong to only one non-superseded partition for an incident. A replacement partition supersedes the previous partition; historical partitions remain immutable and are not summed together. Reuse of an unchanged component in a successor partition is permitted only as explicit carry-forward with preserved identity and no concurrent active membership.
5. For `coverage=complete`, D must be known and the derived component total must equal the D snapshot exactly. For `coverage=incomplete`, D must still be known and the component total must not exceed D; the unrepresented remainder is derived as D minus component total and is not a unit, cohort, allocation or disposition. If D is unknown, the partition is blocked from arithmetic validation.
6. A partition is `confirmed` only when the evidence supports both the component quantities and their non-overlap. `provisional` preserves a proposed partition without certifying disjointness; `blocked` prevents downstream allocation/certification; `superseded` is historical only.
7. Splitting, merging or changing a cohort quantity creates new cohort record(s) and a successor partition with explicit lineage and evidence. Existing cohort/partition records are never edited in place. A split is permitted only where evidence supports the new components as mutually exclusive; otherwise it remains blocked.

### 10.2 Fatality-unit and cohort membership

Add `partition_id` to each fatality-unit and count-cohort record as the partition in which that component is first introduced. The authoritative current membership is resolved through the incident's terminal non-superseded partition, not by independently summing every historical unit/cohort record. Successor partitions may carry forward unchanged components by reference. A unit or cohort is not silently copied into two concurrent active partitions.

A cohort is an indivisible count component for scope allocation. If evidence supports different dispositions for portions of one cohort, the cohort must first be replaced by evidenced, mutually exclusive subcohorts in a successor partition. Do not split a cohort by arithmetic alone, create synthetic identities, or allocate the same cohort quantity twice.

### 10.3 Scope-decision link and allocation cardinality

Add required `count_partition_id` to each scope-decision record. Its D snapshot must equal `documented_deaths_snapshot` in that partition. A decision cannot be adjudicated against a provisional or blocked partition; it may remain pending while partition evidence is unresolved.

Decision 148 approves replacing the two potentially co-present allocation reference arrays with one typed component reference set:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `allocation_id` | string | yes | Stable opaque `alloc_` UUID. |
| `disposition` | enum | yes | `accepted`, `excluded`, `pending`. |
| `quantity` | integer | yes | Positive integer, exactly equal to the referenced component total. |
| `component_refs` | array[object] | yes | Non-empty; each object has `component_type` (`fatality_unit` or `count_cohort`) and `component_id`. |
| `basis` | string | yes | Reason for this disposition. |
| `evidence_refs` | array[typed_reference] | yes | References to `claim` or `claim_source_link`; each object contains exactly `record_type` and `record_id`. |

Allocation invariants:

1. One allocation may contain one or more components, but every component in that allocation receives the same disposition. A unit contributes one; a cohort contributes its full declared quantity. Mixed unit/cohort references are permitted in one allocation only if all components share that disposition and their quantities sum exactly to `quantity`.
2. A component is assigned at most once across all allocations in one current scope decision. Duplicate component references, including a unit/cohort reference repeated under a different disposition, fail validation.
3. A cohort cannot be partially allocated. Different dispositions within a formerly single cohort require an evidence-backed cohort split and successor partition before adjudication.
4. An allocation may reference only components in the decision's `count_partition_id`. It may not reference the derived unrepresented remainder of an incomplete partition.
5. Complete allocation coverage requires a confirmed, complete partition; every partition component assigned exactly once; no unrepresented remainder; and the allocation quantity sum equal to D. Incomplete coverage may leave whole partition components unallocated and/or retain the partition's derived unrepresented remainder, but allocated quantity cannot exceed D. Neither remainder is assigned a disposition or included in A.
6. A is the sum of quantities in accepted allocations only. No quantity is inferred from a component count, residual or unallocated remainder.
7. Superseding a scope decision does not mutate its historical partition or allocations. A changed component partition requires a new partition and a new scope decision referencing it.

### 10.4 Required validator and fixture behaviour

Positive cases: a complete partition with individually evidenced units; a mixed partition of units and a residual cohort with evidence of disjointness; a successor partition carrying forward unchanged components; separate allocations by disposition over distinct components; one same-disposition allocation containing both units and cohorts.

Negative/blocking cases: duplicate component in one partition; one component in two concurrent active partitions; overlapping cohorts despite different IDs; unit/cohort overlap; partition component total above D; complete partition total below/above D; unknown D used for arithmetic; allocation component outside its partition; duplicate allocation reference; cohort quantity split across dispositions without a new evidenced partition; allocation quantity unequal to referenced component total; allocation against an unrepresented remainder; complete allocation coverage against an incomplete/provisional/blocked partition.

The fixture plan must assert both the expected pass/fail result and the exact blocked/error reason. No fixture creates a synthetic person ID or fills an unknown remainder.

### 10.5 Decisions deliberately left open

This addendum originally left the D=0 edge case open. The maintainer subsequently approved the D=0 and count-partition/allocation rules in the linked foundational arithmetic resolution proposal as the basis for the next specification revision. Exact JSON Schema syntax, UUID generation, append-only storage enforcement, actor authority and concurrency controls remain design/implementation work. This approval does not authorize migration, production implementation, A certification or release.


## 11. Foundational arithmetic decision package (proposal)

A decision-ready proposal now details the D=0 evidence rule, empty-partition/empty-allocation semantics, P checkpoint composition reconciliation, P transition direction/magnitude and proposed fixture cases:

- [P1 v2 foundational arithmetic resolution proposal](P1-V2-FOUNDATIONAL-ARITHMETIC-RESOLUTION-PROPOSAL-2026-12-21.md)

This package is **not yet an approved amendment**. The open items in §8 remain open until the maintainer accepts or revises the proposed rules. It introduces no production authority, JSON Schema, executable validator or migration permission.


## 12. Approved design direction — D=0 and count partition

**Maintainer approval recorded 21 December 2026.** The following rules are approved as the basis for the next specification revision; they are not yet an executable schema or validator contract.

1. D=0 is valid only for an identified evidence-ledger snapshot, incident, scope and cutoff, with a reasoned evidence basis and no unresolved positive-quantity claim that makes D unknown or greater than zero. Absence of unit/cohort records is not evidence of zero.
2. If the evidence cannot distinguish zero from unknown, D remains null/unknown and arithmetic is blocked.
3. A supported D=0 snapshot has an empty confirmed complete count partition: no fatality-unit or cohort components, and a derived component total of zero. The evidence basis is mandatory.
4. A current scope decision may be adjudicated with complete allocation coverage and an empty allocation list only against that valid zero-D snapshot and partition; it still requires explicit approval before A certification. No zero-quantity allocation is created.
5. A=0 follows only as the empty sum of accepted allocations in that valid, complete, adjudicated and approved decision. It is not inferred from missing decisions, missing records or D alone.
6. For non-zero partitions, each component is counted once; evidence must establish disjointness. Each component is allocated at most once in the current decision. Cohorts remain indivisible unless evidence supports successor cohorts and a successor partition. Unrepresented remainders remain unallocated and receive no disposition.
7. A confirmed complete partition equals its D snapshot. Incomplete coverage may represent only a supported subset; no remainder is turned into a synthetic unit, cohort or allocation.

Normative field definitions, nullability, reference namespaces, validation codes and JSON Schema must now be completed against these approved rules. P checkpoint composition and P-transition arithmetic remain unresolved and are not approved by this decision.


## 13. Decision 129 — typed reference representation

The maintainer approved Decision 129 on 21 December 2026. Fixed-target reference fields use simple ID strings with strict namespace and record-family validation. Fields that may target multiple record families use typed objects with exactly `record_type` and `record_id`; mixed-family reference arrays use typed objects consistently. Validators reject untyped values in multi-family fields, unknown/forbidden types, type/namespace mismatch, dangling or cross-release references, and duplicate logical references. No heuristic type inference from prefixes is allowed. For publication-time records, `subject_ref` is fixed to `source` and `evidence_refs` fixed to `claim_source_link`, so both remain strings with strict target checks. Tranche-2 evidence arrays that allow either claims or claim-source links must use typed objects unless narrowed to one target family. This approval governs specification/schema/fixture work only; it does not authorize production changes, migration, validator deployment, D/A/P changes, merge or release.


## 13. Decision 129 — field-level application of typed references

For every multi-family reference object in this tranche, the serialized shape is exactly:

```json
{ "record_type": "claim", "record_id": "clm_<canonical-uuid>" }
```

Allowed `record_type` values are enumerated by the individual field contract; `record_id` must carry the matching namespace and resolve to that record family in the same pinned dataset. Arrays may contain multiple allowed families but every item uses this object shape. Duplicate logical references are rejected even if represented with different JSON object key order. Fields narrowed to one family remain simple ID strings.

### 13.1 Evidence arrays changed by this decision

- Fatality-unit, count-cohort, scope-decision, allocation and count-partition evidence arrays that accept claims and claim-source links now use `array[typed_reference]` with the allowed types stated in each field row.
- The timing-assertion evidence array for publication time remains `array[string]` because its sole target is `claim_source_link`.
- `documented_deaths_evidence_ref` remains a fixed-target string; its exact record family/revision namespace must be named in the final field contract.
- `method_ref` remains a fixed-target string to the method/version family.
- `incident_contribution_refs` remains a fixed-target string array to incident-contribution records.

### 13.2 External publication locators are not record references

Fields named `publication_evidence_refs` and similar external artifact/URL/commit/archive locator collections are not record-family references. Decision 129's `record_type`/`record_id` object must not be misapplied to URLs or external locator strings. These require a separately specified typed locator object (for example, locator kind plus exact locator value and optional immutable artifact digest); exact allowed kinds, integrity and schema remain open. They must not be treated as a generic ID reference array.

### 13.3 Validation invariants

1. Every typed record reference has exactly two keys: `record_type`, `record_id`.
2. The record type is allowed by the containing field, and ID prefix and resolved record type agree.
3. All targets resolve within the same pinned dataset/release.
4. Duplicate logical references are rejected.
5. No coercion from a string to a typed reference, no mixed object/string array and no inference by prefix is allowed for multi-family fields.
6. A fixed-target string field rejects a typed object, even if its record type is otherwise valid.

### 13.4 Decision 130 — external evidence locator object

**Maintainer approval: 21 December 2026.** External artifacts are not ledger record references. A field containing external publication/artifact locators MUST use an `evidence_locator` object, never a bare string and never a `record_type`/`record_id` object.

The proposed object has exactly these fields:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `locator_type` | enum | yes | One of `url`, `git_commit`, `archive_object`, `artifact`. This identifies locator form, not source credibility. |
| `locator_value` | string | yes | Exact locator as captured; preserve URL spelling and commit/object identifier exactly. No silent canonicalization or URL rewriting. |
| `content_digest` | string or null | yes | SHA-256 digest of exact retained bytes in lowercase hexadecimal; null if bytes were not retained or digest is unavailable. Never hash a URL string and label it a content digest. |
| `captured_at` | timestamp or null | yes | Time the artifact bytes or locator were captured/recorded, with explicit UTC offset; null if unknown. This is not publication time. |
| `source_version_id` | string or null | yes | Fixed-target `source_version` ID when the artifact is the retained version of a source; null otherwise. |

No additional keys are allowed in this v0.1 proposal. `locator_type` controls syntax checks: `git_commit` requires a repository commit identifier; `url` requires an absolute URL; `archive_object` and `artifact` require a stable exact object/artifact locator. Exact grammar, URL policy, allowed digest algorithms beyond SHA-256, timestamp precision and object-store naming remain to be frozen in the consolidated locator registry. If a URL points to mutable content, the URL alone does not identify immutable bytes; retain a snapshot and digest where possible.

`content_digest` proves byte identity only, not authenticity, publisher identity, truth or evidentiary support. A locator's existence never proves a claim. Claim support still requires a claim-source link to an exact source version and precise locator, or another explicitly defined evidence relationship. `source_version_id`, when non-null, MUST resolve to the same pinned dataset/release and to the source represented by the artifact. It is a fixed-target string, not a typed-reference object.

The two `p_checkpoint.publication_evidence_refs` and `p_transition.publication_evidence_refs` fields are arrays of `evidence_locator` objects. `p_checkpoint.opening_carry_forward_evidence_refs` remains an array of typed ledger references to claims or claim-source links; it is not an external locator field. Any additional external-locator field discovered in the field catalogue MUST use the same object contract. This approval governs schema, reference-graph and fixture work only; it does not authorize production changes, migration, validator deployment, D/A/P changes, merge or release.

## 14. Publication attempt and authorization verification — `record_type: publication_attempt`

ID: `publication_attempt_event_id`, prefix `pubatt_`. This is an append-only event stream. Each event is immutable; an attempt's state is reconstructed from its ordered events. A `p_transition` records P arithmetic and lineage only and never implies that publication was attempted or completed.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `publication_attempt`. |
| `publication_attempt_event_id` | string | yes | Unique immutable `pubatt_` UUID per event. |
| `attempt_id` | string | yes | Stable opaque identifier shared by all events in one attempt. |
| `event_sequence` | integer | yes | Positive, strictly increasing within the attempt. |
| `supersedes_event_id` | string or null | yes | Immediately preceding event in this attempt; null for first event. |
| `publication_series_id` | string | yes | Exact publication series. |
| `checkpoint_id` | string | yes | Exact checkpoint proposed for release. |
| `transition_id` | string or null | yes | Exact P transition associated with this checkpoint where applicable. |
| `release_action` | enum | yes | `publish`, `correct`, `retract`. |
| `artifact_identity` | string | yes | Exact immutable identity/version of the staged or released artifact. |
| `artifact_sha256` | string | yes | SHA-256 digest of exact artifact bytes, lowercase hexadecimal. |
| `attempt_state` | enum | yes | `prepared`, `committed`, `failed`, `aborted`, `ambiguous`. `not_started` is represented by no prepared event. |
| `authorization_verification` | object or null | yes | Exact action/series/checkpoint/artifact-bound verification; null only before authorization evaluation, never sufficient for commit. |
| `authorization_verification.actor_or_authority_ref` | string | conditional | Actor or authority reference; no secret material. |
| `authorization_verification.policy_version` | string | conditional | Policy in force at verification/commit. |
| `authorization_verification.authorization_ref` | string | conditional | Grant/authorization reference; not a token or credential. |
| `authorization_verification.verified_at` | timestamp | conditional | Verification time with explicit offset. |
| `authorization_verification.outcome` | enum | conditional | `authorized`, `denied`, `expired`, `revoked`, `out_of_scope`, `unverifiable`. |
| `durable_release_id` | string or null | yes | Durable public release identity; required for committed event, null otherwise. |
| `committed_at` | timestamp or null | yes | Durable commit time; required for committed event, null otherwise. |
| `failure_or_recovery_note` | string or null | yes | Explains failed/aborted/ambiguous outcome or recovery. |
| `recorded_at` | timestamp | yes | Event recording time. |
| `recorded_by` | string or null | yes | Recording actor if known. |

Semantic validation requires event sequence continuity, previous-event linkage, stable attempt context, no illegal state regression, exact authorization binding, and committed-only durable release identity/time. A committed event must have successful authorization verification and the complete artifact digest. Failed/prepared/aborted events cannot advance the public release pointer. Ambiguous attempts are quarantined. The current public release pointer changes only at the durable commit point. Replays cannot create a second commit for the same attempt/artifact. Later revocation does not rewrite commit-time authorization history; any response is a new authorized event. This schema does not prescribe the identity provider, role hierarchy, quorum, separation of duties, hosting or transaction technology.


## Decision 148 — approved partition/allocation contract

Decision 148 approves §§10.1–10.4 as normative. The count-partition record is append-only; non-overlap requires evidence, not merely distinct IDs. Scope decisions bind to one partition. Allocation references use `component_refs` only; the earlier separate `fatality_unit_refs` and `cohort_refs` arrays are superseded. Complete/incomplete allocation and D=0 rules follow Decision 148 and §12. The partition's derived remainder is never persisted or allocated.
