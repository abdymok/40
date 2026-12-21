# P1 v2 requirements traceability addendum

**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** PROPOSED TRACEABILITY REGISTER — review required  
**Companion:** `P1-V2-DECISION-APPROVAL-RECONCILIATION-ADDENDUM-2026-12-21.md`  
**Baseline review:** `P1-V2-SCHEMA-COMPLETENESS-REVIEW-2026-12-21.md`

## 1. Purpose and register boundary

This addendum extends the existing decision-to-requirement traceability review to the additional schema/architecture/operations decisions 43–127 approved in conversation.

The existing completeness review remains the source for the detailed mapping of Decisions 1–42 and its 35 baseline requirement rows. Its later closure notes add coverage updates for Decisions 36–42. The reported result of 0 fully specified and 35 provisionally specified was a snapshot of that earlier inventory; it must not be read as a complete count of the requirements now approved through Decision 127.

This addendum does not claim that every requirement has already been incorporated into the proposal, implemented, or tested. It creates stable requirement identifiers and identifies the intended destination and next evidence. The status column deliberately distinguishes design coverage from implementation.

## 2. Status vocabulary

| Status | Meaning |
|---|---|
| `principle_approved_contract_open` | The maintainer approved the governing principle; exact fields, state transitions, invariants or acceptance rules still need specification. |
| `partially_specified_contract_open` | Some proposal or field-tranche material exists, but it does not yet close the complete requirement. |
| `governance_requirement_policy_open` | The requirement belongs primarily in architecture, operational, security, release or document governance, not the core fatality schema. |
| `test_requirement_evidence_open` | The requirement needs fixtures, executable tests, measured results or retained test evidence. |
| `cross_document_reconciliation` | The principle is approved, but the relevant documents or branches need consistent wording and explicit traceability. |

These are specification statuses only. **No row in this addendum is marked implemented or passed.** Implementation and test status require separate, pinned evidence.

## 3. Decisions 1–42: existing baseline mapping

The existing completeness review contains the detailed requirement IDs and row-level gap statements for Decisions 1–35, including:

- `R-SD-01`, `R-ALLOC-01`, `R-PCHK-01`, `R-PCON-01`, `R-REASS-01`, `R-TIME-01`, `R-REV-01`, `R-VERS-01`, `R-ID-01`, `R-A-01`;
- `R-ENV-01`, `R-SRC-01`, `R-FUNIT-01`, `R-SD-STATE`, `R-PCHK-02`, `R-PTRANS-01`, `R-PROV-01`, `R-TIME-02`, `R-REV-02`, `R-ACERT-01`, `R-SD-REC-01`, `R-FUNIT-REC-01`, `R-CLAIM-01`, `R-SRCVER-01`, `R-STATUS-01`, `R-EVIDADJ-01`, `R-ISSUE-01`, `R-MAP-01`, `R-RECON-01`, `R-DRYRUN-01`, `R-REVIEW-01`, `R-TRACE-01`, `R-SRC-VER-01`, `R-CLAIM-LINK-01`, `R-CLAIM-ASSESS-01`.

The same review records the subsequent Decisions 36–42 coverage updates for P contributions, timing assertions, P transitions, unresolved issues, legacy mappings, migration reconciliation and independent review/sign-off. Those updates do not make the corresponding exact JSON contracts or tests complete.

The earlier Decision 32 result remains **FAIL / NOT YET COMPLETE**. This addendum does not reverse that result.

## 4. Additional requirements: Decisions 43–81

The following rows translate the approved subjects into traceable requirements. Where a requirement overlaps an existing R-ID, the new ID is an extension/cross-reference, not a replacement for the original requirement.

