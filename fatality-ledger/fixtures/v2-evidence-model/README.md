# Source-observation synthetic fixtures — proposed v0.1.0

**Status:** authored, not executed. These are synthetic fixtures only; they are not production data and have not been validated against a frozen JSON Schema or validator.

## Contents

- `source-observation-fixtures-v0.1.0-proposed.json`: ten independent fixture scenarios, with exact synthetic records and expected outcomes.

## Scope

Covers repeated retrieval, changed content, failed capture, metadata-only observation, inaccessible source with retained archive, unresolved condition, cross-source reference rejection, duplicate IDs, append-only history, and timestamp semantic separation.

## Interpretation

- `PASS` means the synthetic record set is expected to satisfy the approved design direction.
- `BLOCK` means a human issue/uncertainty gate is required; it is not a successful validation of source truth.
- `REJECT` means a validator must reject the invalid state.
- Expected `category` values are provisional semantic categories, **not stable validator error codes**.
- The fixture pack intentionally pins no validator version and declares `execution_status: NOT_RUN`.

## Known schema transition

The current tranche-1 draft still contains the provisional `source_version.observed_at` and version-level `source_condition` fields. The approved next revision moves capture-event time and condition history to `source_observation`; therefore these fixtures must be reconciled against the consolidated schema before executable validation. The legacy version fields are included only to reflect the currently documented transitional shape, not to endorse them as final normative fields.

No canonical data, D/A/P values, production records, validators, migration scripts or public outputs are touched.


## Current fixture triage

The authored pack contains ten cases. As of this revision, SOBS-001, SOBS-002, SOBS-004, SOBS-005, SOBS-007 and SOBS-008 are positive/negative record-set candidates for later executable validation. SOBS-003 and SOBS-006 are blocked pending the issue-record schema and resolvable issue references. SOBS-009 is blocked pending a before/after append-only mutation harness. SOBS-010 is blocked because publication-time provenance is not modeled, so a static validator cannot reliably distinguish copied observation time from an independently evidenced publication time. These are design blockers, not failed tests.


## Issue-event and vocabulary fixtures — proposed v0.1.0

- `issue-vocabulary-fixtures-v0.1.0-proposed.json`: twelve synthetic scenarios covering issue event replay, reopening, sequence/prior-link integrity, projection mismatch, resolution evidence, append-only mutation, pinned vocabulary membership, deprecated historical codes, immutable definitions and explicit code supersession.
- Maintainer approval on 21 December 2026 covers the issue-event and immutable vocabulary registry/release-manifest design direction. It does not freeze event-specific payload schemas, canonical serialization, hash rules, stable error codes or JSON Schema.
- The vocabulary release manifest is represented as a proposed fixture shape only; its exact normative record schema remains to be completed.
- All cases remain `NOT_RUN`. PASS/REJECT/BLOCK are expected outcomes, not observed test results. BLOCK means the scenario requires a capability or contract not yet implemented; it is not a pass.


## Publication-time provenance fixtures — proposed v0.1.0

- `publication-time-fixtures-v0.1.0-proposed.json`: ten synthetic cases for date-only precision, explicit timestamp offsets, unknown publication time, conflicting assertions, corroborating evidence, corrections, cross-source reference rejection, missing locators, precision conflict and separate first-publication/republication times.
- Decision 128 approved the claim-only model: canonical v2 source publication fields are removed, with publication time represented by a `publication_time` claim and linked `timing_assertion`. The fixtures remain unvalidated against frozen JSON Schema and unexecuted (`execution_status: NOT_RUN`).
- They do not authorize changing source records or removing legacy fields in production.


## Typed-reference fixtures — proposed v0.1.0

- `typed-reference-fixtures-v0.1.0-proposed.json`: ten synthetic cases covering fixed-target string references, valid mixed-family typed references, untyped multi-target strings, forbidden types, namespace/type mismatch, duplicate and dangling references, wrong representation for fixed-target fields, mixed array representation and extra object keys.
- All ten cases are synthetic and `NOT_RUN`; stable validator error codes and frozen JSON Schema remain outstanding.

## External evidence locator fixtures — proposed v0.1.0

