# P1 v2 migration contract — maintainer decision log

**Date:** 21 December 2026  
**Related proposal:** `P1-V2-MIGRATION-CONTRACT-PROPOSED-2026-12-21.md`  
**Review status:** In progress. This log records only decisions explicitly confirmed by the maintainer in conversation. It does not authorize implementation, migration or publication.

## Decision 1 — preservation requirements

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: adopt the preservation requirements in sections 2–3 of the proposed migration contract.

This approval confirms that v2 must preserve, without silent loss or reinterpretation:

- incident identity, source evidence and documented-death history;
- the independent meanings and provenance of D, A and P;
- current scope decisions, including partial, excluded and unresolved allocations;
- historical public-minimum checkpoints as published, including aggregate-only and unreconciled composition;
- dates, corrections, revision history and reasons for changes;
- unknowns, disagreements and evidence gaps as such.

The maintainer also approved the explicit safeguard that historical P checkpoints must not be recalculated from current A, and that legacy fields whose meaning cannot yet be represented safely must retain their original value and provenance rather than be discarded or reinterpreted.

**Boundary:** This is approval of preservation principles only. It does not approve the proposed representation/schema, the P1 decision-record addendum, any A calculation, canonical data edits, migration, validator changes, or public release.

## Decision 2 — three-layer architecture and explicit quantity-allocation model

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: adopt the three-layer separation proposed in section 4:

1. **Evidence ledger:** incident identity, source evidence, documented-death history (D), and revisions.
2. **Current adjudication:** explicit accepted, excluded and pending quantities, with the current accepted contribution (A) derived from the adjudication.
3. **Publication history:** dated, append-only records of the public minimum (P) as it was actually published, including the checkpoint's incident-level attribution where known and aggregate-only or unreconciled components where not.

The maintainer approved keeping current adjudication separate from historical publication membership. A current acceptance must not be retroactively treated as proof that the death appeared in an earlier P checkpoint; nor may an uncertain historical attribution be forced into an incident-level assignment.

**Boundary:** This approves the logical separation and explicit allocation principle only. It does not approve exact field names, identifiers, nullability, versioning, sidecar serialization, schema implementation, canonical edits, migration, validator changes, or publication.

## Decision 3 — P1 evidence constraints as migration inputs

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: adopt section 5 of the proposed migration contract as binding migration inputs, retaining the reviewed row-level crosswalks, source audit trail, evidence boundaries and qualifications.

The approved constraints include:

- Nine original candidates: D=53 across the nine incidents; eight genuinely partial incidents and one fully included incident (Nova Vodolaha). Their P-included portions total 39, while 14 remain outside P through the P=609 checkpoint. These are incident-level sums across different last-defensible evidence boundaries, not a single checkpoint subtotal.
- Two historical P-membership indeterminacies: Kyiv, 8 October, and Bilenke, 12 November. Neither may be converted into a confirmed inclusion or exclusion.
- A separate Kyiv Sviatoshynsky, 2 December incident-attribution issue, which is not a third historical P-membership indeterminacy. Its existing disposition must not be reassigned during migration.
- The P=421→609 bridge: 91 transition rows, with valid additive transitions totalling +188; withdrawn and overlapping summary rows are not additive.
- All nine source-supported event-date corrections, preserving original and corrected dates, evidence and revision identities. They do not themselves change D, A or P.
- Other unresolved or bounded findings, including the Izium 5 December pending-scope case, the unresolved initial-record attribution flag and checkpoint-composition limitations.

The legacy export's A=53 label is not a certified v2 accepted-contribution result. This P audit must not become an A adjudication.

**Boundary:** This approval accepts the audit findings as migration constraints. It does not authorize changing canonical data, resolving open cases by assumption, certifying A, implementing migration or publishing revised totals.

## Decision 4 — prohibited-inference rules as hard migration constraints

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: adopt all 15 prohibitions in section 7 of the proposed migration contract as hard constraints on both migration code and manual migration decisions.

In particular, migration must not interchange D, A and P; certify legacy A by relabelling; infer scope or historical P membership from silence, dates, chronology appearance, current A or aggregate arithmetic; convert unknown, pending, indeterminate or missing values into zero; allocate aggregate increments without incident-specific evidence; manufacture fatality-unit identities; duplicate incidents for delayed deaths; rewrite historical checkpoints; discard source/revision history; or change canonical totals and public outputs as a side effect of conversion.

Any result requiring a prohibited inference must be stopped, flagged for human review and left unmigrated or explicitly unresolved. No exception is permitted merely to make migration complete.

**Boundary:** This approves the prohibition rules as migration constraints. It does not approve schema implementation, migration execution, canonical edits, validator changes or publication.

## Decision 5 — required migration reports and dry-run fixtures

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: require all ten reports in section 8 and all minimum dry-run fixtures before any canonical migration begins.

The reports must account for source pins and baselines; incident identity preservation; revision classification; all 61 null effective dates; the nine partial-inclusion candidates; historical P checkpoints; indeterminacies and exceptions; delayed-death timing; independent before/after D, A and P arithmetic; and compatibility with existing public paths, exports, Ladder inputs and validators.

The dry-run must cover the specified partial/full inclusion, legacy A=53, P indeterminacies, attribution exception, Izium pending scope, event-date corrections including Kamianske, delayed death, null-date dispositions, aggregate-only checkpoints and non-destructive publication corrections. Each fixture must assert both the state to preserve and the prohibited inference it must catch.

No canonical migration may begin until every report is complete, reviewed and its exceptions explicitly accounted for.