| Decision | New requirement ID | Requirement summary | Destination | Specification status | Required closure evidence |
|---:|---|---|---|---|---|
| 43 | R-PART-02 | Count partitions, component membership and allocation cardinality must be explicit, non-overlapping, versioned and validated. | Tranche 2 / core schema / validators | partially_specified_contract_open | Final partition and allocation JSON Schemas; component identity and successor rules; exact positive/negative fixtures. |
| 44 | R-DZERO-01 | D=0 must have explicit semantics and must not create phantom units, cohorts, allocations or inferred A. | Core arithmetic / fixtures | principle_approved_contract_open | Define valid zero-D states, permitted empty allocations and A consequences; boundary fixtures. |
| 45 | R-PTRANS-02 | P transition arithmetic, direction and event meaning must be explicit; additions, withdrawals, carry-forward and corrections must not be silently netted. | P history / transition schema | principle_approved_contract_open | Typed transition schema, from/to checkpoint rules, quantity invariants and worked fixtures. |
| 46 | R-TIME-03 | Time precision and interval semantics must preserve source precision, boundaries, offsets and unknowns. | Timing contract | partially_specified_contract_open | Point/interval schema, inclusive/exclusive boundary rules, timezone and precision fixtures. |
| 47 | R-LEGACY-RAW-01 | Legacy values must be preserved losslessly, including original type, null/absence and raw representation. | Migration contract / legacy mapping | partially_specified_contract_open | Source-pinned raw-value fixtures and byte/value comparison proving no normalization loss. |
| 48 | R-ISSUE-HIST-01 | Unresolved issues and their resolution/reopening history must be retained append-only. | Issue register / audit | partially_specified_contract_open | Exact issue lifecycle schema, supersession/reopening rules and history fixtures. |
| 49 | R-REV-GOV-01 | Revision-kind vocabulary, approval authority and permitted use must be controlled; proposed mappings cannot become migration mappings by implication. | Revision mapping / migration governance | cross_document_reconciliation | Approved vocabulary registry, authority matrix, row-level mapping evidence and state-transition tests. |
| 50 | R-MAP-PATH-01 | Legacy mapping targets must use explicit, valid target paths and defined rules for one-to-many or multi-destination mappings. | Legacy mapping contract | principle_approved_contract_open | Path grammar, target existence/type checks, cardinality rules and invalid-path fixtures. |
| 51 | R-REASSESS-DISP-01 | Reassessment dispositions must be controlled and must not be confused with scope allocation or public correction. | Reassessment contract | principle_approved_contract_open | Disposition enum, transition matrix, prohibited cross-effects and fixtures. |
| 52 | R-ACERT-UNIV-01 | A certification must define its adjudication universe and calculate only from explicitly accepted contributions. | A certification / governance | principle_approved_contract_open | Universe definition, inclusion/exclusion rules, completeness proof, certification schema and tests. |
| 53 | R-ID-MATCH-01 | Identity matching must be evidence-based, deterministic where possible and preserve ambiguous or unmatched cases. | Identity map / migration reconciliation | principle_approved_contract_open | Match-outcome taxonomy, evidence/rationale fields, ambiguity fixtures and no-forced-match checks. |
| 54 | R-REPRO-01 | Hashing, canonical serialization and reproducibility must be specified for pinned artifacts and deterministic outputs. | Artifact integrity / migration | governance_requirement_policy_open | Hash allowlist, canonicalization contract, environment pins and independent reproducibility comparison. |
| 55 | R-REVIEW-QUAL-01 | Independent reviewers must meet explicit qualification and independence criteria. | Review governance | governance_requirement_policy_open | Reviewer criteria, conflict checks, role separation and recorded qualification evidence. |
| 56 | R-REVIEW-PRIV-01 | Reviewer identity/contact details, email retention and public redaction must be controlled. | Privacy / review policy | governance_requirement_policy_open | Retention schedule, access rules, redaction standard and documented review package. |
| 57 | R-ROLLBACK-01 | Rollback must be reversible and supported by evidence that the source state was restored without erasing subsequent audit history. | Migration / recovery plan | governance_requirement_policy_open | Pinned rollback procedure, isolated restoration test, before/after hashes and reconciliation evidence. |
| 58 | R-REPORT-ACCEPT-01 | Each migration report must have an exact schema, pinned inputs, acceptance criteria and mismatch handling. | Ten-report specification | partially_specified_contract_open | Ten report schemas, pass/fail/blocked criteria, ownership and deterministic fixtures. |
| 59 | R-EVID-VOCAB-01 | Source conditions and claim propositions must use distinct, defined vocabularies. | Evidence schema | principle_approved_contract_open | Controlled vocabularies, definitions, combinations and invalid-state fixtures. |
| 60 | R-PCOMP-01 | P checkpoint composition must distinguish incident components, aggregate/unallocated amounts and reconciliation state without invented membership. | P checkpoint / contribution schema | partially_specified_contract_open | Component schema, composition arithmetic, unknown representation and historical checkpoint fixtures. |
| 61 | R-VOCAB-GOV-01 | Evidence vocabularies require controlled ownership, change history and compatibility rules. | Evidence vocabulary governance | governance_requirement_policy_open | Vocabulary registry, versioning, approval process and compatibility tests. |
| 62 | R-SRC-STATE-HIST-01 | Source-condition changes must be recorded historically; current status must not erase prior conditions. | Source/source-version records | partially_specified_contract_open | Multi-condition state model, transition events, actor/time/evidence fields and history tests. |
| 63 | R-CLAIM-LINEAGE-01 | Claim supersession and contradiction must be explicit, linked and historically preserved. | Claim schema | partially_specified_contract_open | Supersession/contradiction relationship schema, cycle detection and conflicting-claim fixtures. |
| 64 | R-CLAIM-ATOMIC-01 | Claims must be atomic enough to assess propositions independently without combining unrelated assertions. | Claim schema / validators | principle_approved_contract_open | Atomicity criteria, split/compound-claim examples and validation/review guidance. |
| 65 | R-EVID-SUFF-01 | Evidence sufficiency and assessment rationale must be explicit, evidence-linked and reviewable. | Claim assessment / adjudication | principle_approved_contract_open | Assessment schema, rationale requirements, sufficiency guidance and reviewer fixtures. |
| 66 | R-EVID-INDEP-01 | Evidence independence and source relationships must be represented; copied reports are not automatically independent corroboration. | Evidence provenance | principle_approved_contract_open | Source relationship model, independence assessment and duplicate/copy-chain fixtures. |
| 67 | R-SRC-WORDING-01 | Original source wording must remain preserved separately from normalized interpretation or translation. | Source-version contract | partially_specified_contract_open | Raw-text preservation rules, language/translation fields and round-trip checks. |
| 68 | R-HASH-VERIFY-01 | Source hashes must use specified algorithms and be verifiable against exact captured bytes. | Source provenance / integrity | governance_requirement_policy_open | Algorithm policy, byte-capture rules, verification command/evidence and failure fixtures. |
| 69 | R-SRC-CAPTURE-01 | Failed, partial or unavailable source capture must be represented without inventing a snapshot or hash. | Source-version / issue records | principle_approved_contract_open | Capture outcome vocabulary, retry/history rules and unavailable-source fixtures. |
| 70 | R-SRC-DUP-01 | Source identity and duplicate detection must distinguish the same source, its versions and copied/reposted material. | Source registry / validators | principle_approved_contract_open | Identity/deduplication rules, relationship types and duplicate-source fixtures. |
| 71 | R-SRC-AUTH-01 | Source authority and evidentiary weight must be reasoned and must not be inferred solely from publisher status. | Evidence assessment policy | principle_approved_contract_open | Authority/weight criteria, rationale record and examples of conflicting source quality. |
| 72 | R-CLAIM-ATTR-01 | Claim-to-incident attribution must be explicit, evidence-linked and capable of remaining unresolved. | Claim / incident relationship | principle_approved_contract_open | Attribution record/link schema, ambiguity states and no-forced-attribution tests. |
| 73 | R-INCIDENT-ID-01 | Incident identity and event matching must be explicit and distinguish event identity from source/report identity. | Incident identity / migration | principle_approved_contract_open | Matching rules, stable IDs, duplicate/near-match fixtures and unresolved match handling. |
| 74 | R-INCIDENT-LINEAGE-01 | Incident merge/split operations must preserve predecessor/successor lineage and history. | Incident lifecycle | principle_approved_contract_open | Append-only merge/split records, quantity/evidence checks and lineage fixtures. |
| 75 | R-INCIDENT-FACTS-01 | Incident date, location and event description must have defined semantics and preserve conflicting assertions. | Incident / timing / location schema | partially_specified_contract_open | Field contracts, source-linked assertions, precision rules and conflict fixtures. |
| 76 | R-ATTRIBUTION-01 | Attribution and responsibility claims must be distinct from incident identity and supported by evidence. | Incident assessment / claim model | principle_approved_contract_open | Attribution vocabulary, evidence threshold, uncertainty states and review tests. |
| 77 | R-INCIDENT-LIFECYCLE-01 | Incident status and lifecycle transitions must be explicit and auditable. | Incident lifecycle | principle_approved_contract_open | State machine, transition authority, history and invalid-transition tests. |
| 78 | R-INCIDENT-APPROVAL-01 | Incident review and approval authority must be role-defined and recorded. | Adjudication governance | governance_requirement_policy_open | Role/authority matrix, approval record fields and separation-of-duties tests. |
| 79 | R-APPROVAL-INVALIDATION-01 | Approval revocation/invalidation must preserve the original decision and record reason, authority and downstream impact. | Approval/audit lifecycle | governance_requirement_policy_open | Revocation event schema, impact links, current-state derivation and history tests. |
| 80 | R-DEPENDENCY-01 | Dependencies between requirements, records, decisions, tests and releases must be traceable for impact analysis. | Requirements / change governance | governance_requirement_policy_open | Dependency graph format, impact report and change-propagation test. |
| 81 | R-CHANGE-AUTH-01 | Changes must have explicit scope, authority, review and authorization boundaries. | Change / release governance | governance_requirement_policy_open | Change request contract, approval matrix, protected actions and audit evidence. |

