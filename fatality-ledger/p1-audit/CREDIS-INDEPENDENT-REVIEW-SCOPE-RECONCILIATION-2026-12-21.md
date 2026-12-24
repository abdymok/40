# Credis independent review — scope reconciliation

Date recorded: 21 December 2026
Review status: PASS reported by reviewer; scope bounded to the requested review of the proposed revision-migration report and its supporting artifacts.

## 1. Reviewer response

Credis Dervish replied to the independent-review request: “My assessment is PASS! I have reviewed items A thru D, and everything checks out.” The response was received on 21 December 2026.

The response is treated as a completed review of the four requested areas. No second request for the same review is required.

## 2. Scope explicitly requested

- A — Evidence and reconciliation: 318-row map/register join, initial versus non-initial revisions, nine separate event-date corrections, row counts and classifications, pinned-input consistency, and support for report conclusions.
- B — Classification and assessment logic: revision-kind defensibility, separation of source review from P-membership and scope/allocation decisions, preservation of unresolved exceptions, and avoidance of unsupported inferences.
- C — Migration safety and design: preservation of legacy information, additive semantics, provenance, exception handling, missing field-level contracts and safeguards required before reversible migration.
- D — Overall judgement: material errors, omissions, ambiguity, assumptions, risks, corrections/tests and fitness to proceed to field-level specification.

## 3. Requested artifact pins and reconciliation

The review request identified the following pinned artifacts. The report itself and the first five supporting artifacts below were re-fetched from the review branch and their current blob SHAs matched the requested pins. The sixth supporting artifact has since changed on the branch; its originally pinned Git blob remains retrievable by the exact SHA, so the historical review input remains identifiable.

| Artifact | Requested blob SHA | Reconciliation |
|---|---|---|
| Revision-migration report | `66792618ae9d33d41cbe2e1a7fa9b3e83c03599a` | Current branch SHA matches |
| 318-row revision-kind map | `a784709533688d874e4c9120f50d92acef7ea7e4` | Current branch SHA matches |
| Revision review-status register | `62fd329083479bfbc8fbe45ac163352924d86058` | Current branch SHA matches |
| Event-date correction crosswalk | `c656d36414b8711a42d8f7127876915602570202` | Current branch SHA matches |
| Semantic-map review and approval record | `9564f2b824993163f41c8ab6b373d155ced88495` | Current branch SHA matches |
| Reconciled v2 design proposal | `25f6c209dc53d04434640edbe3ccadb28ff4c87b` | Current branch SHA matches |
| Schema completeness review | `6e2015d46bfde9f14da5ff02b6ee470c829d2848` | Current branch file has since changed; pinned historical blob remains retrievable |

Qualification: the reviewer’s brief reply confirms review of A–D, but does not separately enumerate the hashes or expressly certify each pinned version. The request itself identified the pins. No additional claim about qualifications, detailed findings, or formal sign-off documentation is inferred from the short reply.

## 4. Relationship to later work

The PASS applies to the bounded review requested above. It is not represented as a review of subsequent field-level specification additions, later decisions 143–145, their new fixture packs, executable JSON Schemas, validators, migration implementation or release controls that were not among the six supporting artifacts listed in the request.

Those later additions are tracked as new work. This distinction does not invalidate, reopen or repeat the completed A–D review.

## 5. Governance boundary

The review was of a proposal only. It does not authorize merging PR #384, implementing the schema, changing canonical data, running a migration, changing D/A/P, altering public outputs or releasing a new version. Those remain separate approval gates.

Source of review evidence: the Gmail thread “Independent review request — v2 revision migration report (21 Dec 2026)” and the reviewer’s reply in that thread.

## 6. Delta register — work added after the A–D review

The A–D review remains complete for the exact bounded scope in §2 and the artifact pins in §3. The following material is genuinely new or materially expanded beyond that review package; it is not treated as already reviewed merely because it sits in the same repository or PR:

