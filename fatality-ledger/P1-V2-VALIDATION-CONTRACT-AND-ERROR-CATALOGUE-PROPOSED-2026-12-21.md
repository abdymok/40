# P1 v2 validation contract and proposed stable error catalogue

**Date:** 21 December 2026  
**Status:** APPROVED DESIGN CONTRACT v1.0.0 — NOT IMPLEMENTED OR EXECUTED  
**Scope:** Deterministic structural and semantic validation for the v2 evidence ledger, adjudication, P history, release controls and migration artifacts.

## 1. Purpose and boundary

This document defines the approved v1.0.0 validation contract and stable machine-readable error-code catalogue under Decision 151. The catalogue is frozen as a design contract; no code in this document is evidence that a validator exists or that any fixture has passed.

The validator is read-only. It must not repair records, infer missing values, create IDs, normalize raw legacy values, rebalance D/A/P, merge incidents, split cohorts, choose a source, resolve an issue, or update a public release. It reports findings and exits with a status; remediation is a separate authorized operation.

## 2. Required validation phases

1. **Input and pin integrity:** verify repository/commit/file/blob/content pins, schema bundle version, vocabulary release pins, configuration and runtime identity before interpreting records.
2. **Structural validation:** parse JSON/JSONL, select exactly one record/report schema branch, enforce required fields, JSON types, identifier grammar, enums, nullability and additional-property policy.
3. **Reference resolution:** resolve every typed/fixed-target reference within the same pinned dataset; verify record family, identifier namespace, target existence and uniqueness.
4. **History and lineage:** validate append-only event sequences, supersession chains, incident identity lineage, source-version ownership, issue-event replay, publication-attempt event history and correction links.
5. **Domain invariants:** validate fatality-unit/cohort/partition disjointness; D snapshot and scope allocation arithmetic; A projection; P checkpoint and signed transition arithmetic; temporal precision; claim/source evidence relationships.
6. **Authorization and release gates:** verify exact artifact/action authorization, attempt state transitions, durable commit identity, idempotency, recovery state and unchanged public pointer on pre-commit failure.
7. **Migration and certification gates:** verify all ten reports, complete row coverage, source/target pins, raw-value preservation, fixture/validator outputs, D/A/P reconciliations, independent review, read-only dry-run and rollback evidence.
8. **Deterministic result assembly:** emit one validation artifact with stable ordering, stable codes, explicit blockers and no silent omission.

Phases are ordered; a missing/invalid upstream pin blocks dependent semantic conclusions. A blocked check is not a pass. A report must distinguish `NOT_RUN`, `PASS`, `FAIL` and `BLOCKED`; missing results are never treated as success.

## 3. Result envelope

A validation run artifact must include at least:

- `validation_run_id`, `validator_version`, `schema_bundle_version`, and the exact source dataset/repository/commit/blob pins;
- exact configuration digest, runtime/tool versions, vocabulary release IDs and manifest digests;
- `started_at`, `completed_at`, `executed_by`, and explicit `read_only` declaration;
- overall state `NOT_RUN`, `PASS`, `FAIL` or `BLOCKED`;
- counts by severity and code, plus the complete ordered `findings` array;
- each finding's `code`, `severity`, `stage`, affected typed record references, relevant evidence/artifact locators, concise description, expected/actual condition and remediation guidance;
- explicit `checks_not_run` and unresolved dependencies; no absent check may be implied to have passed.

Finding order is deterministic: validation phase, error code, record type, record ID, then stable finding key. Timestamps and nondeterministic runtime details must not affect the logical finding order. Duplicate findings are collapsed only when their stable finding keys are identical; source/evidence references are retained.

## 4. Severity and exit-state rules

| Severity | Meaning | Effect |
|---|---|---|
| `info` | Provenance or non-blocking observation | Does not fail a gate |
| `warning` | Known limitation that does not currently violate an invariant | Must be disclosed; may block a stricter downstream gate |
| `error` | A defined structural or semantic invariant is violated | Overall `FAIL` |
| `blocker` | Required conclusion cannot be established safely because evidence/pin/authorization is absent or uncertain | Overall `BLOCKED` |
| `fatal` | Integrity, unauthorized write, mutation or rollback safety breach | Overall `FAIL`; stop dependent processing and preserve evidence |

Overall `PASS` is allowed only when every required check for the declared gate ran and passed, with no `error`, `blocker` or `fatal` finding. `NOT_RUN` is reserved for an execution that did not occur. `BLOCKED` means a required upstream dependency prevented a conclusion; it is not equivalent to `FAIL` or `PASS`.

