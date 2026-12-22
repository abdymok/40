# P1 v2 schema completeness review and requirements traceability

21 December 2026  
Branch: `p1-v2-schema-reconciled-2026-12-21`  
Scope: design review only; no implementation, migration or canonical-data changes.

## 1. Executive finding

**Result: NOT COMPLETE — not yet ready to declare the v2 schema implementation-ready or to pass Decision 32.**

The reconciled proposal preserves the core architecture and most approved principles, and Decisions 1–32 are present in the decision log. However, several decisions still have only principle-level coverage; multiple approved record families have no physical record contract; the proposal has unresolved internal wording conflicts; and the existing completeness audit contains conclusions that predate Decisions 15–32.

The proposal is ready for a structured field-level specification pass. It is not yet a complete schema specification. This review therefore records the gaps and the work required to close them. It does not authorize coding or migration.

## 2. Status definitions

- **specified** — the proposal identifies the authoritative record/field/relationship and gives the necessary semantics and constraints for the requirement at the current design level.
- **provisionally_specified** — the record family or rule is identified, but required fields, nullability, enum/state transitions, relationship cardinality or validation details remain open.
- **blocked** — finalization depends on a required source/evidence cross-reference or a separate approval not yet completed.
- **not_yet_specified** — the approved requirement has no adequate physical record contract or acceptance rule in the proposal.

These statuses assess design coverage, not whether any production data exists or whether migration has been run.

## 3. Decision-to-requirement traceability matrix

