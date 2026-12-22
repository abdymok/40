# P1 v2 execution checkpoint — 22 December 2026

**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Pull request:** [#384 — Draft reconciled v2 schema proposal](https://github.com/abdymok/40/pull/384)  
**Status:** proposal branch only; PR remains open, draft and unmerged.  
**Last verified code checkpoint:** `ca147a119d391988ed6ca3d1d99463c2fb2a9d89`

## Latest verified CI

- GitHub Actions validation run **#2294**: passed, all 31 workflow stages.
- GitLab backup run **#7785**: passed.
- Validation artifact: `p1-v2-bounded-validation-run-report`, artifact ID `17501869538`.
- Artifact SHA-256: `a461e66f3618c6a9ab0fe94b0595d1f72a91be1f3ae0e3888f82941a2000f2e9`.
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
12. Synthetic append-only snapshot comparison: six scenarios, six expected outcomes matched (two PASS, four REJECT).
13. Bounded validation-run report generation, schema validation and artifact upload.

The identity-allocation regression tests additionally cover explicit unallocation with a reason, successor membership, shared application rationale and duplicate target allocation. The append-only snapshot suite rejects deletion, duplicate identity and changes to prior claim/assessment/identity records.

Supersession is represented by a new record's explicit predecessor reference. The historical predecessor's status, rationale and evidence remain unchanged; a successor link does not authorize retroactive mutation. The claim and identity lineage checkers do not require the prior record's status to be rewritten to `superseded`.

## Important interpretation

A green bounded CI run means the implemented checks and registered scenarios passed. It does **not** certify the full v2 system or authorize migration, production writes, publication changes, merge or release.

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

1. Extend the resolver to a pinned whole-dataset graph, with explicit handling of external incident IDs and legitimate cross-scenario references.
2. Extend synthetic append-only snapshots to more record families, then build production append-only storage/history verification for claims, assessments, source versions and identity decisions.
3. Add integration-level D/A/P non-mutation tests for identity, claim and reassessment operations.
4. Convert the remaining record-bearing gaps into executable fixtures; retain NOT_RUN for unimplemented contracts.
5. Reconcile the closure-gap assessment and traceability matrix against actual test evidence.
6. Obtain independent review and complete migration/release gates before any reconsideration of Decision 32.

## Safety and branch boundary

- No production incident records or D/A/P values were modified by this proposal work.
- PR #384 remains draft and unmerged.
- Keep all further proposal implementation on this branch unless the maintainer explicitly authorizes another target.
- Preserve existing production history and public outputs.
