# P1 v2 execution checkpoint — 22 December 2026

**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Pull request:** [#384 — Draft reconciled v2 schema proposal](https://github.com/abdymok/40/pull/384)  
**Status:** proposal branch only; PR remains open, draft and unmerged.  
**Latest verified branch checkpoint:** `109f8520f42119d95d54d37866cf6e4b083473c0` (schema branch synchronized with the latest migration-contract base; Decision 148 disposition corrected).  
**Implementation/schema checkpoint:** `0fca36570b5c3c59c4c34824174ae4309c9861b4`  
**Last verified implementation checkpoint:** `4520fb32454c42cdd4e1d09f73fd10eb2e717345`

## Latest verified CI

- GitHub Actions validation run **#2373**: passed; all 39 workflow stages completed successfully.
- GitLab backup run **#7884**: passed.
- Validation artifact: `p1-v2-bounded-validation-run-report`, artifact ID `17505753244`.
- Artifact SHA-256: `02b6ca2e59ab2149f15fde53d30b363ff798f6ece19f5c73249bf495350d96a4`.
- The branch synchronization merged the latest migration-contract base into the proposal branch; it did not merge either PR into the production/default branch.
- Legacy ledger validator: `status=ok`; 286 incident records, 858 source records, 659 documented deaths at this validation checkpoint.

## Executed bounded work

1. Structural validation of the in-scope embedded record instances.
2. Decision 157 issue/vocabulary semantics.
3. Decision 156 JSON Pointer semantics.
4. Typed-reference negative and positive fixtures.
5. RFC 8785 canonical JSON digest-profile fixtures.
6. Cross-record resolver using schema-declared fixed-target fields; UUID-looking free text is not inferred as a reference.
7. Source relationship and source assessment semantic subset.
8. Tranche-two D/A/P and timing semantic subset.
9. Incident identity merge/split cardinality and allocation checks.
10. Incident identity decision supersession lineage: missing predecessors, preserved predecessor status, duplicate IDs, branching and cycles.
11. Claim and claim-assessment lineage checks, keeping claim supersession distinct from assessment supersession.
12. Synthetic append-only snapshot comparison: 13 scenarios, 13 expected outcomes matched (six PASS, seven REJECT), covering claims, claim assessments, source versions, source assessments, source relationships and source observations.
13. Source version lineage: same-source predecessor checks, source ownership of current-version pointers, branch and cycle rejection.
14. Source relationship lineage: source-pair and relationship-proposition continuity, branch and cycle rejection.
15. Source assessment lineage: dimension, subject and scope continuity, branch and cycle rejection, with predecessor status preserved.
16. Read-only legacy dataset source/revision graph verification: 286 incidents, 858 unique source IDs, 370 unique revision IDs and 744 revision-to-source references; zero duplicates or dangling references.
17. Synthetic D/A/P non-mutation operation subset: ten scenarios (four PASS, five REJECT, one BLOCKED); a separate adjudication reference remains blocked pending independent validation.
18. Draft 2020-12 meta-validation of all eight proposed schemas: 8/8 valid, eight unique schema IDs, 44 internal references checked, zero broken or external references.
19. Machine-readable schema-family registry: 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches mapped; 29 record-family contracts verify record_type, schema_version, required primary ID and additionalProperties=false.
20. Bounded validation-run report generation, schema validation and artifact upload.

The identity-allocation regression tests additionally cover explicit unallocation with a reason, successor membership, shared application rationale and duplicate target allocation. The append-only snapshot suite rejects deletion, duplicate identity and changes to prior claim/assessment/identity records.

Supersession is represented by a new record's explicit predecessor reference. The historical predecessor's status, rationale and evidence remain unchanged; a successor link does not authorize retroactive mutation. The claim and identity lineage checkers do not require the prior record's status to be rewritten to `superseded`.

## Important interpretation

A green bounded CI run means the implemented checks and registered scenarios passed. It does **not** certify the full v2 system or authorize migration, production writes, publication changes, merge or release.

Latest bounded inventories: 37 fixture packs, 367 scenarios discovered and 469 embedded record instances structurally checked; 23 scenarios remain excluded from structural grading and 14 negative structural cases are not graded. The cross-record resolver evaluated 91 fixture scenarios (89 PASS, two BLOCKED). Source relationship/assessment/lineage semantics evaluated 30 scenarios (11 PASS, 19 REJECT). The append-only snapshot suite evaluated 13 scenarios (six PASS, seven REJECT).

The D/A/P non-mutation suite compares synthetic before/after measure snapshots only. It does not execute production identity, claim or source operations; production operation integration remains NOT_RUN.

The validation report remains overall **BLOCKED** while the following gates remain unexecuted:

- Resolution against the complete pinned production record set and full incident history.
- Complete claim, source, assessment and identity lineage across that dataset.
- Append-only persistence and immutable predecessor preservation proof.
- End-to-end proof that identity and claim operations cannot alter D, A or P.
- Full domain invariants and complete semantic execution of every authored scenario.
- Authorization, revocation, audit, release controls, migration, rollback and independent certification.
- Production manifest verification and full validation-result reproducibility.

Fixtures that lack record-bearing payloads, transitional exclusions and cases requiring a new semantic rule must remain visibly NOT_RUN/BLOCKED until implemented. Do not convert them to PASS by changing expected values.

## Next work — continue in this order

1. Extend the resolver from per-fixture graphs to a pinned whole-dataset graph, with explicit handling of external incident IDs and legitimate cross-scenario references.
2. Build production append-only storage/history verification for claims, assessments, source versions, relationships and identity decisions; synthetic snapshot checks are not storage proof.
3. Execute D/A/P non-mutation tests against the actual identity, claim, source reassessment and correction operations; the current suite is only a synthetic contract check.
4. Convert the remaining record-bearing gaps into executable fixtures; retain NOT_RUN for unimplemented contracts.
5. Reconcile the closure-gap assessment and traceability matrix against actual test evidence.
6. Obtain independent review and complete migration/release gates before any reconsideration of Decision 32.

## Safety and branch boundary

- No production incident records or D/A/P values were modified by this proposal work.
- PR #384 remains draft and unmerged.
- Keep all further proposal implementation on this branch unless the maintainer explicitly authorizes another target.
- Preserve existing production history and public outputs.