| Decision | Requirement ID | Approved requirement mapped to | Proposal location / current representation | Status | Gap or next action |
|---:|---|---|---|---|---|
| 1 | R-SD-01 | Append-only authoritative scope-decision history; incident pointer/projection; supersession | §5.2; `scope_decisions.jsonl`; Decision 21 record contract | provisionally_specified | Define complete JSON Schema, ordering/current-decision selection, projection semantics and supersession validation. |
| 2 | R-ALLOC-01 | Positive accepted/excluded/pending allocations; complete/incomplete coverage; derived unallocated remainder | §5.2; Decisions 14 and 21 | provisionally_specified | Define exact allocation schema, zero-D edge cases, identity-link cardinality and derivation (never independently author) of remainder. |
| 3 | R-PCHK-01 | Immutable actual P checkpoint total distinct from composition; aggregate/unallocated carry-forward | §5.3; checkpoint sidecar proposal | provisionally_specified | Define checkpoint, composition component and reconciliation-status records; preserve unknown opening composition. |
| 4 | R-PCON-01 | Separate incremental contribution and cumulative incident membership | §5.3; Decision 36 | provisionally_specified | Define exact record/JSON fields, IDs, checkpoint ordering, evidence links, unknown-value representation, correction linkage, aggregate interaction and validation against double counting or unsupported derivation. |
| 5 | R-REASS-01 | Internal reassessment separate from public correction | §5.4; Decisions 5 and 16 | provisionally_specified | Define two distinct immutable record schemas and links; remove duplicated correction authority from reassessment payload. |
| 6 | R-TIME-01 | Separate timing sidecar preserving source precision and temporal categories | §5.5; Decisions 6 and 37 | provisionally_specified | Define timing assertion/cohort records, event categories, point/interval semantics, source wording, precision and timezone representation. |
| 7 | R-REV-01 | Additive revision annotation; 318-row evidence crosswalk reconciled; semantic mapping remains unapproved for migration | §6; Decision 19; 318-row map, review-status register and separate nine-date crosswalk | provisionally_specified | Crosswalk is complete and report-preparation-only approval is recorded. Independently review row-level evidence and mapping rationale; specify annotation fields, provenance and validation. No migration approval is implied. |
| 8 | R-VERS-01 | Explicit v2 envelope; v1 preserved and parallel validation; pinned reversible migration | §7; Decision 11; contract §9 | provisionally_specified | Define exact version identifiers and per-record schema selection; keep migration ID, rollback mechanics and v1 retirement in separate migration plan. |
| 9 | R-ID-01 | Evidence-backed individual fatality units; count cohorts; no overlap or synthetic identities | §5.2; Decisions 9, 13 and 22 | provisionally_specified | Define unit/cohort JSON shapes, identity evidence threshold, reference cardinality and split/merge lineage validation. |
| 10 | R-A-01 | A derived only from explicit accepted quantities; certification separate from numeric A | §5.2; Decision 20 | provisionally_specified | Define certification record, incident-universe completeness, transitions, blocker links and approval evidence. |
| 11 | R-ENV-01 | Every v2 record has schema version, record type and stable opaque type-prefixed UUID | Decision 11; Decision 21/22 examples | provisionally_specified | Publish complete prefix registry and exact UUID syntax/uniqueness scope; cover all new record families, including source versions, claims, issues and mapping/review records. |
| 12 | R-SRC-01 | Stable source IDs; original URL, wording and available provenance; source facts distinct from D/A/P | §5.1; Decision 12 | provisionally_specified | Define source-record schema, required/optional metadata, source-to-claim links and missing-metadata representation. |
| 13 | R-FUNIT-01 | Individual-unit and cohort semantics; no overlap; evidence-supported partial identification | §5.2; Decisions 13 and 22 | provisionally_specified | Complete unit/cohort fields, allocation linkage, evidence thresholds and lineage rules. |
| 14 | R-SD-STATE | not_assessed/pending/adjudicated state semantics; complete/incomplete coverage | §5.2; Decision 14 | provisionally_specified | Reconcile the projection-only `not_assessed` state with the authoritative decision record, whose status is only pending/adjudicated; define all valid combinations. |
| 15 | R-PCHK-02 | Actual published total, publication evidence, incremental and cumulative membership | §5.3; Decision 15 | provisionally_specified | Complete checkpoint and contribution contracts; no unsupported checkpoint membership or inferred increments. |
| 16 | R-PTRANS-01 | Immutable checkpoints; typed additions/withdrawals; separate public correction | §5.4; Decisions 16 and 38 | provisionally_specified | Define transition record types, direction/quantity semantics, from/to checkpoint links, evidence and correction publication linkage. |
| 17 | R-PROV-01 | Exact publication evidence, wording, provenance and reproducibility | §5.3; Decision 17 | provisionally_specified | Define publication-evidence object and artifact/version/hash fields; only record hashes/snapshots actually obtained. |
| 18 | R-TIME-02 | Distinct event, publication, retrieval, ledger and P-checkpoint times; no invented precision/timezone | §5.5; Decisions 18 and 37 | provisionally_specified | Place all timing assertions in the approved sidecar; define precision/offset/unknown rules and links to incident, unit, cohort, source and decision. |
| 19 | R-REV-02 | Revision/correction taxonomy and immutable supersession; preserve legacy values | §6; Decision 19; reconciled row-level semantic proposal | provisionally_specified | Evidence crosswalk is complete; report-preparation-only approval is recorded. Exact annotation record, state transitions, supersession links and validators remain to be specified. Proposed kinds are not approved for migration. |
| 20 | R-ACERT-01 | not_calculated/provisional/blocked/certified A state machine and certification evidence | Decision 20; §5.2 general A calculation | provisionally_specified | Define certification record fields, source pin, universe, reviewer/authority, blockers and recertification triggers. |
| 21 | R-SD-REC-01 | Exact scope-decision/allocation record contract and D snapshot provenance | §5.2; Decision 21 | provisionally_specified | Translate approved field list to JSON Schema; define D snapshot reference, evidence/claim refs, nullable fields and projection agreement. |
| 22 | R-FUNIT-REC-01 | Fatality-unit and count-cohort record envelopes, IDs, incident/evidence links, quantities | §5.2; Decision 22 | provisionally_specified | Define exact fields, identity-link cardinality, count basis and non-overlap/lineage validators. |
| 23 | R-CLAIM-01 | Claim-level propositions and claim-to-source passage/location links | Decisions 23 and 34; claim and source-link record family approved at principle level | provisionally_specified | Define exact claim/link fields, IDs, proposition vocabulary, source-version cardinality, source locator, decision/unit/cohort links, conflict grouping and supersession validation. |
| 24 | R-SRCVER-01 | Immutable source versions and auditable correction/retraction/snapshot history | Decisions 24 and 33; source/source-version separation now approved at principle level | provisionally_specified | Define exact source-version schema, version lineage/deduplication, snapshot/hash availability, multi-condition publisher state and exact claim/decision version links. |
| 25 | R-STATUS-01 | Explicit multi-condition source status and claim assessment status | Decisions 25 and 35; claim-assessment statuses approved at principle level | provisionally_specified | Define source-condition representation allowing coexistence; define assessment record schema, status transitions, supersession links and evidenced append-only history. |
| 26 | R-EVIDADJ-01 | Evidence assessment does not itself allocate scope or alter A/P | Decision 26; conceptual boundary only | provisionally_specified | Define claim-assessment record and explicit links into decisions; enforce no automatic A/P mutation from claim status changes. |
| 27 | R-ISSUE-01 | Trackable unresolved-case/migration-blocker records with impact and resolution history | Decisions 27 and 39; issue-register semantics approved | provisionally_specified | Add issue register schema, affected-record references, unknown/impact/action, blocker class, evidence, resolution and supersession fields. |
| 28 | R-MAP-01 | Preserve unresolved legacy values; separate proposed mappings with confirmed/provisional/blocked/unmapped status | Decisions 28 and 40; legacy-mapping/exception semantics approved | provisionally_specified | Define legacy-mapping/exception record and link to exact source pin/field/value, evidence, rationale and migration report. |
| 29 | R-RECON-01 | Record-level source-to-target reconciliation, D totals, related records and independent D/A/P sign-off | Decisions 29 and 41; reconciliation-record semantics approved | provisionally_specified | Define reconciliation report/artifact structure, mismatch register, source/target identity links, reviewer and approval evidence. |
| 30 | R-DRYRUN-01 | Pinned non-writing dry run; ten reports; fixtures; fail-closed and deterministic outputs | Proposal §8; contract §8; Decision 30 | provisionally_specified | Define exact report schemas/pass criteria, fixture IDs/expected outputs, config/runtime pinning and deterministic artifact comparison. |
| 31 | R-REVIEW-01 | Independent reviewer, auditable findings, artifact-pinned sign-off; release remains separate | Decisions 31 and 42; review/sign-off record semantics approved | provisionally_specified | Define review/sign-off record, reviewer qualification/independence, authority, finding disposition and material-change invalidation. |
| 32 | R-TRACE-01 | Complete decision-to-requirement traceability and independent completeness gate | Decision 32; this review document | provisionally_specified | Independent reviewer must verify this matrix against the complete proposal and decision log; record formal pass/fail and unresolved exceptions. |
| 33 | R-SRC-VER-01 | Separate stable source identity from append-only source-version/evidence-state records; preserve exact version references | Decision 33; source/source-version principles approved | provisionally_specified | Define JSON fields, ID prefixes, current-version pointer, version identity/deduplication, multi-condition status, content/hash policy, lineage and exact claim/decision links. |
| 34 | R-CLAIM-LINK-01 | Distinct proposition claims linked to exact source versions and source locations; preserve conflicts and supersession | Decision 34; claim and claim-source-link principles approved | provisionally_specified | Define claim/link JSON schemas, ID prefix, proposition vocabulary, locator representation, link cardinality, adjudication references, conflict grouping and supersession rules. |
| 35 | R-CLAIM-ASSESS-01 | Explicit reasoned claim assessments; independent source and claim status; append-only reassessment; no automatic scope/A/P effect | Decision 35; claim-assessment semantics approved | provisionally_specified | Define assessment JSON schema, ID, transition rules, current projection, evidence/rationale and actor fields, timestamps, supersession links, concurrency and validators. |

