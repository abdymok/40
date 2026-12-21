# P1 v2 schema-design decision log

**Status:** Active schema-design decisions; separate from the approved migration-contract decision log.  
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Related proposal:** `P1-SCHEMA-V2-DESIGN-RECONCILED-PROPOSED-2026-12-21.md`

This log records explicit maintainer decisions on technical schema choices. Approval of a design choice does not approve the complete schema, production sidecars, canonical data edits, migration, validators, merge or publication. Those remain separate gates.

## Decision 1 — authoritative scope-decision history

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Store scope-decision history in an append-only JSONL sidecar at the proposed path `fatality-ledger/scope_decisions.jsonl`. This sidecar is the authoritative history. Each incident record carries a pointer to its current decision (proposed field `scope_adjudication.current_decision_id`) and a readable current allocation projection (proposed field `scope_adjudication.allocations` and associated status/coverage fields).

**Rules:**
- A decision receives a stable unique ID and records its incident ID, decision timestamp, rationale, evidence references and, when applicable, the ID of the decision it supersedes.
- Existing decisions are never edited in place or deleted. A revised adjudication is a new appended decision.
- The incident-level current pointer and allocation projection are a convenient current view, not a competing authority. They must correspond exactly to the referenced current decision.
- Validators must check unique IDs, incident references, supersedes-chain integrity, and agreement between the incident projection and the authoritative decision record.
- No decision, allocation or identity may be inferred merely to complete a record; the approved migration prohibitions continue to apply.

**Scope boundary:** This approves the storage architecture only. The exact JSON property names, record schema, identifier format, validation details and final path remain subject to approval of the complete schema. No production `scope_decisions.jsonl` file, canonical incident-field change, validator or migration is authorized by this decision.


## Decision 2 — incomplete allocation representation

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** A complete adjudication must account for all documented deaths (D) through explicit accepted, excluded and pending allocations whose quantities sum exactly to D. An incomplete adjudication records only supported allocations and exposes the remaining quantity as `unallocated_quantity`.

**Rules:**
- `unallocated_quantity` is a derived remainder when allocation coverage is incomplete; it is not a disposition.
- Unallocated quantity is neither accepted, excluded nor pending. It must not be silently assigned to any disposition to make the arithmetic appear complete.
- Allocated quantities may not exceed D. Complete coverage must sum exactly to D; incomplete coverage must expose the remainder explicitly.
- Unallocated, pending and excluded quantities do not contribute to A. A includes only explicitly accepted quantities in valid current adjudications.
- Validators must enforce the arithmetic and preserve the distinction between incomplete coverage and an explicit pending allocation.

**Scope boundary:** This approves the logical semantics only. Exact field names, requiredness, validation implementation and production migration remain subject to complete schema approval and later gates. No canonical records or validators are changed by this decision.


## Remaining schema decisions

The following remain open and require separate explicit approval:

3. P checkpoint representation: settle how checkpoint-level aggregate carry-forward and incident-level inclusion assessments are represented without turning unknown membership into zero.  
4. P contribution granularity: confirm whether contributions record per-checkpoint increments, cumulative incident membership, or both with explicit semantics.  
5. Reassessment model: decide whether reassessment and public correction are one event type with a correction flag or separate linked event types.  
6. Timing granularity: decide whether timing cohorts are embedded in incidents or held in a sidecar, and specify precision/timezone requirements.  
7. Revision normalization: approve vocabulary only after the 69-row mapping and all nine typed event-date corrections are cross-referenced; do not infer kinds from numeric changes.  
8. Schema versioning/compatibility: define v1/v2 validation period, additive-field policy, migration IDs and rollback strategy.  
9. Identity policy: define when fatality-unit IDs are permitted and how count-based cohorts are represented without synthetic identities.  
10. A calculation scope: specify treatment of pending and incomplete allocations, and ensure no A total is labelled certified until every required adjudication and validation gate is passed.

**Next gate:** continue schema review one decision at a time. The reconciled schema remains a proposal until the complete schema is explicitly approved.