## 5. Additional requirements: Decisions 82–100

These are operational and architecture controls. They are requirements for the system that hosts and processes the register, not additional fatality-record fields.

| Decision | New requirement ID | Requirement summary | Destination | Specification status | Required closure evidence |
|---:|---|---|---|---|---|
| 82 | R-CONCURRENCY-01 | Concurrent writes must detect stale versions, preserve competing proposals and prevent partial multi-record commits. | Storage / transaction architecture | governance_requirement_policy_open | Concurrency protocol, conflict fixtures, atomicity/idempotency tests and audit results. |
| 83 | R-IMMUTABILITY-01 | Immutable record classes require storage-layer append-only enforcement and tamper-evident history. | Storage / audit architecture | governance_requirement_policy_open | Enforcement design, privileged-access controls, tamper tests and exception procedure. |
| 84 | R-ACTOR-ACCOUNTABILITY-01 | Human and system actors require stable identities, attributable actions and auditable delegation. | Identity / audit policy | governance_requirement_policy_open | Actor model, authentication linkage, delegation history and attribution tests. |
| 85 | R-RBAC-01 | Permissions must be least-privilege, action-specific and separated for incompatible duties. | Authorization policy | governance_requirement_policy_open | Role/action matrix, deny-by-default tests and periodic review evidence. |
| 86 | R-AUDIT-LOG-01 | Audit logs must be structured, append-only, integrity-protected, access-controlled and retained under policy. | Audit/security policy | governance_requirement_policy_open | Log schema, integrity verification, retention/access policy and retrieval tests. |
| 87 | R-BACKUP-01 | Independent, consistent and restorable backups must be maintained. | Operations / disaster recovery | governance_requirement_policy_open | Backup design, integrity evidence, isolation/access controls and restoration tests. |
| 88 | R-RPO-RTO-01 | Recovery point and recovery time objectives must be explicit, approved and measured. | Operations / disaster recovery | governance_requirement_policy_open | Approved RPO/RTO values, backup schedule and measured exercise results. |
| 89 | R-DR-AUTH-01 | Disaster recovery requires defined triggers, authority, evidence preservation and controlled restoration/reconciliation. | Operations / incident response | governance_requirement_policy_open | Recovery runbook, authority record, restoration verification and post-recovery reconciliation. |
| 90 | R-DR-EXERCISE-01 | Recovery exercises must cover varied failures and retain measurable evidence and remediation. | Operations / test evidence | test_requirement_evidence_open | Exercise schedule, scenario results, timing measures, findings and remediation closure. |
| 91 | R-MONITOR-01 | Monitoring must cover system health, data integrity, workflow and access without silently changing factual records. | Operations / observability | governance_requirement_policy_open | Metrics/alerts catalogue, escalation rules, alert-history retention and monitoring tests. |
| 92 | R-SEC-INCIDENT-01 | Security incidents require controlled response, evidence preservation, containment and impact assessment. | Security operations | governance_requirement_policy_open | Incident runbook, event records, access/containment evidence and closure review. |
| 93 | R-SEC-SEVERITY-01 | Security severity and escalation must use a controlled scale with explicit response and review rules. | Security operations | governance_requirement_policy_open | Severity taxonomy, escalation targets, critical-event fixtures and review evidence. |
| 94 | R-VULN-01 | Vulnerabilities and security updates require inventory, prioritization, testing, exceptions and verified remediation. | Security maintenance | governance_requirement_policy_open | Asset/dependency inventory, patch policy, exception records and remediation tests. |
| 95 | R-SUPPLY-CHAIN-01 | Software supply chain and build artifacts require provenance, pinned dependencies and integrity verification. | Build / release policy | governance_requirement_policy_open | SBOM/provenance, dependency lock, artifact verification and reproducible-build evidence. |
| 96 | R-ENV-SEPARATION-01 | Development, test and production environments must be separated with controlled promotion and credentials. | Environment / deployment policy | governance_requirement_policy_open | Environment map, credential controls, promotion rules and production-write isolation tests. |
| 97 | R-CONFIG-01 | Effective configuration must be versioned, reviewable and reproducible without exposing secrets. | Configuration governance | governance_requirement_policy_open | Configuration schema, secret-handling policy, drift detection and reproducibility tests. |
| 98 | R-RELEASE-ID-01 | Every release candidate and deployed artifact must have a unique, verifiable identity and manifest. | Release policy | governance_requirement_policy_open | Versioning rules, manifest schema, artifact hashes and deployed-version verification. |
| 99 | R-ROLLBACK-POLICY-01 | Rollback and forward-fix decisions must be controlled, compatible, authorized and historically retained. | Release / recovery policy | governance_requirement_policy_open | Rollback eligibility matrix, authorization record, restore tests and forward-fix procedure. |
| 100 | R-GO-NOGO-01 | Release acceptance must use explicit pass/conditional/fail/blocked/not-run outcomes and authorized go/no-go decisions. | Release governance | governance_requirement_policy_open | Acceptance criteria, evidence bundle, authority record and reapproval-on-change tests. |