**Coverage count:** 0 specified; 35 provisionally specified; 0 blocked; 0 not yet specified. The count is a review classification, not a score or approval.

## 4. Record-family inventory reconciliation

The earlier audit's §4 inventory is incomplete against Decisions 23–31. The final schema catalog must include or explicitly classify the following families:

| Record family | Authority / purpose | Required links or boundaries | Current status |
|---|---|---|---|
| Incident/evidence anchor | Existing incident identity, D, legacy fields/revisions | Existing incident ID and source IDs preserved | Existing v1 anchor; v2 envelope/projection contract open |
| Source record and source version | Publisher/source provenance and immutable version history | Stable source ID; version lineage; URL and available retrieval/archive evidence | Not yet specified |
| Claim and claim-source evidence link | Atomic proposition supported/disputed by a source passage | Claim → exact source version/location; multiple claims per source | Not yet specified |
| Claim assessment | Supported/disputed/superseded/unresolved state | Claim and evidence; no direct A/P effect | Not yet specified |
| Scope decision and allocation | Current accepted/excluded/pending allocation | Incident, D snapshot, claims/evidence, units/cohorts, supersession | Provisionally specified |
| Fatality unit | Individually evidenced death | Incident and claim/evidence; no identifying details required | Provisionally specified |
| Count cohort | Supported quantity without individual identities | Incident, source/count basis, quantity; non-overlap with units | Provisionally specified |
| P checkpoint and composition component | Actual historical published P and supported/aggregate composition | Publication evidence; incident contributions; carry-forward and reconciliation status | Provisionally specified |
| P contribution and transition | Incremental/cumulative membership, additions/withdrawals | Checkpoint pair, incident, evidence; no netting/inferred increments | Not yet specified |
| Reassessment and public correction | Separate internal reassessment and public correction events | Prior state/checkpoint, new evidence, correction publication | Provisionally specified |
| Timing assertion/cohort | Source-precision temporal facts | Incident/unit/cohort/source/decision as applicable; distinct temporal roles; conflict and correction lineage | Provisionally specified |
| Revision annotation | Additive normalized interpretation of legacy revision | Exact legacy revision; source crosswalk; provisional/unclassified state | Provisionally specified |
| A certification | Certification state and evidence for numeric A | Pinned dataset, in-scope universe, blockers, independent review | Not yet specified as a record |
| Unresolved issue/blocker | Track unknowns, materiality and resolution | Stable issue ID; affected records; unknown, materiality, gate impact, evidence/action and retained resolution history | Provisionally specified |
| Legacy mapping/exception | Proposed v2 mapping without altering legacy value | Exact source snapshot/file/field/value; separate proposed mapping; evidence/rationale; four explicit statuses; retained review history | Provisionally specified |
| Migration reconciliation report | Record-level source/target reconciliation | Exact source and output pins, mismatches, D/A/P and linked reports | Not yet specified |
| Dry-run run/fixture result | Deterministic, non-writing test execution | Source/config/code pin, report set, fixture outputs and failure state | Not yet specified as a record |
| Independent review/sign-off | Review findings and authority | Reviewer, authority, exact artifacts, dispositions; separate release gate | Not yet specified |