| New/changed material | What changed | Relationship to Credis A–D review |
|---|---|---|
| Decisions 131–150 and decision addenda | Source relationship/assessment, incident identity, atomic claims, timing/location, attribution/status, scope and D=0, P checkpoint/transition, publication authorization/recovery, partition/allocation, locator and publication-attempt contracts | Not part of the bounded A–D review; no second request has been sent |
| Field-level specification tranches 1–3 and later revisions | Expanded field contracts, nullability, typed references, evidence locators, partition model, P transition and publication attempt | New specification material; the earlier review established readiness to proceed to field-level specification, not approval of these later fields |
| Seven proposed JSON Schema files | 27 ledger-family branches, two shared infrastructure families and ten report-output variants across the schema bundle | Not reviewed by Credis under the A–D request; parsed as JSON only, not meta-validated |
| Synthetic acceptance fixtures | 114 authored scenarios across nine packs, including report, evidence, partition, publication, governance and validation cases | Not executed and not part of the A–D review |
| Validation contract/error catalogue | Eight proposed phases and 70 proposed stable error codes | New design material; codes are not frozen or implemented |
| Coverage/closure/traceability documents | Current matrix records 27/27 ledger families plus issue/vocabulary infrastructure schema branches, with semantic/runtime gaps still open | New status documentation; does not change the original reviewer conclusion |

### Review disposition

1. Do not repeat the A–D request or ask Credis to review the same pinned revision-migration report and supporting artifacts again.
2. Preserve the existing PASS as a bounded reviewer-reported result, with the qualifications in §3; do not generalize it to later field-level schemas, fixtures, validators or migration execution.
3. The new material is a separate review scope. It should be considered for independent review only after the schema bundle, semantic rules, executable validator and actual fixture results are frozen together. No such follow-up request has been sent or is being treated as a prerequisite for continuing the current specification work.
4. Any material change after a future review must be compared by exact artifact pins; only changed/new artifacts and their dependencies need review, not the already reviewed A–D package.

**Current conclusion:** Credis's original review is not being repeated. It remains valid for A–D. The new field-level/schema/fixture/validation package is not yet independently reviewed or execution-verified.


## 7. Additional new material since the A–D review

The new material list in §6 is extended by: the shared issue/vocabulary infrastructure schema and aligned fixtures; the approved validation error catalogue v1.0.0 (70 codes); the separate validation-run result artifact schema; and eight additional validation-result scenarios. These remain outside Credis's bounded A–D review. No repeat request has been sent.


## 8. Decision 152 — raw-value preservation delta

Decision 152 and the updated tranche-three schema add a presence-aware wrapper for legacy raw values, distinguishing present, explicit JSON null and absent. Eight new fixtures cover this behavior. This is new specification material outside Credis's A–D review. The original review request is not repeated.


## 9. Decision 153 — legacy mapping implementation delta

Decision 153 applies the already approved migration Decision 50 to the new tranche-three field-level contract. It adds a per-destination one-to-many structure, independently reviewed many-to-one reconciliation, explicit collision rejection, deterministic/testable transformations and protected identity/D/A/P/scope boundaries. Ten new fixtures are authored. This field-level implementation detail is new material outside the pinned A–D review artifacts; the original A–D request is not repeated.


## 10. Decision 154 — reassessment/A-certification implementation delta

Decision 154 carries the already approved migration Decisions 51 and 52 into tranche-three field contracts. It adds the exact reassessment dispositions and pinned, reproducible A-certification input/output model. Ten new fixtures cover the rules. The prior A–D review is not repeated; these detailed field-level implementations are new material outside its pinned artifact set.


## 11. Decision 155 — explicit scope-decision approval

Decision 155 adds approval metadata to the scope-decision field contract and requires approved/current decisions with confirmed partitions for A certification. Four additional fixtures cover this. This is new field-level specification material; the original Credis A–D review is not repeated.


## 12. Decisions 152–155 — later field-level implementation delta

