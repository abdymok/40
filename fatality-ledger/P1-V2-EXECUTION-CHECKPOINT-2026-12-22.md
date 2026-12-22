# P1 v2 execution checkpoint — 22 December 2026


## 22 December update — ten reports prepared; acceptance still blocked

This is the current breadcrumb for the report tranche. Do not repeat the completed report work or treat narrative preparation as a machine acceptance PASS.

### Current source-state distinctions

- Current-main source snapshot: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`; 291 incident records; D=666.
- A remains NOT_COMPUTED. Do not substitute the Ladder v1 legacy `accepted_incident_contribution=658` field for A.
- The last fully crosswalked structured P checkpoint remains P=609 through 20 Dec; the current P inventory is 223 rows and ends at 608→609.
- Current main's Method page and chronology dashboard publish P=616 through 21 Dec. The +7 is Artur Avagyan (+1; incident date 20 Dec, death reported 21 Dec) and six deaths in four incidents on 21 Dec. The disputed third Sloviansk utility-worker death is excluded. This later P=616 page claim is published but only PARTIALLY_RECONCILED to the structured P inventory; the 609→610 and 610→616 row-level crosswalk is still missing.
- The Ladder r3 and Black Square production r3 remain pinned historical snapshots at 285 incidents / D=658 / P=608, not live mirrors of current main.

### Ten mandatory read-only reports — prepared

All ten report artifacts are present on this branch, in contract order:

1. `MIGRATION-SOURCE-PIN-REPORT-2026-12-22.md`
2. `MIGRATION-INCIDENT-PRESERVATION-REPORT-2026-12-22.md`
3. `MIGRATION-REVISION-MAP-REPORT-2026-12-22.md`
4. `MIGRATION-NULL-EFFECTIVE-DATE-REPORT-2026-12-22.md`
5. `MIGRATION-PARTIAL-INCLUSION-REPORT-2026-12-22.md`
6. `MIGRATION-HISTORICAL-P-INVENTORY-REPORT-2026-12-22.md`
7. `MIGRATION-EXCEPTION-AND-INDETERMINACY-REPORT-2026-12-22.md`
8. `MIGRATION-DELAYED-DEATH-TIMING-REPORT-2026-12-22.md`
9. `MIGRATION-BEFORE-AFTER-ARITHMETIC-REPORT-2026-12-22.md`
10. `MIGRATION-COMPATIBILITY-REPORT-2026-12-22.md`

RPT-08 covers ten non-initial delayed-death revisions representing eleven deaths, the Zimin initial-record example, and the later current-main Artur Avagyan initial-record extension: 12 cases / 13 deaths, with 84 separate temporal assertions. Unknown death dates remain unknown; injury tracking is excluded.

RPT-09 records D 658→659→666; P 608→609→616 (the final +7 published but partially reconciled); A null at every snapshot. The D−P raw difference is not a case allocation or A.

RPT-10 inventories 42 compatibility items: 18 compatible, 0 incompatible, 19 not applicable and 5 not tested. The five untested items are the Ladder v2 feed, Black Square current-r3 validation, Black Square v2 feed, current P inventory versus published P=616, and the proposed v2 output/schema/runner. These prevent a compatibility PASS.

### Current branch and review boundary

- PR #383 remains open, draft and unmerged; it carries the migration-contract branch.
- PR #384 remains open, draft and unmerged; its base is the PR #383 head branch. Do not merge either PR or publish v2 outputs without the remaining gates and explicit authorization.
- Latest branch commit before this checkpoint update: `a925d9bb13bbad00ae40300a5179e2a57151cbb4`.
- Latest validation run on the report-tranche commit: run #2483 (`50968785341`), Validate fatality ledger, COMPLETED SUCCESS. All 42 workflow steps completed; 41 succeeded and the conditional daily-totals comparison step was skipped because its trigger condition was not met. The run validated the v1 ledger, source/revision graph, draft v2 schemas and bounded structural/semantic fixture suites; it did not execute the ten-report acceptance runner or the 70 migration acceptance scenarios.
- GitLab backup run #7946 (`50968785323`) completed successfully. It mirrors main/tags, not this draft branch.
- The current-main v1 validator, chronology validator, Pages build and Ladder r3 data-contract/browser smoke checks were previously successful at their pinned main commits. They do not execute the v2 report acceptance suite.

### Remaining gates — do not mark complete

1. Wait for run #2483 and inspect its full job/step result.
2. Freeze the ten-report JSON envelope and each RPT row schema, required/optional fields, canonical serialization and digest profile.
3. Implement the deterministic report acceptance runner; validate all ten report payloads against frozen schemas.
4. Execute the 70 synthetic migration acceptance scenarios; they remain NOT_RUN until a runner executes them and records outcomes.
5. Build the 609→610 and 610→616 P row-level crosswalk; reconcile the published P=616 claim without changing the last fully crosswalked P=609 evidence.
6. Complete the five RPT-10 untested compatibility items, including the Black Square production browser/touch check.
7. Continue the whole-dataset lineage, append-only persistence, D/A/P non-mutation and production-operation tests listed below; obtain independent review before any migration/release.

No canonical incident, source, revision, scope decision, D/A/P value, public page, dashboard, Ladder release or Black Square production page was changed by this report tranche.

**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Pull request:** [#384 — Draft reconciled v2 schema proposal](https://github.com/abdymok/40/pull/384)  
**Status:** proposal branch only; PR remains open, draft and unmerged.  
**Latest branch commit before this checkpoint update (CI pending):** `a925d9bb13bbad00ae40300a5179e2a57151cbb4` (all ten narrative migration reports present).  
**Last earlier CI-verified proposal checkpoint:** `a35fd0f21351116f62b5fa2b1189abde6bc5389a`.  
**Implementation/schema checkpoint:** `0fca36570b5c3c59c4c34824174ae4309c9861b4`  


## Previous verified CI checkpoint

- GitHub Actions validation run **#2416**: passed; all 42 workflow steps completed successfully.
- GitHub pull-request validation run **#2417**: passed; all 42 workflow steps completed successfully.
- GitLab backup run **#7906**: passed.
- Validation artifact: `p1-v2-bounded-validation-run-report`, artifact ID `17506533702`.
- Artifact SHA-256: `114fc58c57ee1de278a72318d1fcfbb7f5ab1f4fdd4e0287cc919578127c1e16`.
- The branch synchronization merged the latest migration-contract base into the proposal branch; it did not merge either PR into the production/default branch.
- Legacy ledger validator at that earlier checkpoint: `status=ok`; 286 incident records, 858 source records, 659 documented deaths. This is historical validation output, not the current-main snapshot.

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
21. Decision 157 issue-event kind/payload correspondence: the schema now binds all five event kinds to their exact payload requirements; semantic checks require exactly one `opened` event at sequence 1 and require `reopened` to reference the exact preceding resolution event. The issue/vocabulary fixture pack now has 17 scenarios, all 17 expected outcomes matched, including one structural negative control and two semantic lineage negative controls.

The identity-allocation regression tests additionally cover explicit unallocation with a reason, successor membership, shared application rationale and duplicate target allocation. The append-only snapshot suite rejects deletion, duplicate identity and changes to prior claim/assessment/identity records.

Supersession is represented by a new record's explicit predecessor reference. The historical predecessor's status, rationale and evidence remain unchanged; a successor link does not authorize retroactive mutation. The claim and identity lineage checkers do not require the prior record's status to be rewritten to `superseded`.

## Important interpretation

A green bounded CI run means the implemented checks and registered scenarios passed. It does **not** certify the full v2 system or authorize migration, production writes, publication changes, merge or release.

Latest bounded inventories: 38 fixture packs, 374 scenarios discovered and 541 embedded record instances structurally checked; three packs / 33 scenarios are explicitly excluded from structural validation, 15 negative scenarios with structural errors are observed but not graded, and 14 explicit negative structural outcomes are matched. The cross-record resolver evaluated 96 fixture scenarios (94 PASS, two BLOCKED). Source relationship/assessment/lineage semantics evaluated 30 scenarios (11 PASS, 19 REJECT). The append-only snapshot suite evaluated 13 scenarios (six PASS, seven REJECT). The Decision 157 issue/vocabulary semantic subset evaluated 17 scenarios, with 17 expected outcomes matched.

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