## 5. Proposed stable error codes

Codes below are approved stable identifiers for catalogue v1.0.0. Their meanings must not be reused for different conditions after freeze. If a rule changes materially, add a new code or versioned rule; do not silently repurpose an existing code.

| Code | Condition | Severity | Validation stage |
|---|---|---|---|
| `V2-SCH-001` | schema_version unsupported or inconsistent | error | Structural validation |
| `V2-SCH-002` | unknown record_type or no matching schema branch | error | Structural validation |
| `V2-SCH-003` | required field absent or wrong JSON type | error | Structural validation |
| `V2-SCH-004` | undeclared additional property | error | Structural validation |
| `V2-SCH-005` | identifier prefix/UUID syntax invalid | error | Structural validation |
| `V2-SCH-006` | date/time format or precision representation invalid | error | Structural validation |
| `V2-REF-001` | typed reference shape invalid or mixed with bare string | error | Reference resolution |
| `V2-REF-002` | reference record_type and ID namespace disagree | error | Reference resolution |
| `V2-REF-003` | reference target absent from pinned dataset | blocker | Reference resolution |
| `V2-REF-004` | duplicate logical reference in one collection or assignment | error | Reference resolution |
| `V2-REF-005` | reference resolves outside the declared dataset/release pin | blocker | Reference resolution |
| `V2-SRC-001` | source version parent/source ownership mismatch | error | Source lineage |
| `V2-SRC-002` | content hash and hash algorithm are not both present or both null | error | Source integrity |
| `V2-SRC-003` | observation points to a version belonging to another source | error | Source lineage |
| `V2-CLM-001` | claim-source link does not resolve to the stated claim and source version | error | Claim evidence |
| `V2-CLM-002` | claim assessment cites evidence links belonging to another claim | error | Claim assessment |
| `V2-CLM-003` | claim or assessment supersession graph branches or cycles | error | Claim history |
| `V2-IID-001` | identity match/merge/split lacks required predecessor/successor cardinality | error | Incident identity |
| `V2-IID-002` | identity decision allocates claim/evidence to invalid or unresolved incident lineage | blocker | Incident identity |
| `V2-PAR-001` | partition contains a duplicate component reference | error | Count partition |
| `V2-PAR-002` | pairwise unit/cohort disjointness is unproven or contradicted | blocker | Count partition |
| `V2-PAR-003` | component appears in concurrent active partitions for one incident | error | Count partition |
| `V2-PAR-004` | confirmed complete partition component total differs from D snapshot | error | Count partition |
| `V2-PAR-005` | partition component total exceeds known D snapshot | error | Count partition |
| `V2-PAR-006` | partition arithmetic attempted with unknown D snapshot | blocker | Count partition |
| `V2-SCP-001` | scope decision references wrong, blocked or provisional partition | blocker | Scope allocation |
| `V2-SCP-002` | component is allocated more than once in one current decision | error | Scope allocation |
| `V2-SCP-003` | allocation quantity differs from referenced component total | error | Scope allocation |
| `V2-SCP-004` | cohort split across dispositions without successor cohort/partition | error | Scope allocation |
| `V2-SCP-005` | complete allocation lacks confirmed complete partition or exact D coverage | error | Scope allocation |
| `V2-SCP-006` | unrepresented remainder assigned a disposition or included in A | error | Scope allocation |
| `V2-SCP-007` | A projection differs from accepted allocation quantities | error | A calculation |
| `V2-SCP-008` | D=0 accepted without a complete evidence-backed zero snapshot/partition | blocker | D=0 and A=0 |
| `V2-PTR-001` | P transition predecessor missing, stale or out of order | error | P transition |
| `V2-PTR-002` | successor P does not equal predecessor P plus signed delta | error | P transition |
| `V2-PTR-003` | successor P is negative | error | P transition |
| `V2-PTR-004` | idempotency key reused with different canonical content | error | P transition |
| `V2-PTR-005` | multiple accepted successors branch from one predecessor in one series | error | P transition |
| `V2-PTR-006` | complete component deltas do not sum to signed total delta | error | P transition |
| `V2-PTR-007` | reattribution has no evidenced offsetting component movements | error | P transition |
| `V2-REL-001` | publication commit lacks successful exact-scope authorization | blocker | Publication authorization |
| `V2-REL-002` | authorization does not bind exact action/series/checkpoint/artifact digest | error | Publication authorization |
| `V2-REL-003` | authorization expired, revoked, denied or outside scope before commit | blocker | Publication authorization |
| `V2-REL-004` | committed event lacks durable release identity or commit time | error | Publication transaction |
| `V2-REL-005` | pre-commit failure changed the current public release pointer | fatal | Publication transaction |
| `V2-REL-006` | ambiguous attempt was retried or resolved without durable-state inspection | blocker | Publication recovery |
| `V2-REL-007` | publication attempt event sequence/state transition is invalid | error | Publication event history |
| `V2-REL-008` | prior publication attempt event was mutated or deleted | fatal | Append-only integrity |
| `V2-TIM-001` | value_kind has zero or multiple active temporal representations | error | Temporal semantics |
| `V2-TIM-002` | interval endpoints are reversed or incompatible | error | Temporal semantics |
| `V2-TIM-003` | precision or timezone is upgraded beyond source evidence | error | Temporal semantics |
| `V2-MIG-001` | required migration report, fixture or validator artifact missing | blocker | Migration reconciliation |
| `V2-MIG-002` | source/target artifact pin or digest mismatch | error | Migration provenance |
| `V2-MIG-003` | legacy raw value or type differs from pinned source | fatal | Legacy preservation |
| `V2-MIG-004` | reconciliation reports pass despite unresolved material mismatch | error | Migration reconciliation |
| `V2-MIG-005` | output differs across deterministic reruns with identical pins/config | error | Determinism |
| `V2-ISS-001` | issue-event sequence gap, duplicate or invalid prior-event link | error | Issue history |
| `V2-ISS-002` | issue projection differs from replay of terminal event | error | Issue projection |
| `V2-ISS-003` | issue resolved/superseded without evidence and rationale | error | Issue resolution |
| `V2-VOC-001` | code absent from the exact pinned vocabulary release | error | Vocabulary registry |
| `V2-VOC-002` | duplicate code within one vocabulary name/release | error | Vocabulary registry |
| `V2-VOC-003` | existing vocabulary definition mutated instead of superseded | fatal | Vocabulary immutability |
| `V2-VOC-004` | vocabulary release pin lacks verifiable manifest integrity | blocker | Vocabulary release |
| `V2-REV-001` | revision kind inferred from numeric direction or unreviewed mapping | error | Revision mapping |
| `V2-ACERT-001` | A marked certified with missing independent review/reconciliation/validation or material blocker | blocker | A certification |
| `V2-REVW-001` | reviewer not independent or conflict disclosure absent | blocker | Independent review |
| `V2-REVW-002` | review sign-off does not pin exact reviewed artifact versions | error | Independent review |
| `V2-DRY-001` | dry run missing required fixture/report/validator/rollback artifact | blocker | Dry-run acceptance |
| `V2-DRY-002` | dry run attempted or completed a canonical-data write | fatal | Read-only execution |
| `V2-DRY-003` | rollback test failed or source snapshot not restored | fatal | Rollback acceptance |