A record family may live in a separate JSONL sidecar or in a governance/report artifact. The final catalog must state which; the absence of a production sidecar is not itself a defect at design stage, but an approved requirement without a defined representation is.

## 5. Contradictions, ambiguities and stale statements found

### 5.1 Scope-decision projection versus authoritative record — RESOLVED IN CLOSURE BATCH 1

Proposal §5.2 now states that `not_assessed` is projection-only, has no authoritative decision record or decision ID, and has an empty allocation projection. `pending` and `adjudicated` refer to authoritative decision records; `decided_at` and `allocation_coverage` are null when no decision exists. Exact allocation cardinality and edge cases remain open for JSON Schema work.

### 5.2 Timestamp precision — RESOLVED IN CLOSURE BATCH 1

Proposal §5.3 now defines `published_at` as precision-preserving: date-only or unknown precision remains so, and a timezone offset is included only when publication evidence supports it. No exact instant or timezone may be manufactured.

### 5.3 Reassessment and correction event boundary — RESOLVED IN CLOSURE BATCH 1

Proposal §5.4 now keeps reassessment findings and evidence in the reassessment record, with only an optional reference to a separate public-correction record. Corrected figures and publication details belong to the distinct correction record. The exact record fields and link cardinalities remain open.

### 5.4 Timing sidecar placement — RESOLVED AT ARCHITECTURAL LEVEL IN CLOSURE BATCH 1

Proposal §5.5 now places all new v2 timing assertions in a separate timing sidecar and requires each assertion to identify its subject and temporal role. Existing v1 `incident_date` and `ledger_effective_at` remain unchanged. Exact sidecar fields and links remain open.

### 5.5 Decision 27 duplicate heading — RESOLVED IN CLOSURE BATCH 1

The decision log's two Decision 27 entries were consolidated into one heading and one approval record, retaining the fuller combined requirements. The proposal's `## 27. Unresolved-case and migration-blocker register` is a numbered subject section; its later `## Decision 27` is the formal approved-decision record. Those are distinct document functions, not duplicate decision numbers.

### 5.6 Stale decision-count statements — RESOLVED IN CLOSURE BATCH 1

Proposal §9 now identifies its first ten items as the original design baseline and explicitly states that Decisions 11–32 are recorded in later sections and the decision log, for 32 approved schema decisions total. The older completeness audit has a superseding-review note directing readers to this full review and marking its earlier ten-/fourteen-decision findings as historical.

### 5.7 Injury wording in migration contract

The migration contract's delayed-death report still says “event/injury/death/report/ledger/A/P timing”, while the schema proposal explicitly prohibits injury tracking and the standing register scope excludes injuries. This is a cross-PR contract wording defect, not permission to add injury fields. It must be corrected through the migration-contract PR's own approval path before the timing report specification is finalized.