The post-review field-level work now also applies the prior approved raw-value, legacy mapping, reassessment and A-certification decisions: Decision 152 adds presence-aware raw captures; Decision 153 applies the already approved migration Decision 50 to one-to-many/many-to-one mapping; Decision 154 applies the already approved Decisions 51–52 to reassessment and reproducible A certification; Decision 155 adds explicit approval state to scope decisions. These are new field-level schema expressions and fixture packs, not a reason to repeat the bounded A–D review. No further Credis request has been sent.


## 13. Decision 156 — mapping path grammar

Decision 156 freezes RFC 6901 JSON Pointer for source/target mapping paths. The tranche-three schema and eight fixtures are new field-level material outside the pinned A–D review. The original review is not repeated.


## 14. Decision 157 — shared issue/vocabulary schema delta

The shared infrastructure schema has now been tightened to five strict issue-event kinds/payloads, immutable vocabulary entries and exact release-manifest membership. Twelve synthetic fixtures have been aligned. This is new field-level specification work outside the original A–D review; the Credis review is not being repeated. All fixtures remain NOT_RUN and no runtime/production validation is claimed.


## 15. Post-review delta — 22 December 2026 (new review scope only)

The original A–D review remains closed and accepted as reported. It must not be repeated. The following work was added after the pinned review set and is a distinct, not-yet-reviewed delta:

- Decisions 156–159: RFC 6901 JSON Pointer field-path grammar; strict issue-event and vocabulary-release contracts; RFC 8785 JCS/SHA-256 digest profile; and explicit digest-profile identity in records/schemas/reports.
- Eight proposed Draft 2020-12 JSON Schema files, with 44 internal references checked and no broken or external references.
- A machine-readable family registry covering 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches; 29 record-family contracts are checked for required primary IDs, record type/version and closed-object policy.
- Bounded semantic and structural runners integrated into CI, including typed references, cross-record resolution, source/claim/identity lineage, append-only snapshot comparisons, synthetic D/A/P non-mutation checks, schema meta-validation and validation-run report generation.
- Updated closure-gap assessment distinguishing actual bounded execution from whole-history and production gates.

### Exact review pins

- Latest reviewable branch snapshot: commit `a35fd0f21351116f62b5fa2b1189abde6bc5389a`.
- GitHub Actions validation run #2416 for that exact commit: passed (all 42 workflow steps).
- GitHub pull-request validation run #2417: passed (all 42 workflow steps).
- GitLab backup run #7906 for that exact commit: passed.
- Validation artifact ID `17506533702`; SHA-256 `114fc58c57ee1de278a72318d1fcfbb7f5ab1f4fdd4e0287cc919578127c1e16`.

### Requested independent delta review

Review only the post-A–D additions listed above and the updated closure-gap assessment. In particular:

1. Confirm the Decisions 156–159 additions are internally consistent with the approved evidence, provenance and append-only boundaries.
2. Review the completeness and correctness of the proposed field-level/schema contracts, especially issue/vocabulary event chains, immutable vocabulary releases, typed references and digest preimages.
3. Assess whether the bounded checker outcomes and fixture classifications are represented accurately, including PASS, REJECT, BLOCKED, excluded and NOT_RUN distinctions.
4. Identify material omissions or contradictions in the revised closure gates and confirm whether the remaining whole-history, production-persistence, operation-level D/A/P, migration and release gates are correctly stated.

Do not re-review the original A–D artifacts or ask the reviewer to repeat the same assessment. This is a focused delta review, not a request to certify production readiness, approve migration, change D/A/P, merge either PR or authorize release. No response to this delta has yet been received; the review remains pending.


## 16. Decision 157 issue-event enforcement delta — 22 December 2026

The latest reviewable snapshot adds a conditional structural contract binding all five approved issue-event kinds to their required payloads/statuses, plus semantic enforcement of one initial opened event and exact resolution-event linkage on reopening. Three negative controls were added; the complete issue/vocabulary pack now has 17/17 expected outcomes matched. This is new material for the focused delta review and was not part of the original A–D review.