## 6. D/A/P and scope safety invariants

- D is the documented-death evidence measure; A is accepted allocation quantity; P is the actual historical public checkpoint. No measure is derived from another.
- A equals accepted allocations in the current valid scope decisions only. Excluded, pending, unallocated and unknown quantities do not contribute.
- A complete count partition must be evidence-backed, disjoint and reconcile to its D snapshot. An incomplete partition retains a derived unrepresented remainder that cannot be allocated.
- A=0 requires a valid adjudicated zero-D or otherwise fully adjudicated complete decision as applicable; absence of records is not zero.
- P checkpoints preserve published totals. P transitions use signed deltas and exact predecessor/successor arithmetic. Partial composition remains partial/unknown.
- No injury data model or injury cohort is permitted.

## 7. Publication safety invariants

- An internally valid checkpoint is not a public release.
- A committed publication attempt requires authorization bound to exact release action, series, checkpoint and artifact digest.
- Prepared/failed/aborted/ambiguous attempts cannot advance the public pointer. Ambiguous outcomes require durable-state inspection and quarantine.
- A pre-commit failure leaves the prior public release unchanged. A post-commit recovery reads durable state; no blind retry or guessed rollback.
- Corrections and retractions are new authorized append-only events; prior release and authorization history remain intact.

## 8. Open dependencies before freeze