## 6. Prohibited-inference and validation coverage

The earlier audit's 15-row prohibited-inference matrix remains a useful policy checklist, but it is not yet an executable validator/fixture specification. Each of the 15 rules must map to: (a) the responsible record/field/relationship, (b) a positive valid fixture where applicable, (c) a negative fixture that must fail, and (d) the expected error or blocked state.

At minimum, preserve these 15 guards:

1. D is never copied to A; A comes only from accepted allocations.
2. A is never copied to P; P comes only from publication checkpoints.
3. Legacy A=53 is never treated as certified v2 A.
4. Partial incidents are not forced wholly in or out.
5. Pending, unknown, indeterminate and unreconciled states are not converted to zero.
6. Null `ledger_effective_at` is not filled by date arithmetic or neighboring dates.
7. P membership is not inferred from event/report date or chronology appearance.
8. P is not inferred from D−P or aggregate arithmetic residuals.
9. Count cohorts do not generate synthetic person IDs.
10. A death cannot overlap an individual fatality unit and a count cohort.
11. A delayed death does not create a duplicate incident.
12. An event-date correction is not treated as a new death or P addition.
13. Reassessment does not mutate a historical P checkpoint.
14. A public correction does not overwrite the original checkpoint.
15. Non-additive/overlapping summary rows are not summed as additions; injury fields/cohorts are not introduced.

The approved Decision 30 fixture set also requires the specific P1 edge cases: partial and full inclusion; both P indeterminacies; Sviatoshynsky attribution exception; Izium pending scope; all nine typed event-date corrections including Kamianske; Zimin delayed death; established-exclusion and unresolved null-date examples; aggregate/partially reconciled checkpoint; and a public correction preserving the original checkpoint.

## 7. Ten migration reports — dependency and readiness check

The ten report titles have now been expanded into proposed row-level output contracts in `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`, with a companion structural JSON Schema at `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json`.

| # | Required report | Logical/output contract | Structural schema | Execution |
|---:|---|---|---|---|
| 1 | Source pin report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 2 | Incident preservation report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 3 | Revision map | specified in proposed report contract | proposed schema branch | NOT RUN |
| 4 | Null effective-date report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 5 | Partial-inclusion report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 6 | Historical P inventory | checkpoint and component row types specified | proposed schema branch | NOT RUN |
| 7 | Indeterminacy/exception report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 8 | Delayed-death timing report | specified in proposed report contract; injury tracking excluded | proposed schema branch | NOT RUN |
| 9 | Before/after arithmetic report | specified in proposed report contract | proposed schema branch | NOT RUN |
| 10 | Compatibility report | specified in proposed report contract | proposed schema branch | NOT RUN |

This advances the ten reports beyond name-only placeholders. It does not certify the report schemas or reports as complete: cross-report arithmetic, source-pin existence, row uniqueness, temporal semantics, controlled-vocabulary pins, exact consumer inventory, stable error codes and executable acceptance checks remain outside the structural JSON Schema and must be implemented and tested. No report has been generated or executed by this specification work.

## 8. Priority closure plan

1. **Resolve document integrity and wording first:** Decision 27 duplicate; stale decision-count text; projection-only `not_assessed`; timestamp precision; reassessment/correction separation; timing-sidecar placement. Separately seek correction of the injury wording in PR #383.
2. **Specify foundational evidence records:** source/source-version, claim, claim-source evidence links, claim assessments and explicit status representation (Decisions 12, 23–26).
3. **Specify core identity and adjudication records:** fatality unit, count cohort, scope decision/allocation and all reference/non-overlap/supersession constraints (Decisions 1, 2, 9, 13, 14, 21, 22).
4. **Specify publication history:** checkpoint, component, incremental/cumulative contribution, transition, withdrawal, reassessment and public correction (Decisions 3–5, 15–17).
5. **Specify timing, revisions and unresolved mappings:** timing sidecar; revision crosswalk is complete but the semantic map remains unapproved; define the revision annotation record and state transitions; complete unresolved issue and legacy mapping records (Decisions 6, 7, 18, 19, 27, 28).
6. **Specify A certification and migration governance artifacts:** certification record, reconciliation report, dry-run/fixture outputs and independent review/sign-off (Decisions 10, 20, 29–31).
7. **Produce JSON Schemas and validator matrix:** requiredness/nullability, enums, formats, relationships, cardinality, arithmetic, append-only rules and all prohibited-inference tests.
8. **Independent completeness review:** reviewer not responsible for sole preparation; record exact proposal/decision-log/matrix SHAs, findings and explicit pass/fail. Only a pass permits preparation of a separate implementation plan.

