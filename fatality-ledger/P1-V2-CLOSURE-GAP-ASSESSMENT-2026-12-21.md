# P1 v2 schema — closure and remaining-gap assessment

**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** Consolidated design assessment; not implementation or migration approval.

## 1. Completed work

- Decisions 1–159 are recorded in the schema decision log. Decisions 133–157 have corresponding field-level specification, schema, fixture or reconciliation artifacts to varying levels of completion; execution evidence is summarized below.
- Field-level specification tranches 1–3 and a tranche-1 successor revision are present. They contain substantial proposed record contracts and invariants, but are not a frozen production schema.
- The review evidence for Credis Dervish's bounded A–D review is recorded in `p1-audit/CREDIS-INDEPENDENT-REVIEW-SCOPE-RECONCILIATION-2026-12-21.md`. Her reported PASS is preserved and will not be requested again for the same scope.
- The 318-row map, 318-row review-status register, nine-row event-date crosswalk, semantic review and reconciled design still match the hashes requested for the independent review. The pinned historical completeness-review blob remains retrievable even though the branch's current completeness-review file has advanced.
- Decisions 143–145 add publication/release controls, atomic transaction/recovery rules, and authorization validity/revocation/audit controls, with ten synthetic fixtures each.

## 2. Independent-review boundary

Credis's PASS applies to the bounded report review areas A–D: evidence/reconciliation; classification/assessment logic; migration safety/design; and overall judgement. The original request identified exact artifact pins. The reviewer’s short reply confirms A–D but does not separately enumerate each hash, provide numbered findings or state qualifications. The reconciliation record preserves that limitation without diminishing the reported PASS.

Decisions 143–145 and their new field-level material were not among the artifacts in the original request. They are subsequent additions, not part of the already completed A–D review. No duplicate review request is warranted. Any future review should be limited to genuinely new or materially changed material after the specification is consolidated.

## 3. Remaining blockers before Decision 32 can pass

1. **Frozen schema bundle:** publish exact machine-readable JSON Schemas for every approved record family, including required/optional/null semantics, closed/open object policy, field types, identifier grammar and schema-version policy.
2. **Controlled vocabularies and state machines:** freeze enum values, transition rules, terminal/current-state selection and supersession semantics. Preserve unknown, pending, indeterminate, disputed, blocked and unmapped states where applicable.
3. **Relationship and cardinality constraints:** define global typed-reference resolution, uniqueness, cardinality, cross-record consistency, non-overlap and append-only lineage constraints in executable form.
4. **Validation contract:** define stable error codes, severity, deterministic validation ordering, report format, fail-closed conditions and validator versioning.
5. **Executable fixtures and test runner:** convert synthetic scenarios into machine-executable tests against the frozen schema and validator; run positive, negative, boundary, concurrency and recovery cases; retain logs and exact tool/runtime pins. All currently authored fixtures remain specifications, not passes.
6. **Publication implementation contracts:** resolve the concrete authorization/grant and identity model, policy versioning, revocation checks, artifact digest/signature and canonicalization, transaction/storage consistency, public-pointer atomicity, retry/recovery protocol and stable errors.
7. **Migration/report contracts:** complete the ten required report schemas and acceptance criteria, exact source-to-target identity map, null/missing/empty preservation, deterministic serialization/hash rules, runtime/environment pins and rollback proof.
8. **Partition/allocation approval:** the proposed `count_partition` and allocation-cardinality addendum requires explicit maintainer disposition and executable constraints; it is not silently treated as approved or validated.
9. **Migration-contract correction:** the two injury-oriented references in PR #383 were removed on 21 December 2026 (`injury date` was deleted; the delayed-death timing report now distinguishes event/death/report/ledger/A/P timing). The updated contract was re-fetched and contains no remaining injury references. PR #383 remains draft and unmerged, subject to its own review/approval path.
10. **Independent review of the consolidated new specification:** Credis's existing PASS remains valid for its bounded A–D scope. A later review, if required, should target only the final consolidated field-level specification, fixture/validator evidence and any material additions not previously reviewed.

## 4. Current repository and execution state

- PR #383 — migration contract: open, draft, unmerged; 2 changed files.
- PR #384 — reconciled schema proposal: open, draft, unmerged; 43 changed files at the time of this assessment.
- No canonical ledger data, D/A/P figures, production validators, exports or public pages have been changed by this work. Proposed validators and bounded semantic runners have been added on the draft PR branch.
- No production schema has been frozen or implemented; no migration or dry run has been run. Bounded proposal fixture suites now execute in CI and have passing runs, but full v2 validation remains blocked.
- Decision 32 remains **FAIL / NOT YET COMPLETE**. The documents are a substantial design package, not an implementation-ready or migration-authorized release.

## 5. Closure criteria for this design tranche

This tranche may be called design-complete only when the maintainers have resolved the remaining design blockers above, the field-level specification is internally consistent, the ten-report contract and acceptance criteria are complete, and the consolidated artifact set is pinned and reviewed. Decision 32 must not be changed to PASS merely because all decisions have been numbered or all fixture files have been authored.

Implementation, dry-run migration, canonical-data edits, validator deployment, D/A/P recalculation, merge and publication each remain separate gates requiring explicit authorization.

## Update — ten migration-report contracts (21 December 2026)

The ten report outputs now have a proposed common envelope, report-specific row contracts and acceptance criteria in `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`. A structural JSON Schema with ten report variants is in `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json`. Twenty synthetic scenarios (one positive and one negative per report) are in `fixtures/v2-evidence-model/ten-migration-report-schema-fixtures-v0.1.0-proposed.json`.

This closes the previous name-only report-definition gap at the proposed logical/structural level. It does not close execution, cross-report semantics, exact source/consumer inventory, stable error codes, JSON Schema meta-validation, or test-runner requirements. All 20 scenarios remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — six core evidence-family schemas (21 December 2026)

A proposed structural JSON Schema has been added for `source`, `source_version`, `source_observation`, `claim`, `claim_source_link` and `claim_assessment`, with 12 synthetic acceptance scenarios. The schema JSON was parsed after retrieval; it has not been checked by a JSON Schema meta-validator or executed against a fixture runner. Cross-record resolution, source-version lineage, supersession graph rules, vocabulary pins and actor/audit controls remain semantic validation requirements. This is coverage of six families only, not the complete 25-family model. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — three additional evidence-model families (21 December 2026)

A proposed structural JSON Schema now covers `source_relationship`, `source_assessment` and `incident_identity_decision`, with six synthetic acceptance scenarios. Together with the earlier six core evidence families, nine tranche-1/addendum families now have proposed structural schema branches. These remain proposed, not meta-validated or executed. Cross-record, pair/cardinality, lineage and append-only enforcement remain open. This is not coverage of the full 25-family model. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — record-family schema coverage inventory (21 December 2026)

Added `P1-V2-JSON-SCHEMA-COVERAGE-MATRIX-2026-12-21.md`, distinguishing the 25 named families, count partition and shared issue/vocabulary infrastructure. It records nine of 26 ledger record families with proposed structural schema branches; the remaining families still require schema contracts. Three proposed schema files exist when the ten migration-report schema is included. None has been JSON-Schema-meta-validated or executed. All fixtures remain NOT_RUN. This confirms Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — tranche-two and publication control schemas (21 December 2026)

Proposed structural schemas now cover seven tranche-two families (fatality_unit, count_cohort, scope_decision, p_checkpoint, p_contribution, p_transition, timing_assertion) plus a separate append-only publication_attempt event family under Decision 147. Fourteen tranche-two and eight publication-attempt scenarios have been authored. They remain NOT_RUN. The count-cohort structure does not prove non-overlap; scope allocation arithmetic, checkpoint history, transition idempotency, publication state sequencing, authorization binding and durable pointer atomicity remain open semantic/runtime gates. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — Decision 148 partition model encoded structurally (21 December 2026)

The tranche-two schema now has eight record branches, including `count_partition`. Fatality units and cohorts identify their introduction partition; scope decisions bind to a partition; allocations use one typed `component_refs` collection. Ten additional fixtures are authored. This does not prove non-overlap, partition lineage, cross-record ownership, exact allocation arithmetic or D=0 evidence. Fixtures remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — all 27 ledger record families structurally covered (21 December 2026)