## 6. Additional requirements: Decisions 101–120

| Decision | New requirement ID | Requirement summary | Destination | Specification status | Required closure evidence |
|---:|---|---|---|---|---|
| 101 | R-REQ-TRACE-01 | Every requirement must map to specification, implementation, tests and approval evidence. | Requirements register | governance_requirement_policy_open | Complete traceability matrix, uncovered-requirement report and independent check. |
| 102 | R-REQ-CONFLICT-01 | Conflicting requirements must be detected, preserved and resolved with rationale and authority. | Requirements governance | governance_requirement_policy_open | Conflict record, resolution procedure, dissent retention and regression check. |
| 103 | R-REQ-CHANGE-01 | Requirement changes require controlled baselines, impact analysis, review and revalidation. | Requirements / change governance | governance_requirement_policy_open | Change request, impact report, versioned baseline and affected-test evidence. |
| 104 | R-REQ-CLOSURE-01 | Requirement closure requires specification, implementation and test evidence; no automatic closure. | Requirements governance | governance_requirement_policy_open | Closure criteria, evidence links, independent verification and reopen procedure. |
| 105 | R-DOC-CONTROL-01 | Approved specifications require stable versions, provenance, hashes, change summaries and withdrawal history. | Document governance | governance_requirement_policy_open | Document-control procedure, artifact manifest and version-history checks. |
| 106 | R-NORMATIVE-01 | Normative language and explanatory text must be distinguished; requirements must be testable and unambiguous. | Specification governance | governance_requirement_policy_open | Normative vocabulary, style rules, glossary and consistency review. |
| 107 | R-SCHEMA-COMPAT-01 | Schema versions and compatibility/breaking-change rules must be explicit; migration is separately approved. | Schema/version policy | partially_specified_contract_open | Version policy, compatibility matrix, historical interpretation tests and migration gate. |
| 108 | R-FIELD-NULL-01 | Every field must define type, requiredness, nullability, absence, empty, zero/false and defaults. | Field-level schema | partially_specified_contract_open | Complete JSON Schemas and field catalogue; null/absent/empty/zero/false fixtures. |
| 109 | R-FIELD-NAME-01 | Field names must have stable, precise semantics and distinguish identifiers, quantities, times and statuses. | Field-level schema | partially_specified_contract_open | Naming convention, glossary, duplicate/ambiguous-field audit and consistency tests. |
| 110 | R-SCHEMA-INTEGRITY-01 | Primary/foreign keys, cardinality, lifecycle, temporal and cross-record invariants must be explicit. | JSON Schema / validators | partially_specified_contract_open | Relationship catalogue, invariant specification and positive/negative integration fixtures. |
| 111 | R-VALIDATION-LAYERS-01 | Validation must be layered, reproducible, fail-closed and explicit about scope and outcome. | Validator architecture | test_requirement_evidence_open | Validator architecture, stage contracts, error outputs and partial-run tests. |
| 112 | R-VALIDATION-ERROR-01 | Validation errors require controlled categories, severity, record/rule location and remediation disposition. | Validator contract / operations | test_requirement_evidence_open | Error taxonomy, machine-readable output schema and remediation fixtures. |
| 113 | R-TEST-COVERAGE-01 | Tests must map to requirements and cover valid, invalid, boundary, interaction and historical cases. | Test plan | test_requirement_evidence_open | Requirement-to-test map, missing-coverage report and critical-case review. |
| 114 | R-FIXTURE-PROVENANCE-01 | Fixtures require stable identity, provenance, expected outcomes and protection from canonical-data contamination. | Test governance | test_requirement_evidence_open | Fixture manifest, synthetic-data labels, hashes, access controls and fixture-integrity tests. |
| 115 | R-TEST-ISOLATION-01 | Test runs must be isolated, pinned, reproducible and unable to write production data. | Test execution policy | test_requirement_evidence_open | Environment isolation, run manifest, credentials test and repeatability evidence. |
| 116 | R-TEST-EVIDENCE-01 | Test interpretation must distinguish execution, observed result, evidence sufficiency and factual conclusions. | Acceptance policy | test_requirement_evidence_open | Result schema, interpretation guidance, negative tests and review examples. |
| 117 | R-REGRESSION-01 | Failures must be retained, triaged and followed by targeted and full regression evidence as appropriate. | Test / release policy | test_requirement_evidence_open | Failure register, regression selection rules, rerun results and closure evidence. |
| 118 | R-PERFORMANCE-01 | Performance and scalability requirements must be measurable against declared workload assumptions. | Non-functional requirements | test_requirement_evidence_open | Workload model, thresholds, load tests, resource measurements and regression history. |
| 119 | R-ARCHIVE-01 | Archived data must retain identity, relationships, provenance, integrity and tested retrieval. | Data lifecycle / archive policy | governance_requirement_policy_open | Archive format/location policy, retention/access rules, integrity and retrieval tests. |
| 120 | R-EXPORT-01 | Exports must be versioned, semantically lossless, provenance-linked, validated and explicit about redaction. | Export contract | partially_specified_contract_open | Export schema, field mapping, redaction rules and round-trip/interoperability tests. |

