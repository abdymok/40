# P1 v2 foundational arithmetic resolution proposal

**Date:** 21 December 2026  
**Branch:** p1-v2-schema-reconciled-2026-12-21  
**Status:** D=0 AND PARTITION DESIGN DIRECTION APPROVED — SPECIFICATION REVISION REQUIRED; P CHECKPOINT/TRANSITION RULES REMAIN PROPOSALS

This document converts open points in field-level specification tranche 2 into explicit rules and acceptance cases. The maintainer has approved §§2–3 as the basis for the next specification revision. §§4–5 remain proposals and are not approved schema contracts. This approval does not change production data, D/A/P values, validators or public outputs.

## 1. Governing distinctions

1. **D** is the documented-death quantity at a specifically identified evidence-ledger snapshot. It is not a claim that the true total number of deaths is known.
2. **A** is the sum of accepted quantities in current valid scope decisions. It is not inferred from D, P or a residual.
3. **P** is the actual historical public minimum displayed at a particular publication checkpoint. It is not recalculated from current D or A.
4. Unknown is not zero. A derived remainder is not a person, cohort, allocation, incident contribution or disposition.
5. Arithmetic can verify supplied quantities; it cannot establish identity, evidentiary sufficiency, cohort disjointness or factual truth.

## 2. D=0 — proposed exact rule

### 2.1 Meaning

D=0 means: **the identified evidence-ledger snapshot documents zero deaths for the incident at the stated cutoff and under the stated scope**.

It does not mean that the incident caused no deaths in reality, that no later evidence can emerge, or that an unknown quantity is zero. D=0 must never be inferred merely because no fatality-unit or cohort records have yet been created.

### 2.2 Required evidence and state

A D=0 snapshot is admissible only when all of the following are present:

- an exact evidence-ledger snapshot/revision reference;
- incident identity and the scope/cutoff represented by that snapshot;
- a reasoned basis for the zero documented quantity, with relevant source/claim review references;
- no unresolved positive-quantity claim within that same snapshot that would make D unknown or greater than zero;
- an issue reference if evidence coverage is materially incomplete or a potentially relevant positive claim remains unresolved.

If evidence cannot distinguish zero from unknown, D is null/unknown and arithmetic is blocked. Do not use D=0 as a default.

### 2.3 Partition and scope-decision consequences

For a supported D=0 snapshot:

- create a count_partition with documented_deaths_snapshot 0;
- fatality_unit_refs and cohort_refs are empty arrays;
- coverage is complete;
- partition_status may be confirmed only when the zero-D evidence basis is accepted; otherwise the partition remains provisional or blocked;
- the derived component total is 0; it is not a separately entered quantity;
- a current scope decision may be adjudicated with allocation_coverage complete, the same D snapshot and an empty allocations array;
- no zero-quantity allocation is created;
- A is 0 only as the empty sum of accepted allocations in that valid, complete, adjudicated decision. No independent A value is entered or inferred from an absent decision;
- no P value or P membership follows from D=0.

A pending decision, missing evidence snapshot, blocked partition or unknown D does not qualify for this zero case.

### 2.4 Validator behavior

Pass only if all required references and zero-D conditions are satisfied. Fail or block if D=0 is paired with any unit/cohort component, any allocation, incomplete coverage, an unresolved positive-quantity claim or a missing evidence snapshot. An empty partition without the evidence basis is not a valid zero-D proof.

## 3. Count partition and allocation cardinality — clarification

The partition proposal in tranche 2 §10 is retained, with these clarifications:

- The terminal non-superseded partition is the sole current component universe for an incident. Historical partitions are not additive.
- Every component contributes exactly its declared quantity: one per fatality unit, the positive integer quantity per cohort.
- The partition component total is derived from its unique component references; it is never separately entered.
- A confirmed complete partition must equal its D snapshot. A confirmed incomplete partition may represent a supported subset no greater than D; its unrepresented remainder is derived and remains unallocated.
- Evidence, not distinct IDs or arithmetic, establishes pairwise disjointness. If overlap cannot be ruled out, the partition is blocked.
- Each component is allocated at most once in the current scope decision. A cohort is indivisible for allocation; an evidence-supported split requires new cohort records and a successor partition.
- Every allocation quantity equals the sum of its typed component references. All components within one allocation share its disposition.
- Complete allocation coverage requires a confirmed complete partition, every component allocated exactly once, and the sum of allocations equal to D.
- Incomplete allocation coverage may leave whole components and/or a partition remainder unallocated. Neither receives a disposition or contributes to A.

A zero-D partition is the explicit empty-partition exception in §2; it is not a loophole allowing arbitrary empty partitions to pass.

## 4. P checkpoint composition — proposed reconciliation contract

### 4.1 Historical total

displayed_total remains the exact integer shown at the checkpoint. Never rewrite it to make a composition equation balance. Never recompute it from current D or A.

### 4.2 Composition components

For a checkpoint with a recoverable composition, represent separately:

- incident-level cumulative contributions supported at that checkpoint;
- any explicitly evidenced aggregate/unallocated/unattributed quantity;
- an opening carry-forward component only where the historical starting composition explicitly requires it and the baseline is evidenced.

Proposed additional p_checkpoint fields:

| Field | Type | Contract |
|---|---|---|
| aggregate_unallocated_quantity | non-negative integer or null | Explicit non-incident component at this checkpoint; null means unknown, not zero. |
| aggregate_unallocated_evidence_refs | array[string] | Evidence for the aggregate/unallocated quantity; empty only where quantity is unknown and the reason is recorded. |
| composition_note | string | Explains known components, unknown components and the basis for reconciliation status. |

opening_carry_forward_quantity remains nullable. It must not be populated merely by copying the preceding checkpoint total. Use it only for an explicitly documented opening component that is not already represented by incident cumulative contributions or the aggregate/unallocated component.

### 4.3 Reconciliation states

- **reconciled:** every composition component is known, evidence-linked and non-overlapping, and the sum of the opening component (if applicable), incident cumulative contributions and aggregate/unallocated component equals displayed_total exactly. A genuine zero component must be explicit and supported; null cannot stand in for zero.
- **partially_reconciled:** at least one component is supported, but one or more components remain unknown or the known composition does not account for the displayed total. Preserve the displayed total; do not assign the unexplained difference to an incident.
- **legacy_unallocated:** the historical displayed total is preserved but its composition cannot be reconstructed to a useful component level. Do not fabricate an opening component, incident contribution or aggregate quantity to force a balance.

A reconciliation status concerns composition evidence, not whether the historical publication occurred. Publication proof and composition proof remain distinct.

### 4.4 Arithmetic rule

Only a reconciled checkpoint may claim a complete composition equation. A partially_reconciled or legacy_unallocated checkpoint may retain known components, but unknowns remain null and the difference is not converted into a persisted component or incident allocation.

No component can appear twice under different labels. An amount represented as an incident cumulative contribution cannot also be counted in aggregate/unallocated quantity or opening carry-forward.

## 5. P transition direction and quantity — proposed exact rule

### 5.1 Represent magnitude and direction separately

Retain transition_type and quantity, and add a required direction field with values: increase, decrease, no_net_change, unknown.

quantity is a non-negative **magnitude**, never a signed delta. Null means the magnitude is unknown.

| transition_type | direction | quantity | Meaning |
|---|---|---:|---|
| addition | increase | positive integer or null | P increases by the evidenced magnitude; null if magnitude is unknown. |
| withdrawal | decrease | positive integer or null | P decreases by the evidenced magnitude; null if magnitude is unknown. |
| public_correction | increase | positive integer or null | Correction increases the displayed total. |
| public_correction | decrease | positive integer or null | Correction decreases the displayed total. |
| public_correction | no_net_change | 0 | Correction changes attribution/composition but not the displayed total. |
| public_correction | unknown | null | Correction is evidenced, but its net direction/magnitude is not established. |

No addition or withdrawal may use zero quantity. no_net_change is reserved for an evidenced public correction that changes composition or attribution without changing the published total. A null quantity must never be treated as zero.

### 5.2 One transition record represents one typed movement

A transition record represents one evidenced addition, withdrawal or public correction between the identified consecutive checkpoints. Multiple records may connect the same checkpoint pair when evidence supports multiple distinct movements. Do not combine opposite directions into one net addition or withdrawal.

incident_contribution_refs identify only incident contribution records supported for that movement. aggregate_component_quantity is the evidenced non-incident part of that same movement. Unknown or unattributed movement remains unknown; it is not allocated to an incident.

### 5.3 Transition composition

Add a required composition_status with values complete, partial or unreconciled:

- **complete:** event magnitude is known and fully represented by incident contribution references plus its aggregate component; all component quantities are known and their sum equals the event magnitude.
- **partial:** some components are known, but the event or its composition is not fully explained; known components are preserved and the remainder is not assigned.
- **unreconciled:** evidence does not support a reliable component breakdown or direction/magnitude.

For complete, an explicitly known zero aggregate component is represented as 0, not null. For partial or unreconciled, unknown component quantities remain null. No residual is created as a synthetic contribution.

### 5.4 Checkpoint-pair arithmetic

For two consecutive published checkpoints, the observed total delta is the succeeding displayed_total minus the preceding displayed_total. It is a comparison of two published facts, not an instruction to rewrite either one.

The transition set is fully reconciled only when:

- all movements between those checkpoints are represented;
- every movement has known direction and magnitude;
- each movement's composition is complete;
- the signed sum of movement magnitudes (increase positive, decrease negative, no-net-change zero) equals the observed total delta.

If any movement is unknown, omitted, partially composed or disputed, the pair remains partially reconciled/unreconciled. Do not manufacture an incident contribution or silently treat the unexplained difference as zero.

A future machine-readable implementation should give the checkpoint pair one explicit reconciliation record/status rather than duplicate a pair-level status inconsistently across individual transition records. That record is not yet specified by this proposal.