- `evidence-locator-fixtures-v0.1.0-proposed.json`: ten synthetic cases covering URL, Git commit and archive-object locators; invalid types and URL forms; SHA-256 formatting; explicit timestamp offsets; exact object keys; source-version resolution; and rejection of bare strings.
- All cases remain `execution_status: NOT_RUN`; expected PASS/REJECT outcomes are specifications, not test results.

## Source-relationship fixtures — proposed v0.1.0

- `source-relationship-fixtures-v0.1.0-proposed.json`: ten synthetic cases covering a supported translation, unresolved derivation with unknown direction, undirected shared origin, self-link rejection, invalid direction/type combinations, source-version mismatch, missing evidence for a supported relationship, unknown relationship type and untyped evidence references.
- The `source_relationship` field contract is in tranche-1 successor §15. All fixtures are synthetic and `NOT_RUN`; vocabulary pinning, final schema and stable error codes remain open.
- Related copies are not independent corroboration of the same underlying report when dependence is established, but remain separate evidence of dissemination, timing, wording, corrections and publisher treatment.


Decision 131 approved the `source_relationship` design. See tranche-1 successor §15 and `source-relationship-fixtures-v0.1.0-proposed.json`. The ten synthetic fixtures remain `NOT_RUN`; source authority, reliability and independence remain separate dimensions.


## Source-assessment fixtures — proposed v0.1.0

- `source-assessment-fixtures-v0.1.0-proposed.json`: ten synthetic cases covering scoped reliability and authority assessments, pairwise independence with relationship evidence, missing/universal scope, forbidden numeric scoring, subject cardinality, absent independence evidence, invalid dimension, untyped references and supersession lineage.
- Decision 132's proposed `source_assessment` field contract is in tranche-1 successor §16. All fixtures remain `NOT_RUN`; final schema, controlled vocabulary pins and stable error codes remain outstanding.


## Decisions 143–145 — publication release and authorization fixtures — proposed v0.1.0

- `publication-release-controls-fixtures-v0.1.0-proposed.json`: ten synthetic cases for internal-versus-public checkpoint state, exact release authorization, preservation of the prior release on failure, corrections/retractions and artifact identity. Decision 143. All cases remain `NOT_RUN`.
- `atomic-publication-transaction-recovery-fixtures-v0.1.0-proposed.json`: ten synthetic cases for the publication commit point, pre/post-commit failures, durable-state recovery, idempotent retries and ambiguous outcomes. Decision 144. All cases remain `NOT_RUN`.
- `authorization-validity-revocation-audit-fixtures-v0.1.0-proposed.json`: ten synthetic cases for exact-scope authorization, expiry, revocation, audit linkage and non-retroactive policy changes. Decision 145. All cases remain `NOT_RUN`.
- These packs specify expected acceptance outcomes only. They are not executable test results; concrete identity, transaction, storage, signature, error-code and validator contracts remain open.


## Ten migration report contracts and schema

- `../schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json` defines the proposed structural JSON Schema for the ten report output types.
- `ten-migration-report-schema-fixtures-v0.2.0-proposed.json` contains 24 synthetic scenarios: 20 baseline cases plus four historical-P boundary cases. The fixture pack's declared `execution_status` remains `NOT_RUN`. A separate bounded runner generated synthetic candidate reports and matched all 24 expected schema/limited-semantic outcomes in GitHub Actions #2571 (12 PASS, 12 REJECT); this is not full production report acceptance or migration certification.
- The companion report contract is `../P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md` and defines row-level and cross-report acceptance criteria.


## Core evidence record schemas

- `../schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json` provides proposed structural branches for `source`, `source_version`, `source_observation`, `claim`, `claim_source_link` and `claim_assessment`.
- `core-evidence-record-schema-fixtures-v0.1.0-proposed.json` contains 12 synthetic positive/negative scenarios. All remain `NOT_RUN`.
- Semantic reference resolution, append-only enforcement, supersession graph integrity, vocabulary release pinning and source-version lineage remain validator responsibilities.


## Source relationship, assessment and identity schemas

- `../schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json` provides proposed structural branches for `source_relationship`, `source_assessment` and `incident_identity_decision`.
- `source-relationship-assessment-identity-fixtures-v0.1.0-proposed.json` contains six synthetic acceptance scenarios. All remain `NOT_RUN`.