## 9. Scope and approval status

- This is a read-only design audit of the PR #384 branch and its parent migration-contract proposal.
- No canonical incident data, source records, revisions, D/A/P values, validators, exports, scripts or public pages were changed.
- No migration or dry run was run.
- No schema implementation, validator change, merge, release or publication is authorized.
- PR #384 must remain draft/open until the specification gaps and cross-document issues are resolved and independently reviewed.
- PR #383 remains the separate authority for the migration contract; the injury wording must be addressed there, not silently edited from this schema branch.

**Decision 32 outcome: FAIL / NOT YET COMPLETE.** The traceability matrix is now present, but the independent review, field-level contracts and closure actions above remain outstanding.

## 10. Closure batch 1 — document integrity and semantic wording

The following straightforward document-level findings were corrected on the schema branch and rechecked:

- Scope-decision projection now distinguishes projection-only `not_assessed` from authoritative pending/adjudicated decisions.
- P checkpoint publication time now preserves source-supported precision and timezone information.
- Reassessment and public correction now have separate record boundaries, with only a link from reassessment to a correction record.
- New v2 timing assertions are explicitly assigned to the separate timing sidecar; existing v1 timing fields remain unchanged.
- Duplicate Decision 27 log headings were consolidated into one approval record, preserving the combined requirements.
- Proposal §9 now identifies Decisions 1–10 as the original baseline and acknowledges Decisions 11–32; the earlier completeness audit is explicitly superseded by this review.

The two injury-oriented references in the parent migration contract were corrected on PR #383 and re-fetched with no remaining injury references. This wording correction does not close any field-level schema requirement, revision crosswalk or independent-review gate. Decision 32 remains FAIL / NOT YET COMPLETE.


## 11. Decision 33 — source and source-version coverage update

Decision 33 approves separate source identity and append-only source-version record families. This advances the source/source-version requirements from not yet specified to provisionally specified at the principle/record-family level. Exact JSON contracts and source-version resolution remain open; this does not close claim, claim-source evidence-link or claim-assessment specifications. Updated matrix coverage: 0 specified; 21 provisionally specified; 2 blocked; 10 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE pending field-level contracts and independent review.

## 12. Decision 34 — claim records and source links

Decision 34 approves a distinct claim record family and claim-to-exact-source-version links, with source locators where available, preservation of source wording/quantities, visible conflicts and auditable supersession. Requirement R-CLAIM-01 advances from not yet specified to provisionally specified. Exact schemas, proposition vocabulary, link cardinality, source locators, adjudication references and validation remain open. Claim-status/assessment records are not closed by this decision. Updated matrix coverage: 0 specified; 23 provisionally specified; 2 blocked; 9 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.

## 13. Decision 35 — claim assessments

Decision 35 approves explicit claim-assessment records and the statuses `supported`, `disputed`, `superseded` and `unresolved`, with reasoned/evidence-linked, auditable changes that preserve prior assessments. Source status remains independent of claim status; assessment alone cannot alter scope, D, A or P. Requirement R-STATUS-01 advances to provisionally specified and a separate R-CLAIM-ASSESS-01 row records the assessment contract. Exact fields, transition rules, current projection, actor/evidence metadata, timestamp precision, supersession and validation remain open. Updated matrix coverage: 0 specified; 25 provisionally specified; 2 blocked; 8 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 14. Decision 36 — P contribution coverage update

Decision 36 approves distinct checkpoint-specific incremental contribution and cumulative incident-membership quantities, each separately evidenced and independently capable of remaining unknown. Cumulative membership must never be summed as a new addition; withdrawals/corrections and aggregate/unallocated/unattributed components remain separate. Requirement R-PCON-01 advances from not yet specified to provisionally specified. Exact record contracts, IDs, checkpoint ordering, evidence structure, unknown representation, correction links and validation remain open. Updated matrix coverage: 0 specified; 26 provisionally specified; 2 blocked; 7 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 15. Decision 37 — timing assertion coverage update

Decision 37 approves distinct, source-precision timing assertions for event, source-publication, retrieval/observation, ledger-recording and public P-checkpoint times, with applicable links to incidents, units, cohorts, sources/source versions and decisions. Conflicting assertions remain visible and separately attributable until explicitly reconciled; corrections append rather than overwrite. Requirements R-TIME-01 and R-TIME-02 advance from not yet specified to provisionally specified. Exact record contracts, IDs, point/interval semantics, boundaries, temporal-role vocabulary, unknown representation, conflict resolution, correction lineage and validation remain open. Updated matrix coverage: 0 specified; 28 provisionally specified; 2 blocked; 5 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 16. Decision 38 — P checkpoint transition coverage update