A proposed tranche-three structural schema now covers the final nine listed ledger record families: revision_annotation, issue, legacy_mapping, reassessment, p_public_correction, a_certification, migration_reconciliation, review_signoff and dry_run_manifest. Eighteen scenarios are authored. The coverage matrix now records proposed structural schema branches for all 27 listed ledger record families. This is not full schema completion: shared issue_event and vocabulary_entry infrastructure schemas remain open; no JSON Schema meta-validation or fixture execution has occurred; semantic validators, stable errors, runtime tests and final review remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — shared infrastructure schema branches added (21 December 2026)

The final shared infrastructure proposals now have structural schema branches: `issue_event`, `vocabulary_entry` and `vocabulary_release_manifest`. The coverage matrix has been corrected to show actual proposed schema coverage for all 27 ledger record families plus the two shared infrastructure families. The existing 12-scenario issue/vocabulary pack has been aligned with typed references and vocabulary-release IDs. Event-chain integrity, projection replay, vocabulary-release pinning, canonical hash verification and append-only controls remain unimplemented semantic/runtime gates. All fixture packs remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — semantic validation contract and error catalogue proposed (21 December 2026)

Added an eight-phase read-only validation contract, deterministic result envelope, severity/exit-state rules and 70 proposed stable error codes. Fourteen synthetic error-catalogue scenarios are authored. This closes the documentation gap at the proposed validation-contract level only. Error codes are not frozen, no validator is implemented or deployed, and fixtures remain NOT_RUN. Cross-record semantic execution, deterministic runner, fault injection and actual test evidence remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — error catalogue v1.0.0 approved (21 December 2026)

Decision 151 approves the 70 stable validation error codes and severity assignments as catalogue v1.0.0. The semantic validation contract is now approved at the design level. Implementation, JSON Schema meta-validation, fixture execution, deterministic runner, fault injection and actual test evidence remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — validation result artifact specified (21 December 2026)

Added a proposed structural schema for the validator's own run-result artifact, plus eight synthetic scenarios. The result artifact pins inputs, schemas, vocabulary release, runtime/configuration and catalogue version, and reports check completeness, severity counts and findings. The schema does not prove semantic correctness, deterministic ordering, severity-count consistency or read-only execution. Fixtures remain NOT_RUN; no validator exists or has run. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — presence-aware raw legacy values specified (21 December 2026)

Decision 152 approves a wrapper distinguishing `present`, `explicit_null` and `absent`, with exact source pin/file/record/field path. The tranche-three schema applies it to revision annotations and legacy mappings; eight fixtures are authored. Immutable source bytes remain authoritative for exact lexical spelling. Exact source-token extraction/digest checks are not implemented; fixtures remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — approved legacy mapping safeguards encoded (21 December 2026)

Decision 153 applies the user's previously approved Decision 50 to the field-level mapping schema: validated source/target paths, per-destination one-to-many controls, independent many-to-one reconciliation, collision rejection, separate deterministic/testable transformations, preserved unmapped exceptions, and no mapping-driven identity/D/A/P/scope changes. Ten fixtures are authored. Exact path grammar and transformation DSL remain open. Fixtures remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — approved reassessment and A-certification safeguards encoded (21 December 2026)

Decision 154 applies previously approved migration Decisions 51 and 52. Reassessment now uses the five approved dispositions and preserves prior assessment, evidence, actor and lineage without changing source status or D/A/P. A certification pins exact current approved scope decisions and confirmed partitions, includes a full allocation register, counts accepted allocations only, retains exclusions/pending/unresolved items, records calculation/input/result digests, requires independent reproduction and is invalidated by basis changes. Ten fixtures are authored. Semantic validation remains outstanding; all fixtures remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — explicit scope-decision approval state added (21 December 2026)

Decision 155 adds `approval_status`, `approved_at`, `approved_by` and `approval_ref` to scope decisions. Adjudicated status alone does not qualify a decision for certified A. The A-certification schema now requires all pinned decisions to be adjudicated and approved and partitions confirmed. Four fixtures are authored; authority verification/currentness/invalidation remain semantic requirements. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — Decisions 152–155 field-level gaps closed at design level (21 December 2026)

- Decision 152: raw legacy values explicitly distinguish present, explicit JSON null and absent, bound to source pin/path.
- Decision 153: previously approved Decision 50 is encoded as one-to-many per-destination justification/transformation/evidence/approval, independent many-to-one reconciliation, collision rejection, deterministic/testable transformations and protected identity/D/A/P/scope.
- Decision 154: previously approved Decisions 51–52 are encoded as five reassessment dispositions and pinned, reproducible A certification with accepted-only arithmetic and independent reproduction.
- Decision 155: scope decisions require explicit approval metadata; adjudicated status alone is not certification eligibility.

New fixtures are authored for each rule set, but all remain NOT_RUN. Path grammar, transformation DSL, approval authority semantics, semantic reference validation, independent reproduction and invalidation checks remain open. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — JSON Pointer path grammar frozen (21 December 2026)

Decision 156 adopts RFC 6901 JSON Pointer for source and target field paths, with explicit escape rules and rejection of dotted paths, wildcards, implicit array traversal and append tokens. The tranche-three schema applies a structural pattern; eight fixtures are authored. Array-index semantics and resolution against pinned schemas/records remain semantic validation. Fixtures remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — shared infrastructure schema contracts completed at design level (21 December 2026)

Decision 157 freezes the field-level `issue_event`, `vocabulary_entry` and `vocabulary_release_manifest` contracts. Issue event kinds and payload shapes are explicit; event history is append-only, contiguous and replayable; vocabulary entries are immutable with supersession and reserved codes; release manifests pin exact membership and are immutable after freeze. Twelve fixtures are aligned. All remain NOT_RUN. Runtime checks for replay, state transitions, reference resolution, uniqueness, append-only storage, canonical digest verification and release immutability remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — first bounded structural CI execution (21 December 2026)