## Tranche-two ledger schemas and publication control

- `../schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json` provides proposed structural branches for seven tranche-two families: fatality_unit, count_cohort, scope_decision, p_checkpoint, p_contribution, p_transition and timing_assertion.
- `tranche-two-ledger-record-schema-fixtures-v0.1.0-proposed.json` contains 14 synthetic acceptance scenarios; all remain `NOT_RUN`.
- `../schemas/p1-v2-publication-attempt-1.0-proposed.schema.json` defines the separate append-only publication_attempt event record.
- `publication-attempt-event-schema-fixtures-v0.1.0-proposed.json` contains eight synthetic scenarios; all remain `NOT_RUN`.
- Cohort non-overlap, allocation arithmetic, transition sequence/idempotency and publication-attempt state/authorization binding require semantic validation; schema parsing is not execution.


## Count partition and allocation cardinality

- Decision 148 is represented in `../schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json`: the schema now includes `count_partition`, partition IDs on units/cohorts, partition binding on scope decisions and one typed `component_refs` allocation array.
- `count-partition-allocation-cardinality-fixtures-v0.1.0-proposed.json` contains ten synthetic scenarios. All remain `NOT_RUN`.
- Evidence-backed pairwise disjointness, cross-partition membership uniqueness, allocation sums, cohort indivisibility and D=0 snapshot validation remain semantic checks.


## Tranche-three governance and migration schemas

- `../schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json` provides proposed structural branches for nine families: revision_annotation, issue, legacy_mapping, reassessment, p_public_correction, a_certification, migration_reconciliation, review_signoff and dry_run_manifest.
- `tranche-three-governance-migration-schema-fixtures-v0.1.0-proposed.json` contains 18 synthetic scenarios; all remain `NOT_RUN`.
- External artifacts use Decision 130 evidence_locator objects under Decision 149. Cross-record, certification, review independence, report completeness and dry-run execution semantics remain validator requirements.


## Issue-event and vocabulary infrastructure

- `../schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json` provides structural branches for `issue_event`, `vocabulary_entry` and `vocabulary_release_manifest`.
- `issue-vocabulary-fixtures-v0.1.0-proposed.json` contains 14 synthetic scenarios. Issue-event evidence references now use typed references and events carry a vocabulary release ID. All remain `NOT_RUN`.
- Event-chain sequencing, issue projection replay, payload-by-kind checks, append-only protection, vocabulary uniqueness, pinned-release membership and hash verification remain semantic/runtime gates.


## Validation contract and error-code fixtures

- `../P1-V2-VALIDATION-CONTRACT-AND-ERROR-CATALOGUE-PROPOSED-2026-12-21.md` defines the proposed read-only validation phases, result envelope, severity rules and 70 proposed stable error codes.
- `validation-error-catalogue-fixtures-v0.1.0-proposed.json` contains 14 synthetic expected-outcome cases. All remain `NOT_RUN`.
- Codes are not frozen or implemented; no validation result is implied.


## Validation-run result artifact

- `../schemas/p1-v2-validation-run-report-1.0-proposed.schema.json` defines the proposed validation output envelope and finding shape.
- `validation-run-report-schema-fixtures-v0.1.0-proposed.json` contains eight synthetic scenarios, pinned to error catalogue `1.0.0`. All remain `NOT_RUN`.


## Presence-aware raw-value capture

- `presence-aware-raw-value-capture-fixtures-v0.1.0-proposed.json` contains eight Decision 152 scenarios. All remain `NOT_RUN`.
- The tranche-three schema uses `raw_value_capture` for legacy raw/proposed values, distinguishing present, explicit null and absent. The immutable source snapshot remains authoritative for exact lexical token bytes.


## Legacy mapping cardinality and transformations

- `legacy-mapping-cardinality-transformation-fixtures-v0.1.0-proposed.json` contains ten Decision 153 scenarios. All remain `NOT_RUN`.
- Each one-to-many destination must have its own justification, transformation, evidence and approval. Many-to-one collisions require independent reconciliation. Target paths resolve against pinned schemas; path grammar remains open.


## Reassessment and A certification

- `reassessment-A-certification-fixtures-v0.1.0-proposed.json` contains ten Decision 51/52 scenarios. All remain `NOT_RUN`.
- The schema now preserves prior assessments and requires exact versioned decision/partition pins and independent reproducibility for a certified A result. A remains separate from P.