Decision 38 approves explicit transitions between preceding and succeeding published P checkpoints, with additions, withdrawals and public corrections separately typed and individually evidenced. Original published totals and transition history are preserved; unexplained quantities remain unknown, and incident contributions are not invented to balance arithmetic. Requirement R-PTRANS-01 advances from not yet specified to provisionally specified. Exact record contracts, IDs, ordering, direction/quantity semantics, aggregate-component handling, contribution/publication links, unknown representation and validation remain open. Updated matrix coverage: 0 specified; 29 provisionally specified; 2 blocked; 4 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 17. Decision 39 — unresolved issue and blocker coverage update

Decision 39 approves a dedicated, auditable issue register with stable identifiers, affected-record references, explicit unknowns, materiality and gate impact, evidence/action links where known, and retained resolution history. Requirement R-ISSUE-01 advances from not yet specified to provisionally specified. Exact fields, IDs, categories, status transitions, actor/authority/time, cardinality, evidence/action links, resolution/supersession semantics, current projection and validation remain open. Updated matrix coverage: 0 specified; 30 provisionally specified; 2 blocked; 3 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 18. Decision 40 — legacy mapping and exception coverage update

Decision 40 approves separate legacy-mapping/exception records that preserve original values exactly, identify the exact source snapshot/file/field/value, store proposed mappings separately with evidence and rationale, use the statuses `confirmed`, `provisional`, `blocked` and `unmapped`, and retain mapping/reviewer history. Requirement R-MAP-01 advances from not yet specified to provisionally specified. Exact fields, IDs, source-pin granularity, evidence/rationale, status transitions, reviewer requirements, history/supersession, reporting and validation remain open. Updated matrix coverage: 0 specified; 31 provisionally specified; 2 blocked; 2 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 19. Decision 41 — migration reconciliation coverage update

Decision 41 approves a durable, independently reviewable reconciliation record with exact source/target pins, record-level identity links, count and D reconciliation, separate evidenced D/A/P results, a visible mismatch register, validation/dry-run links, and reviewer findings/approval evidence distinct from release authorization. No arithmetic balancing or silent correction is permitted; unresolved mismatches may block migration. Requirement R-RECON-01 advances from not yet specified to provisionally specified. Exact schemas, matching rules, acceptance thresholds, mismatch taxonomy/treatment, reviewer qualifications/fields, approval structure and validation remain open. Updated matrix coverage: 0 specified; 32 provisionally specified; 2 blocked; 1 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 20. Decision 42 — independent review and sign-off coverage update

Decision 42 approves a distinct review/sign-off record capturing reviewer identity, qualification and independence; exact reviewed artifacts and pins; findings, severity, evidence and disposition; acceptance/rejection/conditional acceptance; authority and approval time; and material changes invalidating prior sign-off. Release authorization remains separate. Requirement R-REVIEW-01 advances from not yet specified to provisionally specified. Exact schema/fields, reviewer criteria, finding taxonomy/severity, disposition and approval transitions, authority, timestamp precision, invalidation rules, history and validation remain open. Updated matrix coverage: 0 specified; 33 provisionally specified; 2 blocked; 0 not yet specified. Decision 32 remains FAIL / NOT YET COMPLETE.


## 10. Final completeness-gate recheck — preliminary, not independent sign-off

This recheck updates the revision evidence status against the current branch artifacts. It is a preparatory consistency review by the document preparer, not the independent review required by Decisions 31 and 42.

### Evidence and crosswalk findings

- The 318-row proposed semantic map and 318-row review status register have a one-to-one join on exact `incident_id + revision_id`: 318 unique keys in each, no duplicates and no missing rows.
- The map accounts for 249 initial-record rows and 69 non-initial implicit revision rows. The nine explicitly typed `event_date` corrections are separate and have a nine-row source-reviewed crosswalk.
- The 69 non-initial rows have row-level source-review and P-review dispositions. The 249 initial rows now have row-level source-content review recorded: 248 without an unresolved incident-attribution flag and one Sviatoshynsky attribution exception.
- The proposed map has been refreshed from the current review register for source-review status, P-review status and row-level review notes. One stale Korabelny candidate-kind label in the status register was aligned to the source-verified delayed-death classification. Each row's `approval_status` is `APPROVED_FOR_REPORT_PREPARATION_ONLY`. The proposed `revision_kind` values remain unapproved for migration; the limited approval permits preparation of the report only.