## 7. Additional requirements: Decisions 121–127

| Decision | New requirement ID | Requirement summary | Destination | Specification status | Required closure evidence |
|---:|---|---|---|---|---|
| 121 | R-IMPORT-01 | External imports require source pins, explicit mappings, validation, quarantine and separation from adjudication. | Import contract | partially_specified_contract_open | Import manifest/schema, quarantine workflow, provenance checks and non-acceptance fixtures. |
| 122 | R-IMPORT-RECON-01 | Import conflicts require pre-commit comparison, field-level differences and explicit reconciliation; no automatic overwrite. | Import reconciliation | partially_specified_contract_open | Conflict schema, resolution authority, idempotent rerun and preservation tests. |
| 123 | R-API-GOV-01 | Integrations require registered contracts, least privilege, validated payloads and auditable provider-change handling. | Integration architecture | governance_requirement_policy_open | Integration registry, API contract, scopes and compatibility/error tests. |
| 124 | R-API-AUTH-01 | API requests require authenticated identities, per-operation authorization, scoped/rotated credentials and fail-closed behavior. | API security policy | governance_requirement_policy_open | Authentication/authorization design, credential lifecycle and negative authorization tests. |
| 125 | R-API-RESILIENCE-01 | Rate limits, availability failures and retries must be bounded, observable and safe against duplicate/partial writes. | API operational policy | governance_requirement_policy_open | Retry/idempotency contract, rate-limit handling, failure injection and recovery tests. |
| 126 | R-OBSERVABILITY-01 | Logs, metrics and traces must aid diagnosis while remaining separate from authoritative audit records and factual evidence. | Observability / audit policy | governance_requirement_policy_open | Telemetry schema, redaction/access/retention rules and monitoring tests. |
| 127 | R-MAINTENANCE-01 | Maintenance and service lifecycle actions require documented procedures, impact review, controlled execution and post-maintenance verification. | Operations / maintenance policy | governance_requirement_policy_open | Maintenance runbook, change records, recovery evidence and post-maintenance checks. |