## Scope decision approval

- `scope-decision-approval-fixtures-v0.1.0-proposed.json` contains four Decision 155 scenarios. All remain `NOT_RUN`.
- Adjudicated is not the same as approved. Certified A uses only explicitly approved current decisions with confirmed partitions.


## Additional tranche-three and certification fixtures

- `presence-aware-raw-value-capture-fixtures-v0.1.0-proposed.json` — eight Decision 152 scenarios.
- `legacy-mapping-cardinality-transformation-fixtures-v0.1.0-proposed.json` — ten Decision 153 scenarios applying previously approved Decision 50.
- `reassessment-A-certification-fixtures-v0.1.0-proposed.json` — ten Decision 154 scenarios applying previously approved Decisions 51–52.
- `scope-decision-approval-fixtures-v0.1.0-proposed.json` — four Decision 155 scenarios.
- All remain `NOT_RUN`; no fixture pass is claimed.


## JSON Pointer mapping paths

- `json-pointer-mapping-path-fixtures-v0.1.0-proposed.json` contains eight Decision 156 scenarios. All remain `NOT_RUN`.
- Source/target mapping paths use non-empty RFC 6901 JSON Pointer; no dotted notation, wildcards, implicit array traversal or `-` append token.


## Shared issue/vocabulary infrastructure — Decision 157

The existing `p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json` now specifies strict payload variants for five issue event kinds and the structural vocabulary entry/release-manifest contracts. The 14 `IVOC` fixtures were aligned to include all five event-kind vocabulary entries and pinned manifest membership. Null manifest hashes are draft-only; frozen release hash verification remains an execution gate. All fixtures remain NOT_RUN.


## Bounded structural runner

`scripts/run_p1_v2_structural_fixtures.py` is the first executable v2 check. It meta-validates the proposed Draft 2020-12 schema files and structurally validates embedded record payloads in fixture scenarios. It does not execute descriptive-only scenarios, infer their inputs, or grade semantic expectations where a fixture does not identify the validation layer.

Run it after installing the pinned dependency:

```sh
python -m pip install --requirement requirements-v2-validation.txt
python scripts/run_p1_v2_structural_fixtures.py
python -m unittest discover -s tests -p 'test_p1_v2_structural_fixtures.py'
```

The runner reports scenarios without record payload separately. It leaves every fixture pack's `execution_status` unchanged. Negative scenarios are observed but not graded as structural or semantic negatives unless their validation layer is explicit. Cross-record references, issue replay, history/immutability, D/A/P invariants, authorization, release and migration gates remain `NOT_RUN`; this runner is not the production v2 validator and cannot certify the migration.


## First bounded structural CI result (21 December 2026)