### Gate result

- All 35 requirements are classified: 0 specified, 35 provisionally specified, 0 blocked, 0 not yet specified.
- No requirement is yet fully specified. Exact field-level contracts, nullability, identifiers, enum/state transitions, cardinality, validation and executable fixtures remain outstanding across the record families.
- The revision evidence crosswalk is no longer the blocker. Limited maintainer approval has been granted for report preparation only. It does not approve the proposed semantic kinds for migration, schema implementation, canonical edits or migration execution.
- The contract's injury-wording defect remains open in PR #383 and must be corrected through that PR's own approval path. No injury field or cohort is to be introduced.
- The independent reviewer must verify the exact proposal, decision log, matrix, refreshed crosswalk artifacts and their pins; record findings and dispositions; and issue an explicit pass/fail. The preparer cannot self-certify this gate.

**Decision 32 outcome: FAIL / NOT YET COMPLETE.** The review matrix is complete as an inventory, but the schema is not implementation-ready and independent sign-off has not occurred. No migration plan, implementation, validator change, canonical-data edit, merge or release is authorized.


## 21. Partition and allocation-cardinality closure proposal

A focused field-level addendum has now been drafted in tranche 2 (§10) to address the two foundational gaps previously identified in tranche 2 §§2–3:

- It introduces a proposed incident-specific `count_partition` record, with explicit component references, D snapshot, complete/incomplete coverage, status, evidence for disjointness and append-only successor lineage.
- It defines the terminal non-superseded partition as the current component-membership boundary; historical partitions are retained but never summed together.
- It makes units and cohorts indivisible allocation components. Each allocation has a typed component-reference set, one disposition, and a quantity exactly equal to the referenced component quantities. A component may appear only once across the current decision's allocations.
- It permits a mixed unit/cohort allocation only when all referenced components share one disposition. A cohort cannot be split across dispositions without an evidence-backed split into mutually exclusive successor cohorts and a new partition.
- It distinguishes the partition's derived unrepresented remainder from any component and prohibits assigning that remainder a scope disposition.
- It specifies positive and negative/blocking validator cases, including duplicate references, overlapping cohorts, unit/cohort overlap, invalid totals, out-of-partition references and partial-cohort allocation.

**Status:** proposed field-level closure only; not an approved schema decision. The addendum does not establish that different IDs are disjoint, does not certify any existing partition, and does not change D/A/P. Maintainer review is required before this can advance beyond provisional specification. Decision 32 remains FAIL / NOT YET COMPLETE. No implementation, migration, canonical-data edit or release is authorized.

## 22. Ten migration-report contract closure — proposed field/output contracts

Companion contract added: `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`. It defines a common JSON report envelope, report-specific row fields and acceptance criteria for all ten reports required by the parent migration contract: source pins; incident preservation; revision map; null effective dates; partial inclusion; historical P inventory; indeterminacy/exceptions; delayed-death timing; before/after arithmetic; compatibility.

This closes the prior gap at the **proposed logical/output-contract level**: the ten reports are no longer name-only placeholders. It does not close the machine-schema or execution gate. Exact JSON Schema dialect and files, ID grammar, canonical serialization, error codes, complete source/consumer inventory pins, runner/runtime and actual test results remain open. All acceptance outcomes remain `not_run` until executed. Decision 32 remains FAIL / NOT YET COMPLETE.


## 23. Decision 157 digest-verification delta — 22 December 2026

The bounded issue/vocabulary checker now verifies the digest of a frozen vocabulary release manifest using the shared approved `RFC8785-JCS-SHA256-v1` implementation. Two new synthetic cases prove the valid-digest PASS and mismatched-digest BLOCK paths; the fixture pack is 21/21 expected outcomes when the updated CI run passes. Production registry digest verification and persisted issue-event digest verification remain NOT_RUN, as does append-only storage proof.

A catalogue consistency issue remains: the bounded checker emits `V2-ISS-004` and `V2-ISS-005`, but Decision 151's frozen v1.0.0 error catalogue currently defines only `V2-ISS-001` through `V2-ISS-003`. These checker-local codes must not be represented as approved stable catalogue codes. A versioned catalogue amendment or approved remapping is required before the complete validator is frozen.