The implementation is pinned to commit 50bcca9d5a25bbcf015ca4b1f0e2cbf2453dbf35, GitHub Actions run #2383 (passed), GitLab backup #7889 (passed), artifact ID 17506376502, SHA-256 65fcaaeb86115a37fd98ad94c8eca16ff834da06851a18a00b9da6f88e76c4c4. Production persistence, full-history issue/vocabulary replay and manifest digest verification remain NOT_RUN/BLOCKED.


## 17. Shared issue-event proposal consistency delta — 22 December 2026

The shared infrastructure prose has been reconciled with Decisions 157–159 and the executable schema: the earlier nine-kind list is superseded by the five approved kinds; issue supersession uses issue identity lineage; post-opening materiality/gate mutation is not defined for this release; persisted event digests require RFC8785-JCS-SHA256-v1 profile identity and verified digest. This corrects a prose/schema contradiction and is included in the focused delta review scope.


## 18. Historical nullability and digest-profile delta — 22 December 2026

The issue-event schema now accepts null occurred_at and actor_id values for unknown historical provenance, consistent with the shared contract and no-inference rule. IVOC-018 exercises that case. The canonical digest fixture pack adds issue_event and vocabulary_release_manifest JCS/SHA-256 vectors; all 12 digest cases match. These changes are included in the new review scope. Production event/manifest digest verification, actor authentication and full-history replay remain NOT_RUN/BLOCKED.


## 19. Materialized issue projection replay delta — 22 December 2026

The bounded issue/vocabulary checker now compares the event-replayed state to the materialized issue record, not only to a separate fixture projection. It checks status, materiality, affected gates, unresolved question, next action, accumulated typed evidence references, resolution fields and terminal event ID. IVOC-019 rejects a materiality mismatch; valid fixture projections were reconciled. The pack has 19/19 expected outcomes matched. This is new executable review material; full production-history replay and storage immutability remain NOT_RUN/BLOCKED.


## 20. Decision 128 publication-time authority reconciliation — 22 December 2026

The shared-infrastructure proposal had retained stale language that publication-time authority remained undecided and suggested source-level publication_time_claim_id / publication_time_status fields. The latest snapshot withdraws those source-level fields and records the approved claim-only model: publication_time claim plus timing_assertion, exact claim-source links to source versions/locators, and read-only display projection only when unambiguous. This is a documentation/specification correction; no production fields or public outputs were changed.


## 21. Decision 128 claim-only authority documentation reconciliation — 22 December 2026

The shared infrastructure proposal and closure assessment now consistently state that publication time is claim-only under Decision 128. Source-level publication_time_claim_id / publication_time_status additions are withdrawn; canonical v2 source records do not carry independently writable published_at / published_date. This is a documentation/specification correction only; legacy production fields and public outputs remain unchanged. Exact timing/reference typing and deterministic display-projection implementation remain open.


## 22. Latest traceability and schema-coverage snapshot — 22 December 2026

The current review target is branch head 46c04555591bb58fd95f2e76bfceb1de58a207a8. The traceability cross-check and JSON Schema coverage matrix now reflect Decisions 128 and 156–159 and the bounded outcomes: 19/19 issue/vocabulary scenarios, 12/12 digest vectors, eight schema meta-validations, 374 structural scenarios and 96 cross-record scenarios (94 PASS, two BLOCKED). GitHub Actions #2411 and PR validation #2412 passed; GitLab backup #7903 passed. Artifact ID 17505709707; SHA-256 48457647767751c9a78859af1efd1545acd9b6e5a319de8f11b193b4634221e0.


## 23. Approved migration contract incorporated into review target — 22 December 2026

PR #383 now records the user's prior approval of all six migration-contract decisions. PR #384 has been synchronized to that approved contract by a branch merge commit; neither PR has been merged into the production/default branch. The approval does not authorize the P1 decision-record addendum, exact v2 schema freeze, production migration, canonical edits, D/A/P changes or release. The focused review should treat the contract approval as settled and concentrate on the remaining execution, schema, migration and production-safety gates.