- Complete JSON Schema meta-validation and cross-schema reference registry.
- Final identifier namespaces, including any family-specific ID aliases, and exact vocabulary release schema.
- Canonicalization/hash algorithm for transition idempotency and event/manifests where byte identity alone is insufficient.
- Exact semantic rules for incident merge/split allocation, claim supersession, source relationship cardinality, time interval edge cases, and source independence assessment.
- Executable cross-record validator, stable error-code implementation, deterministic result serialization and exit-state mapping.
- Fault-injection harness for publication atomicity/recovery, authorization revocation races, idempotent retries, append-only mutation detection, dry-run read-only enforcement and rollback.
- Pinned test corpus with all fixtures converted to exact inputs, expected findings/codes and actual outputs.

## 9. Explicit non-actions and status

No validator code has been implemented or deployed by this document. No fixture has been executed. No canonical data, D/A/P value, production record, public page, PR merge or release is changed or authorized.

**Status: approved validation design v1.0.0; implementation and execution remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.**


## 10. First bounded structural runner execution (21 December 2026)

The separate bounded structural runner completed in [workflow run 2128](https://github.com/abdymok/40/actions/runs/50867779458), commit `38479ad1ee7a81739d605a590826b0add0d3d52a`. All eight proposed schema files passed Draft 2020-12 meta-validation; 41 record/report branches were registered. It checked 105 embedded records, and all 11 positive scenarios with record payloads were structurally valid. It found 342 in-scope scenarios across 34 packs: 322 had no embedded record payload, and ten transitional source-observation scenarios were explicitly excluded pending reconciliation. All fixture-pack execution labels remain NOT_RUN. This does not implement the eight-phase semantic validator or satisfy the required validation-run result artifact; cross-record semantics, deterministic finding codes/order, read-only proof, release/migration gates and certification remain open. The first run also exposed and corrected a duplicate `required` entry in the migration report schema, a typed source-subject omission in the claim schema, and untyped references in publication-time fixtures.


## 11. Bounded Decision 157 semantic execution

The separate issue/vocabulary semantic checker passed in [workflow 2135](https://github.com/abdymok/40/actions/runs/50868386002): all 14 IVOC expected outcomes matched (5 PASS, 7 REJECT, 2 BLOCK). It implements only the bounded checks listed in the companion fixture plan and emits the approved Decision 151 codes for the covered conditions. Append-only storage proof, frozen-release canonical digest verification and cross-record target existence remain NOT_RUN. The structural runner in the same workflow passed all eight schema meta-validations, registered 41 branches, checked 112 embedded record instances and accepted all 11 positive record-bearing scenarios. Of 344 in-scope scenarios, 322 have no embedded record payload; ten transitional source-observation scenarios are excluded pending reconciliation. The fixture packs remain NOT_RUN. The full eight-phase semantic validator and validation-run artifact remain outstanding.


## 12. Bounded Decision 156 JSON Pointer execution

The eight JPOI cases passed their bounded checker in [workflow 2141](https://github.com/abdymok/40/actions/runs/50868808015), commit `73ea4631e9fea81f7d2a4a55083c06139d609770`. All expected outcomes matched against supplied synthetic documents. The checker covers RFC 6901 escaping and resolution, field-path non-emptiness, wildcard/append rejection, canonical array indices and unresolved target rejection. It does not verify production source/target pins or execute mapping transformations. The approved error catalogue contains no pointer-specific code, so no code was invented. The full reference/migration validator remains outstanding.


## 13. Bounded typed-reference resolution execution

[CI workflow 2145](https://github.com/abdymok/40/actions/runs/50869317973) passed all 11 TREF cases (2 PASS, 7 REJECT, 2 BLOCK). The checker reads ID namespace patterns from proposed schema definitions and tests fixed-target strings, typed multi-family references, allowed target types, namespace/type agreement, duplicates, missing targets and targets outside the exact synthetic pin. It uses the frozen Decision 151 V2-REF-001–005 codes. This is synthetic fixture resolution only; production repository/commit/release pin verification and full cross-record validation remain NOT_RUN.


## 14. Bounded validation-run report artifact

[Workflow 2157](https://github.com/abdymok/40/actions/runs/50870550967) generated, schema-validated and uploaded the bounded `validation_run_report` ([artifact](https://github.com/abdymok/40/actions/runs/50870550967/artifacts/17466988887)). It pins 59 source files, eight schema files and three synthetic vocabulary releases. `blob_sha` records the Git object SHA-1 (40 hexadecimal characters); `content_sha256` records the exact file-content SHA-256 (64 hexadecimal characters). The report is deliberately BLOCKED because full semantic, history, domain, authorization/release, migration and integrity gates remain unexecuted. `result_digest` is null pending an approved canonicalization rule. The artifact is bounded CI evidence, not certification.