## 8. Cross-cutting dependencies and ordering

The following order minimizes rework and prevents governance requirements from being mistaken for schema fields:

1. **Resolve document integrity and cross-document conflicts.** Correct the injury-date wording in PR #383 through its own review path. Reconcile the decision numbering and distinguish schema, migration and operational decision series.
2. **Close foundational data semantics.** Resolve D=0, partition identity/cardinality, unit/cohort non-overlap, allocation links, A universe, P transition arithmetic, timing intervals and legacy raw-value preservation.
3. **Close evidence and incident contracts.** Define source/source-version, claim, claim-source link, claim assessment, source condition, claim vocabulary, source independence, attribution, incident identity and merge/split lineage.
4. **Close exact field contracts.** Publish one authoritative field catalogue and machine-readable JSON Schema bundle with requiredness, nullability, enums, ID formats, reference cardinality and lifecycle invariants.
5. **Close validators and fixtures.** Map every requirement and prohibited inference to positive, negative, boundary and interaction fixtures with stable expected outcomes.
6. **Close migration reports and reversibility.** Define all ten report schemas, matching and mismatch treatment, reproducibility pins and tested rollback evidence.
7. **Complete operational policy separately.** Specify access control, audit logs, backups, recovery, security, build/release, APIs, monitoring, archive and maintenance. Keep these outside the fatality record schema unless a specific record field is justified.
8. **Independent review and separate gates.** Review exact artifact hashes, requirement coverage, test evidence and unresolved blockers. Schema approval, implementation authorization, migration authorization, validator changes, merge and release remain separate decisions.