The first CI execution of `scripts/run_p1_v2_structural_fixtures.py` completed successfully in [workflow run 2128](https://github.com/abdymok/40/actions/runs/50867779458), at head commit `38479ad1ee7a81739d605a590826b0add0d3d52a`. All eight proposed JSON Schema files passed Draft 2020-12 meta-validation; 41 record/report branches registered. Across 34 fixture packs, 342 in-scope scenarios were discovered. The runner checked 105 embedded record instances; all 11 positive scenarios with actual record payloads passed structural validation. 322 in-scope scenarios had no embedded record payload; ten transitional source-observation scenarios were explicitly excluded pending reconciliation. One negative scenario showed structural errors and was not graded because its expected rejection layer is not declared. No fixture pack's `execution_status` was changed; every authored acceptance pack remains `NOT_RUN`. The legacy fatality-ledger validator and CSV consistency check also passed in the same workflow. This is structural evidence only: cross-record semantics, history/replay, D/A/P invariants, authorization, publication, migration certification and the full validation-run artifact remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — bounded Decision 157 semantic fixture checks pass (21 December 2026)

The latest complete CI run, [workflow 2135](https://github.com/abdymok/40/actions/runs/50868386002) at head `af7538d6006e72b5b4d1451dabf31f2f9158a284`, passed. The structural stage meta-validated all eight proposed schema files and registered 41 record/report branches. It discovered 344 in-scope scenarios across 34 packs, checked 112 embedded record instances, and structurally accepted all 11 positive scenarios with record payloads. 322 in-scope scenarios had no record payload; ten transitional source-observation cases were explicitly excluded pending reconciliation. The bounded Decision 157 semantic checker matched all 14 expected outcomes: five PASS, seven REJECT and two BLOCK. The two BLOCK outcomes correctly preserve the unrun append-only storage mutation harness and frozen-release canonical digest verification. The existing ledger validator and CSV check passed. All fixture-pack `execution_status` values remain NOT_RUN. This is not the full eight-phase v2 semantic validator; cross-record target existence, broad domain invariants, publication/recovery, migration certification, deterministic validation-run artifact and production read-only proof remain open. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — bounded Decision 156 JSON Pointer checks pass (21 December 2026)

[CI workflow 2141](https://github.com/abdymok/40/actions/runs/50868808015) passed at commit `73ea4631e9fea81f7d2a4a55083c06139d609770`. All eight JPOI scenarios carried concrete synthetic documents and paths; all eight expected outcomes matched. The checker exercised nested resolution, RFC 6901 tilde/slash escaping, dotted/empty path rejection, invalid escape rejection, wildcard/append rejection, leading-zero array index rejection and unresolved target rejection. It does not verify production source/target pins or run transformations. No pointer-specific error codes were invented because catalogue v1.0.0 defines none. Structural and Decision 157 checks remain green. Production reference resolution, broader domain semantics, publication/recovery, migration certification, full validation-run artifact and read-only proof remain open. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — bounded typed-reference resolution checks pass (21 December 2026)

[CI workflow 2145](https://github.com/abdymok/40/actions/runs/50869317973) passed at commit `f164feaa59eadec2a628dfe0fbbca848a68f4c24`. The bounded checker evaluated all 11 TREF scenarios and matched every expected outcome: two PASS, seven REJECT and two BLOCK. It loads ID namespace prefixes from the proposed schemas and exercises fixed-target string references, typed multi-family references, disallowed types, type/namespace mismatch, duplicate targets, dangling targets and references outside the exact synthetic pin. It uses the approved Decision 151 codes V2-REF-001 through V2-REF-005. Production repository/commit/release pin integrity remains NOT_RUN. The structural, Decision 157 and Decision 156 checks and legacy ledger/CSV checks also passed. Fixture packs remain NOT_RUN; the complete eight-phase validator and migration certification remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — pinned bounded validation-run artifact generated (21 December 2026)

[Workflow 2157](https://github.com/abdymok/40/actions/runs/50870550967) passed at head `168eb58d7e204256d000b3f2688e016845ac4b34`. It produced and uploaded a schema-validated `validation_run_report` artifact: [download the JSON report](https://github.com/abdymok/40/actions/runs/50870550967/artifacts/17466988887). The report pins 59 source files, all eight schemas and three synthetic vocabulary releases. The source pins distinguish the repository Git blob SHA-1 (40 hex) from raw-content SHA-256 (64 hex). It records `overall_state: BLOCKED`, not PASS: the bounded checks passed, but full cross-record, history, domain, authorization/release, migration, append-only and canonical digest checks remain in `checks_not_run`. It records 345 in-scope scenarios, 323 without embedded record payloads, and ten transitional scenarios excluded pending reconciliation. `result_digest` remains null because a report canonicalization rule has not been approved. No canonical ledger or fixture execution labels were changed. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — bounded cross-record reference resolution (21 December 2026)

[CI workflow 2166](https://github.com/abdymok/40/actions/runs/50872121844) passed at commit `1c4c856478613177fdffe27c94af25c09ab0d4ab`. The new schema-driven resolver indexed 112 records across 22 record-bearing scenarios and examined 100 references. Six scenarios had no unresolved references; 16 were BLOCKED by 43 `V2-REF-003` findings. The 43 findings are concentrated in two intentionally synthetic, partial fixture packs: 21 in issue/vocabulary scenarios and 22 in publication-time scenarios. They identify missing target records in the exact scenario-local record sets (notably issue, claim, scope-decision, source, source-version and claim-source-link targets). They are blockers, not passing results and not evidence that production records are missing. The next fixture task is to make each scenario's declared dataset boundary explicit and add only source-supported synthetic target records where the scenario is intended to be self-contained; intentionally dangling-target negatives must remain dangling.

The schema-validated report artifact is available [here](https://github.com/abdymok/40/actions/runs/50872121844/artifacts/17467898219). It pins 61 source files and all eight schemas. Its overall state remains `BLOCKED`; full production cross-record resolution, history, domain, release and migration checks remain NOT_RUN. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — fixture dependency closure and cross-record rerun (21 December 2026)

[CI workflow 2177](https://github.com/abdymok/40/actions/runs/50873345975) passed at commit `129e2c03a1e3251fc22ffea24bbf2a6db3896ccc`. Synthetic target records were added to the positive/self-contained issue/vocabulary and publication-time scenarios. Structural validation now checks 154 embedded records; all 11 positive record-bearing scenarios pass. The bounded resolver checks 140 references across 22 scenarios: 20 PASS and two BLOCKED, with exactly two `V2-REF-003` findings. Both remaining blockers are intentional dangling-target negatives: IVOC-004's missing prior issue event and PUBTIME-007's missing source version. They remain blockers under the approved catalogue and must not be repaired away. The run also passed all 14 Decision 157, eight JSON Pointer and 11 typed-reference expected-outcome cases, the legacy ledger validator, CSV consistency and validation-report schema checks. The uploaded report is [here](https://github.com/abdymok/40/actions/runs/50873345975/artifacts/17468383361). It remains overall BLOCKED because the full semantic/history/domain/release/migration phases and 323 scenarios without record payloads are still outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — Decision 158 executable canonical-digest tranche added (22 December 2026)

The branch now contains an implementation proposal for the already approved Decision 158 profile and Decision 159 schema binding:

- scripts/p1_v2_digest.py implements strict duplicate-key JSON parsing, RFC 8785 canonical UTF-8 serialization, the exact P1V2 record-type domain separator, per-record digest-field exclusion, explicit integer-semantic safe-integer checks, digest verification and separate exact-source-byte SHA-256.
- scripts/check_p1_v2_canonical_json_digest_fixtures.py and tests/test_p1_v2_canonical_json_digest.py add a bounded executable checker and unit tests.
- The canonical-digest fixture pack now contains ten concrete synthetic vectors covering ordering, Unicode non-normalization, escaping, numbers, duplicate keys, null versus absence, digest-field exclusion, domain separation, safe-integer rejection and source-byte versus structured-record hashing. Test vectors use test_records, not the structural runner's records payload field; they must not be miscounted as ledger records.
- requirements-v2-validation.txt pins rfc8785==0.1.4.
- The bounded validation workflow runs the new unit tests and fixture checker. The report builder computes validation_run_report.result_digest under Decision 158 and records the runtime package version.
- The bounded CI configuration is versioned 0.2.0; it distinguishes report-digest computation from full validation-result reproducibility.

**Execution status at this checkpoint:** The implementation and test files are committed to this branch, but no CI run has yet been returned for the new head. The prior successful workflow 2183 predates these changes and is not evidence that the new checker or report-digest integration passes. Do not mark these fixtures passed until a run against the exact updated commit completes.

**Still NOT_RUN / BLOCKED:** production vocabulary-manifest digest verification; persisted issue-event digest verification; append-only storage proof; full semantic/history/domain validation; full validation-result reproducibility; complete execution of scenarios without embedded record payloads; production source/target pin verification; migration and rollback. The bounded report must remain BLOCKED while required phases are unexecuted. Decision 32 remains FAIL / NOT YET COMPLETE.

No canonical ledger data, D/A/P values, production validators, exports, public pages, migration or release have been changed or authorized. PR #384 remains open, draft and unmerged. Credis's completed A–D review is not being repeated and does not extend to these later additions.

**Next action:** obtain and inspect CI evidence for the exact branch head, correct any failures, and update this checkpoint with the actual run ID, head SHA, artifact digest and remaining blockers. Do not repeat the earlier completed A–D review or the already matched Decision 157/156/typed-reference checks unless a regression requires it.

## Update — Decision 158 bounded CI verified end-to-end (22 December 2026)

This update supersedes the earlier statement above that the Decision 158 tranche was awaiting its first CI execution.

**Verified GitHub Actions run:** [Validate fatality ledger — run 50945451369](https://github.com/abdymok/40/actions/runs/50945451369), completed successfully at head f3c8f4dfac8347c1dce7d1e3f9953f208327f176. The PR #384 head matched this exact commit at verification time. All 23 workflow steps completed successfully, including the ten canonical JSON digest vectors, cross-record checker, validation-report unit tests, report generation, JSON Schema validation and artifact upload.

**Uploaded report artifact:** p1-v2-bounded-validation-run-report, artifact ID 17498684612, uploaded 2026-12-22T01:32:13Z. GitHub artifact ZIP SHA-256: af6e75e788778cf43b0bb047f25cfa518124e6cedecfdafe07193a6e084436a1. The extracted report's exact-file SHA-256 is fb75088f22d8c133605effe266a028f3723b4a7c8213640ae8ead3a13a9a05d6. Its Decision 158 result_digest is d5023aa077cd937e1c29ee178ae5049f91d4e697d5b8353292cdc4acaf7e1003, with profile RFC8785-JCS-SHA256-v1. Runtime recorded Python 3.15.3, jsonschema 4.25.1 and rfc8785 0.1.4. Artifact retention is 30 days; the GitHub run/artifact link is the authoritative retrieval route.

**Bounded report facts:** 65 source files pinned to the exact commit; eight schema files and 41 schema branches; 154 embedded records structurally checked; 355 in-scope scenarios discovered, 333 without embedded record payloads, and ten transitional scenarios explicitly excluded pending reconciliation. The report records 14 issue/vocabulary cases, eight JSON Pointer cases, 11 typed-reference cases and ten canonical digest-profile cases. Cross-record resolution examined 140 references across 22 record-bearing scenarios: 20 PASS and two BLOCKED.

**The two blockers are intentional negative fixtures, not repaired defects:** IVOC-004 deliberately references absent prior issue event issev_...0099; PUBTIME-007 deliberately references absent source version srcv_...0099. Both correctly produce V2-REF-003 under the current resolver, which treats missing targets as blockers. Preserve these negative cases. Do not add target records merely to make the report green. If a future acceptance rule requires an expected REJECT outcome rather than a report-level BLOCKED finding, specify and test that policy explicitly before changing severity or resolver behavior.

**Important distinction:** the workflow run conclusion is SUCCESS because all bounded checker programs, unit tests, report generation and schema validation completed as designed. The generated report's overall_state remains BLOCKED, with two blocker findings. This is not a full-system PASS, production certification or release approval.

**Still NOT_RUN / BLOCKED:** full cross-record resolution over all required data; full history and lineage; full domain invariants; authorization and release gates; migration and rollback certification; append-only storage mutation proof; production vocabulary-manifest and persisted issue-event digest verification; all 333 scenarios without record payloads; ten transitional source-observation scenarios; production source/target pin verification; full validation-result reproducibility. Decision 32 remains FAIL / NOT YET COMPLETE.

No canonical ledger data, D/A/P values, production validators, exports, public pages, migration or release were changed or authorized. PR #384 remains open, draft and unmerged. Credis's completed A–D review is not being repeated.

**Next work, in order:** (1) reconcile the fixture-level expected-negative policy without weakening V2-REF-003; (2) implement and test production vocabulary-manifest and persisted issue-event digest verification against exact pins; (3) close the 333 no-payload scenarios and ten transitional exclusions with source-backed fixtures; (4) implement full history/lineage and domain invariants; (5) complete authorization, append-only, migration/rollback and release gates; (6) rerun and retain a final reproducible report. Keep all production writes and release actions disabled until their explicit gates are approved.

## Update — expected negative cross-record outcomes are now explicit (22 December 2026)

This update supersedes the previous checkpoint's proposed next step to reconcile the fixture-level expected-negative policy. The policy is now explicit and tested.

- IVOC-004 and PUBTIME-007 now declare expected_cross_record_state = BLOCKED, independently of their domain-level expected = REJECT.
- All other record-bearing scenarios default to expected cross-record state PASS.
- The resolver now reports expected_outcomes_matched, evaluated fixture count, outcome counts and unexpected outcomes. A mismatch fails the checker; an expected BLOCKED result remains a blocker finding and is never suppressed.
- Unit tests cover both an expected BLOCKED negative and an unexpected BLOCKED outcome.
- The report builder includes the matched-outcome count and asserts 22/22, rather than relying on absent/null counters.

**Verified run:** [GitHub Actions run 50946006502](https://github.com/abdymok/40/actions/runs/50946006502) completed SUCCESS at exact head 0959eb9affa4f8ab57db4afa23e542e68954b401. All 23 steps passed. PR #384 remained open and draft at that exact head.

**Latest artifact:** p1-v2-bounded-validation-run-report, artifact ID 17498888392; GitHub artifact ZIP SHA-256 f66ffb44f6ae3eba7a8c082dac7cbdce5d3ca38499fb27f4a901bc42b107df79. Extracted report SHA-256 8ac37e255b52ad6fe888115d76c50099d1bf1d7ebcda37d15de6bac9196cb53c. Decision 158 result_digest 2094f535c2f05de0a841125f8f457cc9858c579d61a92af651e5c22dd4b9e1be. Report explicitly records expected outcomes 22/22, while retaining two V2-REF-003 blocker findings and overall_state BLOCKED.

The 22/22 result means the resolver's observed scenario states matched their explicit cross-record expectations: 20 PASS and two expected BLOCKED. It does not mean all 22 scenarios passed or that the two blocker findings were cleared.

**Remaining work is unchanged:** full history/lineage and domain validation; all 333 no-payload scenarios; ten transitional source-observation scenarios; production source/target pin verification; production vocabulary-manifest and persisted issue-event digest verification; full validation-result reproducibility; authorization/release gates; append-only storage proof; migration and rollback certification. Decision 32 remains FAIL / NOT YET COMPLETE. No production data, public pages, exports, migration or release were changed or authorized.

**Next implementation tranche:** production digest verification for vocabulary manifests and persisted issue-event records, beginning with a read-only inventory and exact source/commit pins. Do not infer production coverage from synthetic fixture success. Keep writes and release actions disabled.

## Update — fixture coverage and production digest-input inventory (22 December 2026)

A complete read-only inventory of all 34 in-scope fixture JSON packs (365 scenarios total including the separately excluded pack) was completed against the proposal branch. It confirms the report's 355 in-scope scenarios: 22 scenarios contain structural record payloads (13 in the issue/vocabulary pack and nine in the publication-time pack); 333 in-scope scenarios have no records payload and therefore remain unexecuted by the structural and cross-record runners. The ten source-observation scenarios are separately excluded pending schema reconciliation.

**No-payload breakdown (333 scenarios):** atomic-publication-transaction-recovery 10; authorization-validity-revocation-audit 10; canonical-json-digest-profile 10 (uses test_records for digest vectors, not structural records); civilian-status-scope 10; core-evidence-record-schema 12; count-partition-allocation-cardinality 10; documented-death-zero-snapshot 10; event-time-location 10; evidence-locator 10; incident-attribution 10; incident-fact-claim 10; incident-identity-decision 10; issue-vocabulary 1; JSON Pointer mapping 8; legacy-mapping-cardinality-transformation 10; presence-aware-raw-value-capture 8; public-minimum-checkpoint 10; public-minimum-signed-arithmetic 10; public-minimum-transition-identity 10; publication-attempt-event-schema 8; publication-release-controls 10; publication-time 1; reassessment-A-certification 10; scope-allocation-integrity 10; scope-decision-approval 4; source-assessment 10; source-relationship-assessment-identity 6; source-relationship 10; ten-migration-report-schema 20; tranche-three-governance-migration-schema 18; tranche-two-ledger-record-schema 14; typed-reference 11; validation-error-catalogue 14; validation-run-report-schema 8. These are authored acceptance scenarios, not 333 failures. Each needs a concrete record-bearing input or an explicitly different executable test harness before it can be graded.

**Production digest-input inventory:** the proposal-branch repository tree contains the proposed issue/vocabulary schema and synthetic fixture packs, but no separate production issue-event store or production vocabulary-release-manifest store. The current legacy fatality-ledger/incidents.json contains zero issue_event and zero vocabulary_release_manifest records. The only record-shaped issue_event and vocabulary_release_manifest data found are synthetic records inside issue-vocabulary-fixtures-v0.1.0-proposed.json. Therefore no production event/manifest digest can honestly be verified yet. Do not treat fixture manifests or fixture event_hash values (null draft values) as production evidence. The next production-digest task is blocked pending an authorized, exact, immutable production input source and its commit/content pins; no path or data source is to be inferred.

**Latest successful code/report head at inventory time:** [run 50946006502](https://github.com/abdymok/40/actions/runs/50946006502), head 0959eb9affa4f8ab57db4afa23e542e68954b401. The report records 22/22 expected cross-record outcomes, 20 PASS and two expected BLOCKED; it remains overall BLOCKED with two V2-REF-003 findings. Artifact ID 17498888392; ZIP digest f66ffb44f6ae3eba7a8c082dac7cbdce5d3ca38499fb27f4a901bc42b107df79; report digest 2094f535c2f05de0a841125f8f457cc9858c579d61a92af651e5c22dd4b9e1be.

**Next executable work:** build record-bearing inputs/harnesses for the 333 scenarios in dependency order, starting with the core evidence-record and source/claim families, then issue/vocabulary and publication-time semantic replay, then tranche-two D/A/P and tranche-three migration/governance families. Keep each pack's authored execution_status as NOT_RUN; CI outcomes belong in separate reports. In parallel, obtain the approved production event/manifest source location and immutable pins before writing any production digest verifier. No production writes, D/A/P changes, public exports, migration or release are authorized.

## Update — core evidence fixture payloads and structural-negative grading (22 December 2026)

The 12 CERS core-evidence scenarios now have concrete synthetic record payloads. They cover source, source_version, source_observation, claim, claim_source_link and claim_assessment. The fixture pack's authored execution_status remains NOT_RUN; CI results are recorded only in the validation report.

The structural runner now accepts an explicit expected_structural_outcome independent of the broader expected_outcome. This lets a scenario be structurally PASS while its later semantic expectation is REJECT. Three CERS cases are explicitly expected structural REJECT (wrong primary ID prefix, unpaired content hash/algorithm, untyped claim subject); the semantic-negative cases CERS-006, CERS-010 and CERS-012 are structurally valid and carry expected_semantic_outcome REJECT. Unit tests verify both matching and mismatching structural-negative outcomes.

Two resolver/fixture refinements were made from real CI feedback: (1) CERS-010 now uses a schema-valid page locator with missing source wording, so its fabricated-locator defect is semantic rather than structural; (2) the cross-record resolver skips a record family's own primary-ID field during scalar-reference scanning, so a malformed primary ID is reported by structural validation rather than misclassified as a dangling reference. CERS-012 now includes its referenced source/version so its intended assessment-to-wrong-claim semantic defect is isolated.

**Verified run:** [GitHub Actions run 50946771769](https://github.com/abdymok/40/actions/runs/50946771769) completed SUCCESS at head 5d14256c058f8a596f6080ac671044252c18a2ab. All 23 workflow steps passed, including report generation and upload.

**Latest report artifact:** artifact ID 17499967807; ZIP SHA-256 2ade2e2d4a1ba3672441ade04a3b5833eac7389da44a8895866080f6d3d186c3; extracted report SHA-256 c658e391fe4e42f4622a6e0fdebef9df39884cfd2541d53b628c3ac80871819a; Decision 158 result_digest a0768442be6ddaa94374544657bbbaa98f9c0c4fbf606a4603e95e8ede398526.

**Updated bounded coverage:** 189 embedded records; 20 positive scenarios structurally valid; three explicit structural rejection expectations matched; 34 record-bearing cross-record scenarios; 165 references; 34/34 cross-record expected outcomes matched (32 PASS, two expected BLOCKED). The report still has exactly two V2-REF-003 blockers from the intentional IVOC-004 and PUBTIME-007 negative fixtures. It remains overall BLOCKED. The structural runner now reports 321 in-scope scenarios without record payloads, down from 333; ten source-observation scenarios remain separately excluded.

**Remaining fixture backlog:** 321 in-scope scenarios without record payloads. This count includes packs whose expected outcomes need semantic/runtime harnesses rather than JSON Schema records alone. Do not convert every description into a record blindly; first declare the validation layer and the smallest exact synthetic dataset required by each scenario. The source-observation ten remain excluded until their schema transition is reconciled.

No production records, D/A/P values, public exports, production validators, migration, or release were changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.

**Next tranche:** source relationship and source assessment/identity fixtures, then the tranche-two count-partition and D/A/P fixture families. Preserve the distinction between structural acceptance, semantic rejection, expected blocking and actual CI execution. Keep production data and writes out of scope.

## Update — source-relationship fixtures now executable at structural/cross-record layers (22 December 2026)

All ten SREL source-relationship scenarios now carry concrete synthetic record sets: source records, source versions, one source observation where required, and the relationship record. The pack remains authored as NOT_RUN; the CI report is separate execution evidence.

Structural expectations are explicit: SREL-005, SREL-006, SREL-009 and SREL-010 are expected structural REJECT cases (invalid direction/type/evidence representation); SREL-004, SREL-007 and SREL-008 remain structurally valid semantic-negative cases (self-link, source/version ownership mismatch, and supported relationship without evidence). SREL-001, SREL-002 and SREL-003 are structurally valid positive cases. The semantic outcomes are not yet executed by a dedicated source-relationship semantic checker.

**Verified run:** [GitHub Actions run 50947057562](https://github.com/abdymok/40/actions/runs/50947057562) completed SUCCESS at head e3f1142191a2cc58c7c15e564b9f30e4215b7920. All workflow steps passed, including the expanded structural runner, cross-record resolver, validation report and artifact upload.

**Latest report artifact:** artifact ID 17500303642; ZIP SHA-256 352ea056da2c48818a5708e9b262f3d88233af43287f0afd070c09ff90070d89; extracted report SHA-256 ca9fac70b20372251b7feeda92853f1c2a53c16ddde713f9c7d989c9a676a293; Decision 158 result_digest 5504f8bee3152e72c9fb17431cc574f1293b7ca208a45f0b7dd5850fb1c730a1.

**Updated bounded coverage:** 236 embedded records; 26 positive scenarios structurally valid; seven explicit structural rejection expectations matched; 44 record-bearing cross-record scenarios; 251 references; 44/44 cross-record expected outcomes matched (42 PASS, two expected BLOCKED). The report retains only the two intentional V2-REF-003 findings in IVOC-004 and PUBTIME-007 and remains overall BLOCKED. The structural runner now reports 311 in-scope scenarios without record payloads, down from 321.

No production records, D/A/P values, public exports, production validators, migration or release were changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.

**Next tranche:** source-assessment and incident-identity scenarios (SRAI), while preserving the unresolved identity-allocation field-shape gap rather than inventing a schema. Then proceed to the tranche-two count-partition and D/A/P fixture families. Keep semantic execution distinct from structural and cross-record checks.

## Update — source-assessment fixture payloads added and bounded CI verified (22 December 2026)

All ten SASM source-assessment scenarios now have concrete synthetic record sets, including source/version/observation evidence, a two-source independence comparison with a source_relationship record, and a supersession mismatch with an explicit prior assessment record. The pack's authored execution_status remains NOT_RUN.

Structural expectations are explicit: SASM-008 (invalid dimension) and SASM-009 (untyped subject reference) are expected structural REJECT cases. SASM-004 (universal scope), SASM-005 (numeric score), SASM-006 (independence with one subject), SASM-007 (definitive independence without relationship evidence) and SASM-010 (supersession lineage mismatch) remain structurally valid semantic-negative cases. The semantic outcomes are not yet executed by a dedicated source-assessment semantic checker.

**Verified run:** [GitHub Actions run 50947316169](https://github.com/abdymok/40/actions/runs/50947316169) completed SUCCESS at head ba6a1fc40bd291a001dc1c0311dd70ad360a58f3. All 23 workflow steps passed, including report generation and artifact upload.

**Latest report artifact:** artifact ID 17499923529; ZIP SHA-256 050ed559a776e7a5ec31995b051ef1d111287cb5fb0b509475650e8ed8f01c09; extracted report SHA-256 ddaa2d5bd61900e5dfe247b88174cd90184f5d31713fb0c911bb93e4277514bc; Decision 158 result_digest 4ed2224b5e60dc6246bac5f1e7fea38e5a11c8cffabb3931d9a6bf5c627bc366.

**Updated bounded coverage:** 282 embedded records; 34 positive scenarios structurally valid; nine explicit structural rejection expectations matched; 54 record-bearing cross-record scenarios; 327 references; 54/54 cross-record expected outcomes matched (52 PASS, two expected BLOCKED). The report retains exactly two intentional V2-REF-003 findings in IVOC-004 and PUBTIME-007 and remains overall BLOCKED. The structural runner now reports 301 in-scope scenarios without record payloads, down from 311.

No production records, D/A/P values, public exports, production validators, migration or release were changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.

**Next tranche:** source-relationship-assessment-identity (SRAI) fixtures. The source relationship and source assessment branches are now structurally exercised separately; SRAI's two incident identity cases still depend on a sufficiently explicit claim/evidence allocation shape. Do not invent that shape or treat the schema's generic object allowance as a complete semantic contract. Proceed with the other SRAI scenarios and keep identity-allocation acceptance blocked until its exact structure is specified.

## Update — SRAI source/relationship/assessment scenarios partially materialized (22 December 2026)

SRAI-001 through SRAI-004 now carry concrete synthetic records: a supported directional derivation with exact source versions; a self-link negative; a scoped qualitative source assessment; and a numeric-score semantic negative. Structural expectations are explicit. SRAI-002 and SRAI-004 are structurally valid but expected semantic REJECT; the semantic checker is still NOT_RUN.

SRAI-005 and SRAI-006 remain without record payloads because the incident-identity schema currently types claim_evidence_allocation only as a generic array of objects. The accepted design requires explicit claim/evidence allocation and explicit unallocated reasons, but the exact item shape is not frozen. Do not invent a payload schema or treat an empty object as meaningful allocation. This is a genuine specification gap to resolve before those two scenarios can become executable.

**Verified run:** [GitHub Actions run 50947471367](https://github.com/abdymok/40/actions/runs/50947471367) completed SUCCESS at head 336020a3ff59d32dc0948fd77eb87ace338d9d4f. All workflow steps passed.

**Latest report artifact:** artifact ID 17500622091; ZIP SHA-256 889b8107d4401e0c168d0411fc056f2d5fb9debfc28cbafb402d8f6d4dac6905; extracted report SHA-256 686a5b3e679612fe3fe31c4b8c540001aa929bdc4f51e114b0b4edfc67c50932; Decision 158 result_digest 0582d0bd4ee63491db61fe6739f8199d5490a14f364b4f2f06465f0aef458d23.

**Updated bounded coverage:** 296 embedded records; 38 positive scenarios structurally valid; nine explicit structural rejection expectations matched; 58 record-bearing cross-record scenarios; 351 references; 58/58 expected outcomes matched (56 PASS, two expected BLOCKED). The two existing V2-REF-003 negative findings remain unchanged; report overall_state remains BLOCKED. The structural runner reports 297 in-scope scenarios without record payloads, plus ten excluded source-observation scenarios.

No production records, D/A/P values, public exports, production validators, migration or release were changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.

**Next work:** (1) freeze the claim_evidence_allocation item contract and explicit unallocated-reason semantics for incident identity merge/split; (2) implement the semantic source-relationship and source-assessment checks, including ownership, evidence sufficiency and scope/lineage; (3) move to tranche-two count partitions and D/A/P invariants. Do not conflate structural fixture execution with those semantic gates.

## Update — Decision 131/132 bounded semantic subset now executable (22 December 2026)

A read-only semantic checker now evaluates the 18 record-bearing source-relationship and source-assessment cases with explicit semantic expectations across SREL, SASM and the source portions of SRAI. It checks source-pair identity, relationship direction/type semantics, source-version ownership, evidence requirements, source-assessment dimension cardinality, universal-scope rejection, numeric/ordinal score rejection, independence evidence and assessment supersession lineage. It does not claim full semantic coverage or production certification.

Expected outcomes: eight semantic PASS and ten semantic REJECT, all 18/18 matched. The rejected cases are deliberate negative fixtures: self-link, version/source mismatch, missing evidence, universal scope, numeric score, independence subject cardinality, unsupported definitive independence and supersession lineage mismatch. The checker uses descriptive issue messages and does not invent stable production error codes.

**Verified run:** [GitHub Actions run 50948184981](https://github.com/abdymok/40/actions/runs/50948184981) completed SUCCESS at head 26a3436a376ae73ff4dbdf57f686a04ed65e095b. The new semantic unit tests and checker passed, as did all existing bounded validation stages and report generation.

**Latest report artifact:** artifact ID 17501282556; ZIP SHA-256 39780c41d5f9a0957a18a73bb455604dda9921b18ce9b9b39401a6725fa33f01; extracted report SHA-256 e0b4af40bc7c8356b72d50225a4169bd4453a02baa55634f862e0697bc399b4a; Decision 158 result_digest 2677c80c04c6008dee264d8eca520c56c31751c16303eb81a3c960b46003a909.

**Coverage at this head:** 296 embedded records; 58 record-bearing cross-record scenarios with 350 references and 58/58 expected outcomes matched (56 PASS, two expected BLOCKED); 18/18 source relationship/assessment semantic outcomes matched (eight PASS, ten REJECT); 297 in-scope scenarios still lack record payloads; ten source-observation scenarios remain excluded. The report retains only IVOC-004 and PUBTIME-007 as V2-REF-003 blocker findings and remains overall BLOCKED.

**Scope boundary:** the semantic checker is a bounded synthetic subset for Decisions 131 and 132. It does not validate every source-assessment/relationship rule, complete supersession acyclicity, competing-current assessment handling, exact controlled-vocabulary release pins, incident-identity allocation, append-only persistence or production source evidence. Those remain open.

PR #384 remains open, draft and unmerged. No production data, D/A/P values, public outputs, migration or release were changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.

**Next work:** resolve the two identity-allocation scenarios by freezing the nested allocation object and operation-specific cardinality contract; then continue with tranche-two count-partition and D/A/P semantic fixtures. Keep full source semantic validation, production digest verification and release certification explicitly open.


## Execution update — 22 December 2026

This dated update supersedes the execution-status statements above where they said all fixtures remained NOT_RUN or that no bounded execution evidence existed. The design remains proposed and incomplete; the new evidence is bounded and does not pass Decision 32.

- PR #384 remains open, draft and unmerged.
- GitHub Actions validation run **#2321** passed all **35 workflow stages**; GitLab backup **#7819** passed.
- The schema-validated report artifact is `p1-v2-bounded-validation-run-report`, artifact ID `17504606081`, SHA-256 `e43bb2e6ae7863b4510c2009c80b0240a58c19eae5ded78d1967c68b713db5ed`.
- Structural inventory: **37 fixture packs**, **367 scenarios discovered**, **469 embedded record instances structurally checked**; 23 scenarios excluded from structural grading and 14 negative structural cases not graded.
- Bounded cross-record resolver: **91 fixture scenarios**, 89 PASS and two expected BLOCKED outcomes. This is per-fixture resolution, not full production-dataset graph certification.
- Source relationship/assessment/lineage semantics: **30 scenarios**, 11 PASS and 19 REJECT, all matching their expected outcomes.
- Claim/assessment lineage, incident identity merge/split/allocation, and append-only snapshot suites are now executed in bounded CI. The append-only snapshot suite has **13 scenarios**, six PASS and seven REJECT.
- Legacy dataset source/revision graph: **286 incidents**, **858 unique source IDs**, **370 unique revision IDs** and **744 revision-to-source references**; zero duplicate or dangling references.
- Synthetic D/A/P non-mutation suite: **10 scenarios**, four PASS, five REJECT and one BLOCKED. Production operation integration remains NOT_RUN.
- All eight proposed JSON Schemas now pass Draft 2020-12 meta-validation (44 internal references checked, none broken or external). The machine-readable registry also maps 27 ledger families, two shared infrastructure families, ten report outputs, two artifact shapes and 43 schema branches. Its checker validates 29 family contracts for matching `record_type`, v2 schema version, required primary ID and closed-object semantics. These checks close the current proposal's meta-schema and family-mapping checks, not production schema approval, field completeness or freeze.
- The validation report remains **BLOCKED** because full v2 production reference resolution, complete production history/lineage, storage-layer immutability proof, production D/A/P operation integration, authorization/release implementation and independent certification remain NOT_RUN.
- No canonical production records, D/A/P values, public exports or pages were modified. No migration, validator deployment, merge or release is authorized.

The bounded tests are real executed evidence for the listed contracts. They must not be generalized into a claim that the entire 24-family model is complete, that the full production graph resolves, or that Decision 32 has passed.


## Family-count reconciliation — 22 December 2026

The current authoritative coverage matrix and reconciled record-family inventory identify **27 ledger record families**, plus two shared infrastructure record families (`issue_event` and `vocabulary_entry`). The vocabulary release manifest is a separate artifact-shape contract. Ten migration-report variants and the validation-run report are output artifacts, not ledger record families.

Earlier dated notes in this assessment refer to interim counts (24, 25 or 26) and are historical snapshots. They are superseded by the 27-family inventory and coverage matrix. The 27-family count does not imply that Decision 32 is complete: production reference resolution, complete lineage, semantic execution, storage proof and release gates remain open.


The current authoritative family count is 27 ledger record families plus the two shared infrastructure record families `issue_event` and `vocabulary_entry`; see the reconciled inventory and coverage matrix. Earlier 24/25/26-family counts in dated interim updates are historical and superseded.


## Execution reconciliation — 22 December 2026

This update supersedes the earlier blocker list in §3 wherever it conflicts with the current dispositions below, and supersedes any earlier statement that all fixtures remain unexecuted, schema meta-validation has not occurred, the validation contract/error catalogue remain only proposed, or the injury-wording correction is still outstanding.

### Verified bounded execution

At branch checkpoint `0fca36570b5c3c59c4c34824174ae4309c9861b4`, GitHub Actions validation run #2358 and GitLab backup #7863 both completed successfully. The validation artifact was `p1-v2-bounded-validation-run-report`, artifact ID `17505880363`, SHA-256 `f2dca3e82de756abb835ea52438946a66f091621b7e95ebea819d61dc7fa7db7`.

The executed bounded evidence includes:

- Eight proposed JSON Schema files pass Draft 2020-12 meta-validation; 44 internal references checked, none broken or external.
- The registry covers 27 ledger record families plus two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches. The 29 record-family contracts check branch existence, record type/version constants, required string primary IDs and closed-object policy.
- The bounded inventory discovers 37 fixture packs, 367 scenarios and 469 embedded record instances. Twenty-three scenarios are excluded from structural grading and 14 negative structural cases are not graded; these are not passes.
- The bounded cross-record resolver evaluated 91 fixture scenarios: 89 PASS and two BLOCKED.
- Source relationship/assessment/lineage semantics evaluated 30 scenarios: 11 PASS and 19 REJECT.
- Append-only snapshot semantics evaluated 13 scenarios: six PASS and seven REJECT.
- Synthetic D/A/P non-mutation semantics evaluated ten scenarios: four PASS, five REJECT and one BLOCKED.
- Legacy source/revision graph integrity checked 286 incidents, 858 unique source IDs, 370 unique revision IDs and 744 revision-to-source references, with zero duplicate or dangling references.
- The 70-code validation error catalogue was approved as v1.0.0; the validation contract is approved at design level.
- The two injury-oriented references in the migration contract were removed; the updated contract contains no injury references.

A PASS/REJECT result above means the bounded checker matched its expected outcome. It does not turn a deliberately rejected negative case into a successful business record, nor does it establish full-history or production-operation certification.

### Remaining blockers — current disposition

1. **Field-level and schema approval:** the proposed schemas are meta-valid and structurally cover the registered families, but are not frozen/approved production schemas. Required/optional/null semantics, identifier grammar, full domain constraints and any unresolved field-level decisions need a final consolidated review and explicit disposition.
2. **Whole-dataset semantics:** run global typed-reference resolution, identity/claim/source/assessment lineage, uniqueness, cardinality, partition disjointness and cross-record invariants over the complete pinned production record graph and history. Current resolver/lineage results are bounded fixture subsets.
3. **Unexecuted semantic and record-bearing cases:** reconcile every authored scenario to an executable, correctly classified test. Keep excluded, BLOCKED and NOT_RUN cases visible; do not promote them by editing expected outcomes. Include boundary, concurrency and recovery tests.
4. **Partition/allocation execution and arithmetic:** Decision 148 approving the `count_partition` and allocation-component model is recorded in the decision log. The remaining work is to prove evidence-backed non-overlap, current partition ownership, complete/incomplete partition boundaries, exact allocation arithmetic and D/A/P separation across the full pinned dataset. That design approval does not certify existing partitions or authorize allocation changes.
5. **Production append-only proof:** demonstrate durable append-only storage, immutable predecessor preservation, event-chain replay and atomic transaction/recovery against the actual persistence layer. Synthetic before/after snapshots are not storage proof.
6. **Operation-level D/A/P non-mutation:** exercise actual identity, claim, source reassessment, correction and publication operations and prove they cannot silently mutate D, A or P. The current D/A/P suite is synthetic only; production operation integration remains NOT_RUN.
7. **Publication and release runtime:** implement and test authorization/grant identity, policy versioning, revocation, signatures/authenticity, durable transaction consistency, atomic public-pointer changes, idempotency, bounded retries, outage recovery and stable errors.
8. **Ten-report and migration acceptance:** complete report-specific semantic schemas and acceptance criteria, exact source-to-target identity mapping, presence/null/empty preservation, deterministic artifacts, source/runtime pins, full dry-run reconciliation and rollback proof.
9. **Independent review and sign-off:** Credis's existing PASS remains valid for its bounded A–D review scope and must not be requested again for the same artifacts. Obtain a focused independent review of materially new consolidated specifications, executable evidence and production/migration controls not covered by that review.
10. **Release decision:** Decision 32 remains FAIL / NOT YET COMPLETE. No migration, production write, D/A/P recalculation, schema deployment, merge or publication is authorized by these bounded passes.

### Closure rule

The design/implementation tranche is not closed merely because the bounded CI is green. Close only after the blockers above have either been satisfied with pinned evidence and independent sign-off, or explicitly retained as out-of-scope with a maintainer-approved decision that does not misrepresent the system as production-ready. PR #383 and PR #384 remain draft and unmerged pending that decision.


## Update — Decision 157 event contract execution (22 December 2026)

The Decision 157 issue-event structural contract and bounded semantic checks have been tightened and executed.

- The issue-event JSON Schema now conditionally binds each of the five approved event kinds (opened, triaged, evidence_added, resolved, reopened) to its corresponding required payload fields and status value. An event labelled with one kind but carrying another kind's payload is structurally rejected.
- The bounded semantic checker now requires exactly one opened event at sequence 1 for each issue history and checks that a reopened event references the exact preceding resolution event.
- The issue/vocabulary fixture pack contains 17 scenarios; all 17 expected outcomes matched in CI. Added negative controls cover event-kind/payload mismatch, a history beginning with a non-opened event, and a reopened event pointing to the wrong prior event.
- Latest verified code commit: 50bcca9d5a25bbcf015ca4b1f0e2cbf2453dbf35.
- GitHub Actions run #2383 passed; GitLab backup #7889 passed. Validation artifact ID 17506376502, SHA-256 65fcaaeb86115a37fd98ad94c8eca16ff834da06851a18a00b9da6f88e76c4c4.

The latest bounded structural inventory is 38 fixture packs, 370 scenarios discovered and 513 embedded record instances checked. Three packs / 33 scenarios remain explicitly excluded from structural validation; 15 negative scenarios with structural errors are observed but not graded; 14 explicit negative structural outcomes are matched. The cross-record resolver evaluated 94 scenarios (92 PASS, two BLOCKED).

This closes only the identified Decision 157 payload/history subset. It does not prove durable append-only storage, complete issue/vocabulary reference resolution over production history, vocabulary manifest digest verification, authenticated actor identity, full-history semantic validity or production readiness. Earlier statements that all issue/vocabulary fixtures were unexecuted are superseded by this bounded result; NOT_RUN and BLOCKED production gates remain open.


## Update — shared issue-event proposal reconciliation (22 December 2026)

A second consistency audit found that the prose shared-infrastructure proposal still listed nine event kinds and permitted a null event hash without identifying the approved digest profile. That wording contradicted Decisions 157–159 and the now-executed schema/checker.

The proposal has been corrected: only the five approved event kinds remain; issue supersession is represented by issue identity lineage rather than a superseded event; materiality and affected gates are fixed by the opened event for this release (no unapproved post-opening mutation payload); and event_hash_profile is required as RFC8785-JCS-SHA256-v1. Persisted events require a verified digest.

The reconciled proposal snapshot is commit 13104bacc82b8a47279cc6f2c10173be73037c80. GitHub Actions run #2389 and GitLab backup #7892 passed; validation artifact 17506692138, SHA-256 915556dd4bedc07761a1b043c5280a3bbb776c136f3dd4261d80211baebc7458.

This resolves a documentation/specification contradiction only. It does not implement actor authentication, durable append-only storage, full-history replay or manifest/event digest verification against production records.


## Update — historical nullability and digest-profile vectors (22 December 2026)

The issue-event schema now permits null for occurred_at and actor_id, consistent with the shared field contract: unknown historical event time and actor identity remain unknown and are not fabricated. IVOC-018 is a positive structural/semantic control for these null values.

The canonical JSON digest fixture pack now includes pinned Decision 158/159 vectors for both issue_event and vocabulary_release_manifest, in addition to the validation-run-report vectors. All 12 digest fixture outcomes matched (ten PASS, two REJECT). This verifies the digest helper against synthetic event/manifest examples; production event/manifest digest verification and vocabulary release pin integrity remain NOT_RUN.

Verified implementation commit: 47e2062aa9fdc0fda49cb2f052a0cf2361b41a2e. GitHub Actions run #2397 and GitLab backup #7896 passed. Artifact ID 17505913070, SHA-256 99bc59ad88d74abbd554178ef96c599e64f61f0078f9ffd10383d3f5a34a9646.

Latest bounded inventory: 38 packs, 373 scenarios, 527 embedded records; three packs / 33 scenarios excluded, 15 negative structural observations not graded, and 14 explicit negative structural outcomes matched. Cross-record resolver: 95 scenarios (93 PASS, two BLOCKED). Issue/vocabulary: 18/18 outcomes matched. Digest profile: 12/12 outcomes matched.


## Update — materialized issue projection replay (22 December 2026)

The bounded Decision 157 checker previously compared only the separate projection fixture's terminal status/event ID. It now replays the event chain into the materialized issue record and compares the current projection fields: status, materiality, affected gates, unresolved question, next action, accumulated typed evidence references, resolution references/rationale and updated_by_event_id. IVOC-019 is a negative control for a materiality mismatch. Valid positive/blocking fixtures were corrected so their materialized issue records match their event histories.

The issue/vocabulary pack now has 19 scenarios, all 19 expected outcomes matched (six PASS, eleven REJECT, two BLOCK). This remains synthetic bounded replay, not whole-history production replay or durable storage proof.

Verified commit 40cb1840aa22e2bb7d4953a9d88afc8c1de3de61; GitHub Actions #2403 and GitLab backup #7899 passed. Artifact ID 17507405813, SHA-256 73e36392f3ddb3abf8a2350af5be029efb5c992f69cd28545294705ab4c2c20d.

Latest bounded inventory: 38 packs, 374 scenarios, 541 embedded records; three packs / 33 scenarios excluded, 15 negative structural observations not graded, 14 explicit negative structural outcomes matched. Cross-record resolver: 96 scenarios (94 PASS, two BLOCKED). Digest-profile fixtures: 12/12 expected outcomes matched.


## Update — Decision 128 publication-time authority reconciliation (22 December 2026)

A consistency review found stale wording in the shared-infrastructure proposal that still described publication-time authority as undecided and proposed source-level publication_time_claim_id / publication_time_status fields. That wording contradicted the approved Decision 128 claim-only model. The proposal now explicitly withdraws the source-level fields and records the approved rule: publication time is represented by a publication_time claim plus timing_assertion; exact source-version evidence is linked through claim_source_link; display dates are read-only projections only when unambiguous.

This is a documentation/specification reconciliation only. It does not authorize removal or mutation of legacy production fields, migration, or public-output changes. Verified specification snapshot: c86ced115b8318a8fe98dbae186ab5312e4619f0; GitHub Actions #2405 and GitLab backup #7900 passed. Artifact ID 17506669263, SHA-256 2be8fe31aaada77ab7c944b0071f42719a8dacbf48ee1b50a7c1d05ea4f17cfd.


## Update — migration contract approval recorded (21 December 2026)

The user's prior explicit approvals have now been carried into PR #383's migration contract. Approved: lossless preservation of evidence/provenance and historical P; D/A/P separation and explicit accepted/excluded/pending allocation model; the reviewed P1 inputs (nine candidates, D=53, eight partial/one full, P=39/14, two P indeterminacies and the separate Kyiv attribution exception); all prohibited-inference rules; all ten mandatory migration reports and minimum dry-run fixtures; and separate audit/schema/migration/validator/reconciliation/release gates.

The contract approval does not approve the P1 decision record/addendum, freeze the exact v2 schema, authorize production migration or canonical record changes, authorize D/A/P changes, merge either PR or release outputs. PR #383 remains open/draft/unmerged. Its approved contract was synchronized into PR #384 without merging either PR into the production/default branch.

Latest synchronized proposal commit: a35fd0f21351116f62b5fa2b1189abde6bc5389a. GitHub Actions #2416 and PR validation #2417 passed; GitLab backup #7906 passed. Artifact ID 17506533702, SHA-256 114fc58c57ee1de278a72318d1fcfbb7f5ab1f4fdd4e0287cc919578127c1e16.

The remaining closure gates are execution and independent assurance: full production v2 history/reference replay, durable append-only storage and predecessor preservation, production D/A/P operation non-mutation, completed read-only migration reports/dry-run/rollback, separate exact schema and P1 addendum approvals, and independent review/certification. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — synthetic frozen vocabulary manifest digest verification (22 December 2026)

The bounded Decision 157 issue/vocabulary runner now calls the shared RFC 8785 JCS/SHA-256 verifier for frozen vocabulary release manifests. Two new synthetic controls cover a valid frozen manifest (PASS) and a mismatched digest (BLOCK). The fixture pack now contains 21 scenarios; the pack's own `execution_status` remains NOT_RUN. Production vocabulary release verification, persisted issue-event digest verification, append-only storage proof and the complete semantic validator remain NOT_RUN.

The checker uses `V2-ISS-004` and `V2-ISS-005` for payload-shape and reopen-history findings, but those identifiers are absent from the frozen Decision 151 catalogue v1.0.0. Do not treat them as approved stable codes. This discrepancy requires a versioned catalogue amendment or an approved remapping before the full validator can be certified. The synthetic manifest-digest enhancement uses the existing `V2-VOC-004` blocker and does not change the frozen catalogue.


## Update — 22 December 2026: bounded P-bridge and compatibility regression

The proposal branch now carries a separate 227-row P inventory extension and a six-row P609→P616 crosswalk. The regression workflow validates five accepted components totaling +7 deaths, the explicit excluded disputed Sloviansk third-death claim, both transition rows, cumulative partial anchor statuses and temporal precision. P609→P610 (+1) and P610→P616 (+6) are now itemized and tested. This closes the missing incremental bridge; it does not close full cumulative P-history reconciliation.

The delayed-death audit wording has been corrected to ten non-initial delayed-death revisions representing eleven deaths across seven incidents. The ten-row revision crosswalk, proposed revision-kind map and source audit now agree. No canonical revision or death total was changed.

The compatibility inventory now records 42 items: 19 compatible, zero incompatible, 19 not applicable and four not tested. The P609→P616 bridge regression passed in P1 migration-audit workflow #25. The Ladder and Black Square remain pinned to the older Dec. 20 r3 source snapshot; their v2 consumer compatibility and refresh remain untested.

Latest P-bridge workflow: #25, successful, including seven bridge tests. The latest full fatality-ledger validation run is still in progress at branch head e6baff; do not treat the audit-workflow PASS as full v2 validation. Decision 32 remains FAIL / NOT YET COMPLETE.


## Update — 22 December 2026: approved issue-event error-code alignment

The Decision 157 issue-event checker no longer emits `V2-ISS-004` or `V2-ISS-005`, which are absent from the frozen Decision 151 catalogue v1.0.0. It now uses existing approved codes by failure class: `V2-VOC-001` for unknown event kinds or invalid controlled status values; `V2-SCH-003` for missing/wrong-type payload fields; `V2-REF-001` for malformed evidence references; and `V2-ISS-001` for invalid event ordering, opened-event cardinality and reopened-event predecessor links. Tests assert that every emitted checker code exists in the pinned catalogue. No catalogue amendment or new error code is introduced.