[Workflow run 2128](https://github.com/abdymok/40/actions/runs/50867779458) passed at commit `38479ad1ee7a81739d605a590826b0add0d3d52a`. Eight proposed schema files passed Draft 2020-12 meta-validation; 41 record/report branches registered. The runner discovered 342 in-scope scenarios across 34 packs and checked 105 embedded records. All 11 positive scenarios with record payloads passed structural validation. 322 scenarios had no embedded record payload; ten transitional source-observation scenarios were explicitly excluded pending reconciliation. One negative scenario's structural errors were observed but not graded because the expected rejection layer is unspecified. Fixture-pack `execution_status` fields were not changed; all remain `NOT_RUN`. Semantic checks remain outside this runner.


## Decision 157 bounded semantic fixture checker

`scripts/check_p1_v2_issue_vocabulary_fixtures.py` evaluates the 14 synthetic IVOC scenarios for issue sequence/prior links, projection replay, evidence-backed resolution, exact vocabulary release membership, duplicate codes, immutable definitions and explicit supersession. Storage-level append-only protection and canonical manifest digest verification remain BLOCKED/NOT_RUN where the required harness or canonicalization is absent. The checker does not mutate the fixture pack's `execution_status` field and is not the full v2 semantic validator.


## Latest CI result — Decision 157 semantic subset

[Workflow 2135](https://github.com/abdymok/40/actions/runs/50868386002) passed. The structural runner validated eight schema files and 41 branches, checked 112 embedded record instances, and accepted all 11 positive record-bearing scenarios. Across 34 packs it found 344 in-scope scenarios: 322 had no embedded record payload; ten transitional source-observation scenarios were excluded pending reconciliation. The bounded Decision 157 semantic checker matched all 14 outcomes (5 PASS, 7 REJECT, 2 BLOCK). The two BLOCK results preserve the append-only storage harness and canonical digest verification as NOT_RUN. Fixture packs remain NOT_RUN; the full semantic validator remains unimplemented.


## Decision 156 bounded JSON Pointer checker

`json-pointer-mapping-path-fixtures-v0.1.0-proposed.json` now carries concrete synthetic documents and pointer inputs for all eight JPOI scenarios. `scripts/check_p1_v2_json_pointer_fixtures.py` checks RFC 6901 escaping and resolution, non-empty field paths, wildcard/append rejection, exact array indices and unresolved targets. It does not verify production source/target pins or run transformations. The pack remains `NOT_RUN` until CI executes the bounded checker; no pointer-specific stable error codes are invented.


## Decision 156 bounded checker result

[Workflow 2141](https://github.com/abdymok/40/actions/runs/50868808015) passed. All eight JPOI expected outcomes matched using concrete synthetic documents: nested/escaped paths passed; dotted/empty paths, invalid escapes, wildcard/append tokens, leading-zero array indices and unresolved targets were rejected. Production source/target pin verification and transformation execution remain NOT_RUN. The fixture pack's `execution_status` was not changed.


## Bounded typed-reference checker result

[Workflow 2145](https://github.com/abdymok/40/actions/runs/50869317973) passed. All 11 TREF expected outcomes matched (2 PASS, 7 REJECT, 2 BLOCK). ID namespace prefixes were loaded from the proposed schema definitions. The checker covered fixed-target strings, typed multi-family objects, field target restrictions, namespace mismatch, duplicates, missing targets and references outside the exact synthetic pin using Decision 151 codes V2-REF-001–005. Production pin integrity remains NOT_RUN; the fixture pack's execution status was not changed.


## Pinned bounded validation-run artifact

[Workflow 2157](https://github.com/abdymok/40/actions/runs/50870550967) generated and uploaded a schema-valid `validation_run_report` artifact ([JSON](https://github.com/abdymok/40/actions/runs/50870550967/artifacts/17466988887)). It contains 59 source pins, eight schema pins and three synthetic vocabulary-release pins. Its overall state is BLOCKED because full cross-record, history, domain, authorization/release and migration checks remain unexecuted. It reports 345 in-scope scenarios, 323 without record payloads and ten excluded transitional scenarios. The report digest is null pending canonicalization approval.



## Bounded cross-record reference pass

The CI runner `scripts/check_p1_v2_cross_record_references.py` now indexes record-bearing synthetic scenarios and resolves schema-namespaced scalar IDs plus explicit `{record_type, record_id}` references within each scenario's exact record set. It applies the frozen Decision 151 codes `V2-REF-002`, `V2-REF-003` and `V2-REF-004` only to their approved meanings. A target absent from the scenario's pinned record set is BLOCKED, not treated as a pass. Findings are retained in the bounded validation-run report with deterministic keys. This is not full production dataset pin verification, full cross-record validation, or execution of the fixture packs; pack-level `execution_status` remains `NOT_RUN`.


## Latest bounded cross-record run

Workflow [2166](https://github.com/abdymok/40/actions/runs/50872121844) passed with the new resolver and report integration. It checked 100 references across 112 records in 22 record-bearing scenarios: six PASS and 16 BLOCKED, with 43 `V2-REF-003` findings. Those findings come from partial scenario-local datasets in the issue/vocabulary and publication-time packs; they are not production-data findings. The generated report carries the findings and remains overall BLOCKED. [Validation-run artifact](https://github.com/abdymok/40/actions/runs/50872121844/artifacts/17467898219).


## Fixture dependency closure

Workflow [2177](https://github.com/abdymok/40/actions/runs/50873345975) passed after adding the synthetic issue, claim, scope-decision, partition, source, source-version and claim-source-link targets needed by positive/self-contained cases. The structural runner checked 154 embedded records; all 11 positive record-bearing scenarios passed. The cross-record resolver checked 140 references across 22 scenarios: 20 PASS and two BLOCKED. The remaining blockers are intentional negative fixtures: IVOC-004 references a missing prior issue event; PUBTIME-007 references a missing source version. They remain blockers, not passes. [Latest validation-run artifact](https://github.com/abdymok/40/actions/runs/50873345975/artifacts/17468383361).


## Latest Decision 157–159 status — 22 December 2026

The issue/vocabulary fixture pack now contains 17 synthetic scenarios. The bounded semantic checker matched all 17 expected outcomes, including controls for event-kind/payload mismatch, a non-opened first event and an incorrect prior-resolution reference. The proposed issue-event schema conditionally binds all five approved kinds to their strict payloads.

The shared infrastructure proposal has been reconciled with Decisions 157–159: the approved event kinds are opened, triaged, evidence_added, resolved and reopened; issue supersession uses issue identity lineage; materiality and affected-gate values are fixed at opening for this release; and persisted event digests require the RFC8785-JCS-SHA256-v1 profile.

Verified implementation snapshot: commit 50bcca9d5a25bbcf015ca4b1f0e2cbf2453dbf35; GitHub Actions #2383 and GitLab backup #7889 passed. The subsequent shared-proposal specification snapshot is commit 13104bacc82b8a47279cc6f2c10173be73037c80; GitHub Actions #2389 and GitLab backup #7892 passed.

These bounded passes do not establish durable append-only storage, actor authentication, complete production-history replay or canonical vocabulary/event digest verification. The fixture pack's declared execution_status remains unchanged; execution evidence is recorded in CI and the bounded validation report.


## Historical nullability and digest vectors — 22 December 2026

IVOC-018 confirms that unknown historical issue-event occurred_at and actor_id values remain null rather than being inferred. The proposed issue-event schema permits these explicit nulls while retaining required recorded_at and event_hash_profile fields.

The canonical digest fixture pack now contains 12 pinned vectors; all 12 expected outcomes matched in CI (10 PASS, 2 REJECT). Two new vectors cover issue_event and vocabulary_release_manifest using RFC8785-JCS-SHA256-v1. This verifies synthetic digest computation only; production event/manifest verification remains NOT_RUN.

Latest verified implementation: commit 47e2062aa9fdc0fda49cb2f052a0cf2361b41a2e; GitHub Actions #2397 and GitLab backup #7896 passed. Artifact ID 17505913070; SHA-256 99bc59ad88d74abbd554178ef96c599e64f61f0078f9ffd10383d3f5a34a9646.


## Materialized issue projection replay — 22 December 2026

The Decision 157 semantic checker now replays each synthetic issue event chain into the materialized issue record and checks the current projection fields, including status, materiality, affected gates, unresolved question, next action, accumulated evidence references, resolution fields and terminal event ID. IVOC-019 rejects a projection whose materiality conflicts with the opening event. The issue/vocabulary pack now contains 19 scenarios; all 19 expected outcomes matched (6 PASS, 11 REJECT, 2 BLOCK).

Verified implementation commit 40cb1840aa22e2bb7d4953a9d88afc8c1de3de61; GitHub Actions #2403 and GitLab backup #7899 passed. Artifact ID 17507405813; SHA-256 73e36392f3ddb3abf8a2350af5be029efb5c992f69cd28545294705ab4c2c20d. Production whole-history replay and durable storage proof remain NOT_RUN.


## Decision 128 publication-time authority clarification — 22 December 2026

Decision 128 approved claim-only publication-time authority: no independently writable published_at or published_date fields in canonical v2 source records. Each publication-time assertion is a publication_time claim linked to a timing_assertion, with evidence through exact claim-source links and source versions. A displayed date is a read-only projection only when unambiguous. This approval does not authorize deletion or mutation of legacy production fields or public outputs. Exact reference typing and deterministic projection implementation remain open.

## First-class incident entity — proposed v0.1.0

- `incident-entity-reference-fixtures-v0.1.0-proposed.json` adds a self-contained incident entity and a typed claim reference, plus a dangling-reference negative control. The records are synthetic; the pack remains `NOT_RUN` until CI executes it. It does not allocate production IDs or claim completion of the 291-row legacy crosswalk.