## 9. Mandatory invariants and prohibited inferences

All requirements and tests remain subordinate to these controls:

- D, A and P are distinct measures with separate provenance and calculation. Never copy D into A, copy A into P, or infer any measure from arithmetic differences.
- A is calculated only from explicit accepted allocations. A numeric total is not certified merely because it can be calculated.
- P is the actual historical public minimum at a dated checkpoint. Do not infer membership from event/report date, chronology appearance, silence or aggregate residual.
- Preserve partial, pending, unknown, indeterminate, unreconciled and conflicting states. Never convert them to zero or invent missing details.
- Preserve original legacy values and historical P checkpoints. Corrections append; they do not overwrite.
- No synthetic person IDs, unsupported cohort splits, duplicate deaths, overlapping unit/cohort membership or unverified incident matching.
- Do not introduce injury fields, injury cohorts or injury analytics.
- Technical validation, operational monitoring, independent review, factual adjudication and release authorization are distinct.

## 10. Current implementation and acceptance status

This register is a documentation artifact only. At the time of preparation:

- It does not establish that requirements 43–127 are implemented.
- It does not establish that a JSON Schema bundle or executable validator covers them.
- It does not establish that fixtures have been run or passed.
- It does not certify D, A or P, and does not approve any migration.
- The existing Decision 32 result remains FAIL / NOT YET COMPLETE until exact schema contracts, validation evidence and independent review satisfy its gate.
- The reviewer-reported PASS for items A–D is not a substitute for a pinned independent review of the complete v2 schema and this expanded register.