## 6. Proposed acceptance fixtures

These are fixture specifications, not executed tests.

| Fixture ID | Scenario | Expected result |
|---|---|---|
| DZERO-001 | D=0; exact evidence snapshot; no unresolved positive claim; empty confirmed complete partition; empty adjudicated complete allocation list | PASS; derived A=0 from the empty accepted set; no P inference |
| DZERO-002 | D=0 but evidence snapshot missing | BLOCK |
| DZERO-003 | D=0 but unresolved positive-quantity claim remains | BLOCK; D must remain unknown or be reassessed from evidence |
| DZERO-004 | D=0 with a fatality unit or cohort reference | FAIL |
| DZERO-005 | D=0 with any allocation, including quantity zero | FAIL |
| DZERO-006 | D is null/unknown and empty partition is submitted as complete | BLOCK |
| PART-017 | Complete confirmed partition with no components and D=0, satisfying DZERO-001 | PASS |
| PART-018 | Empty partition with D>0 | FAIL |
| ALLOC-017 | D=0, valid empty complete partition and empty adjudicated allocation set | PASS |
| ALLOC-018 | D=0 with a zero-quantity allocation | FAIL; no allocation is allowed |
| PTRANS-001 | Addition with increase and positive magnitude | PASS |
| PTRANS-002 | Withdrawal with decrease and positive magnitude | PASS |
| PTRANS-003 | Addition marked decrease | FAIL |
| PTRANS-004 | Withdrawal encoded as negative quantity | FAIL |
| PTRANS-005 | Public correction increases total | PASS |
| PTRANS-006 | Public correction decreases total | PASS |
| PTRANS-007 | Public correction with no net total change, quantity 0 and composition evidence | PASS |
| PTRANS-008 | Public correction with unknown direction and null quantity | PASS as unreconciled; cannot pass arithmetic reconciliation |
| PTRANS-009 | Null quantity treated as zero in pair arithmetic | FAIL |
| PTRANS-010 | Complete event composition with component sum unequal to event magnitude | FAIL |
| PTRANS-011 | Partial transition with known components and unassigned remainder | PASS as partial; remainder is not a synthetic component |
| PTRANS-012 | Fully reconciled transition set whose signed movement sum equals observed checkpoint delta | PASS |
| PTRANS-013 | Transition set claims reconciled but signed movement sum differs from observed delta | FAIL |
| PTRANS-014 | Multiple additions and withdrawals between same consecutive checkpoints; signed sum matches observed delta | PASS |
| PCHK-001 | Reconciled checkpoint whose known, non-overlapping composition equals displayed total | PASS |
| PCHK-002 | Partially reconciled checkpoint with unknown aggregate quantity | PASS as partial; unknown remains null |
| PCHK-003 | Null aggregate quantity silently treated as zero to claim reconciled | FAIL |
| PCHK-004 | Incident cumulative contribution duplicated in aggregate/unallocated component | FAIL |
| PCHK-005 | Legacy-unallocated checkpoint preserves displayed total without invented composition | PASS as legacy_unallocated |

Every fixture must include stable input IDs, synthetic/non-production marking, expected validation code/reason and fixture version. No fixture may use real production records or change D/A/P.

## 7. Decisions and matters still requiring maintainer approval

This proposal recommends the rules above but does not silently convert them into approved schema decisions. Maintainer approval is still required for:

1. the evidence threshold and snapshot representation for D=0;
2. the empty confirmed partition and empty complete allocation semantics;
3. the additional checkpoint aggregate/unallocated composition fields and reconciliation equation;
4. the direction and composition fields for P transitions;
5. the checkpoint-pair transition reconciliation contract and whether it is a separate record family.

Until approved and translated into JSON Schema and executable fixtures, tranche 2 remains provisional and Decision 32 remains FAIL / NOT YET COMPLETE.

## 8. Non-actions

No canonical records, production data, D/A/P values, source claims, scope decisions, historical P checkpoints, validators, exports, public pages, migration or release have been changed. No implementation or production authorization is implied.


## 9. Additional structural blocker for P transition composition

The direction/magnitude rules above do not, by themselves, define how a transition's total is decomposed across several incident contributions and an aggregate component. A list of contribution references plus one aggregate quantity is insufficient if individual referenced contributions do not carry the exact movement quantity for that transition.

Before a transition may be marked composition_status complete, the schema must therefore define an explicit transition-component structure that, for each component, records:

- whether it is an incident component or aggregate/unallocated component;
- the exact incident and checkpoint-contribution reference when applicable;
- the component's own direction and non-negative magnitude;
- evidence references for that component;
- how corrections that reclassify membership without changing the displayed total represent offsetting increases and decreases.

A public correction may contain both increases and decreases whose net is zero. A single top-level no_net_change/quantity 0 must not erase those underlying movements. Until component-level quantities and correction reclassification are specified, the validator must not claim a fully reconciled transition composition merely because the top-level checkpoint delta balances.

This is an explicit blocker for the P-transition schema, not a reason to infer or fabricate component quantities.