**Boundary:** This approves the reports and dry-run fixtures as mandatory pre-migration gates. It does not authorize migration, schema implementation, canonical edits, validator changes or publication.

## Decision 6 — separate schema, audit, migration, validator and release gates

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: keep the stages and approval boundaries in section 10 separate:

1. P1 decision record and proposed addendum approval.
2. Migration-contract approval.
3. Exact v2 schema and sidecar-design approval.
4. Completion and review of read-only migration reports and dry-run fixtures.
5. Separate approval of a migration plan with reversible snapshot and exact source pin.
6. Separate, reviewable implementation PRs for schema, migration and validators.
7. Independent reconciliation of D, A and every P checkpoint.
8. Explicit release approval before exports or public-facing outputs are regenerated.

Approval of one stage does not imply approval of the next. In particular, approval of this contract does not approve the P1 addendum, certify A, authorize schema implementation, authorize canonical migration, or authorize publication.

**Boundary:** This approves the governance and approval sequence only. It does not authorize any implementation, migration, validator change, merge or release.

## All six maintainer decisions recorded

Decisions 1–6 are approved within the boundaries stated above. The proposal remains subject to the separate P1 addendum, exact schema, migration-plan, implementation, reconciliation and release approvals.


## Decisions 7–10 — deterministic identities, revision preservation and creation provenance

**Status: APPROVED by maintainer, 22 December 2026. Design approvals only.**

### Decision 7 — source identity derivation

Approve namespace UUID `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`. Derive each source identifier as `src_` followed by the lowercase canonical UUIDv5 of the exact legacy `source_id` UTF-8 string. Do not trim, normalize, case-fold, canonicalize URLs or deduplicate by URL. Distinct legacy source IDs remain distinct even when URL values repeat.

### Decision 8 — revision annotation identity derivation

Approve namespace UUID `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`. Derive each annotation identifier as `rann_` followed by the lowercase canonical UUIDv5 of the exact pair `(legacy incident_id, legacy revision_id)`. Encode the pair as a compact two-element JSON array, in that order, with UTF-8 output, no whitespace and no Unicode normalization. The array ordinal is not part of the identity key.

### Decision 9 — complete raw revision-history preservation

Approve one raw-preservation annotation candidate for each of the 375 source `revision_history` elements, including initial rows and the nine separately crosswalked event-date corrections. Preserve the original source-array position as zero-based `legacy_revision_index`. This is a preservation boundary only: it does not classify revision semantics, change P, or authorize annotation-ID allocation or record generation.

### Decision 10 — v2 creation provenance

Approve setting v2 record creation time from the actual UTC migration-transaction commit time and creator from the authenticated migration principal. Never copy the legacy revision timestamp into v2 creation time. Preserve the legacy timestamp only in its raw legacy capture. If the authenticated principal is unavailable, fail closed rather than inventing an actor.

**Boundary for Decisions 7–10:** These approvals settle design defaults only. They do not authorize production ID allocation, target-record generation, migration execution, canonical-ledger changes, PR merge, schema freeze, release or publication.



## Decision 11 — residual revision disposition in migration review register

**Status: APPROVED by maintainer, 22 December 2026. Review-register scope only.**

Approve applying the 48 proposed dispositions in `p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv` to the migration review register:

- 42 initial-history rows are preserved as initial records without semantic revision classification.
- Six later revisions retain the proposed row-level dispositions: two same-incident toll updates, two delayed deaths under their original incident dates, one same-incident recovery reconciliation, and one site-attribution/manual-type-review case.

The proposal CSV records `MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY` for all 48 rows. The detailed approval boundary and validation requirements are in `p1-audit/RESIDUAL-REVISION-DISPOSITION-APPROVAL-2026-12-22.md`.

**Boundary:** This approval applies only to the migration review register. It does not change the canonical source register, canonical ledger, incident records, source records or revision history. It does not change D, A or P, allocate production IDs, generate target records, authorize migration, freeze schemas, merge a PR, release or publish. All 48 source-register status fields remain `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION`. The nine event-date corrections remain separate.


## Proposal package — 22 December 2026 (not maintainer decisions)

### Incident target-ID allocation recommendation

A separate proposal recommends one-time opaque UUIDv4 allocation for the 291 incident entities in a separately authorized all-or-nothing transaction. The exact IDs would be persisted in the committed identity crosswalk; all replays would reuse that manifest. This avoids deriving primary IDs from legacy incident strings, URLs, descriptions or row order. The architecture approval does not approve this specific allocation policy. Status: DESIGN POLICY APPROVED by maintainer 2026-12-22; zero IDs allocated.

Document: `P1-V2-INCIDENT-TARGET-ID-ALLOCATION-POLICY-2026-12-22.md`.

### Nine event-date correction representation recommendation

A separate proposal recommends an explicit two-node `event_time` assertion chain for each of the nine source-reviewed corrections: original date assertion, then corrected date assertion superseding it. This yields 18 planned assertions and nine active corrected dates. The public-minimum effective dates remain unchanged and distinct from event dates. The proposal checker and synthetic tests are read-only and create no target records. Status: DESIGN POLICY APPROVED by maintainer 2026-12-22; no timing assertion IDs or target records generated.

Document: `P1-V2-EVENT-DATE-CORRECTION-TIMING-ASSERTION-PROPOSAL-2026-12-22.md`.

These two design policies are now approved by the maintainer. They do not approve any of the 50 field mappings, authorize actual ID allocation, generate target records, freeze schemas, execute migration, or authorize production writes. D=666, P=616 through Dec 21 (cumulative history PARTIAL), and A=NOT_COMPUTED remain separate and unchanged.