## 11. Review checklist

- [ ] Confirm that each subject in Decisions 43–127 is faithfully represented.
- [ ] Confirm requirement IDs do not collide with existing R-IDs.
- [ ] Confirm each requirement is assigned to the correct destination document.
- [ ] Reconcile overlaps with the existing 35-row baseline matrix and Decisions 36–42 coverage updates.
- [ ] Mark any item already fully specified only after verifying the exact field contract and its tests.
- [ ] Add exact repository paths/section anchors and artifact pins after the review documents stabilize.
- [ ] Obtain independent review of the expanded register and record findings.
- [ ] Update Decision 32 only through its defined evidence and approval process.

**No implementation, migration, production write, canonical-data change, validator change, merge, publication or release is authorized by this register.**


## 12. Cross-check against field tranches and acceptance fixtures

The requirement-by-requirement comparison is recorded in [P1-V2-TRACEABILITY-CROSSCHECK-2026-12-21.md](P1-V2-TRACEABILITY-CROSSCHECK-2026-12-21.md). It checks all additional requirements 43–127 against field-level specification tranches 1–3 and the proposed acceptance-fixture plan.

The cross-check confirms that the tranches contain substantive draft contracts for core evidence, adjudication, P history, revision, issue, reconciliation and review record families, but that numerous exact design points remain open. It also identifies requirements that need separate architecture/operations/security/release/API/archive/export policies rather than additional fatality-record fields.

The acceptance-fixture plan is a scenario inventory only. No JSON Schema bundle, executable fixture files, validator/test runner or fixture execution results are present in the reviewed PR file set. D=0 remains blocked; proposed partition fixtures remain blocked pending approval and encoding.

No requirement is marked implemented or passed by this cross-check. Decision 32 remains FAIL / NOT YET COMPLETE. No canonical data, D/A/P, validators, exports, public pages, migration, merge or release is changed or authorized.
