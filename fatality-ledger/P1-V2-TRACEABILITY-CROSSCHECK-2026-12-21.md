# P1 v2 traceability cross-check — field tranches and fixture plan

**Date:** 21 December 2026  
**Branch:** p1-v2-schema-reconciled-2026-12-21  
**Status:** DOCUMENTATION AUDIT — PROPOSAL BRANCH ONLY  
**Register:** P1-V2-REQUIREMENTS-TRACEABILITY-ADDENDUM-2026-12-21.md  
**Decision record:** P1-V2-DECISION-APPROVAL-RECONCILIATION-ADDENDUM-2026-12-21.md

## 1. Scope and method

This cross-check compares every additional requirement (Decisions 43–127) against the three existing field-level specification tranches and the acceptance-fixture plan on this branch.

Documents examined:

- P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-1-PROPOSED-2026-12-21.md (source, source-version, claim, claim-source link, claim assessment).
- P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-2-PROPOSED-2026-12-21.md (fatality unit, cohort, scope decision/allocation, P checkpoint/contribution/transition, timing assertion, proposed count partition).
- P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-3-PROPOSED-2026-12-21.md (revision annotation, issue, legacy mapping, reassessment, public correction, A certification, migration reconciliation, review/sign-off, dry-run manifest).
- P1-V2-ACCEPTANCE-FIXTURE-PLAN-PROPOSED-2026-12-21.md.

The PR file list contains documentation and review CSVs only. It contains no machine-readable JSON Schema bundle, executable fixture data, validator implementation, test runner or test-result artifact. The fixture plan explicitly states that no fixtures have been executed.

### Status meanings

- **Draft contract:** a corresponding record/field contract or concrete policy proposal exists, but unresolved design points prevent closure.
- **Partial coverage:** related fields or principles exist, but the approved requirement is not fully represented or controlled.
- **Not covered:** no corresponding field contract, operational policy or sufficiently specific artifact was found in the reviewed tranches.
- **Fixture plan only:** a scenario is described in the fixture plan; it is not an executable test and has no pass result.

None of these statuses means implemented, validated, independently reviewed or passed. A field-level draft may be useful progress while remaining provisional.

## 2. Cross-check: Decisions 43–81

| Decision | Requirement ID | Cross-check result | Evidence / remaining gap |
|---:|---|---|---|
| 43 | R-PART-02 | Draft contract | Tranche 2 §10 proposes count_partition, component membership and allocation cardinality. Still maintainer-review-only; disjointness is evidence-dependent; no JSON Schema or executable validator. |
| 44 | R-DZERO-01 | Partial coverage | Tranche 2 identifies D=0 as unresolved; fixture SCOPE-012 is explicitly BLOCKED pending a decision. |
| 45 | R-PTRANS-02 | Draft contract | Tranche 2 defines p_transition but leaves withdrawal/correction direction and quantity semantics open. |
| 46 | R-TIME-03 | Draft contract | Tranche 2 timing_assertion distinguishes date/datetime/interval/unknown; inclusivity, open intervals and multi-zone ambiguity remain open. |
| 47 | R-LEGACY-RAW-01 | Draft contract | Tranche 3 preserves raw JSON values and source pins; missing-versus-null-versus-empty mechanics remain open. |
| 48 | R-ISSUE-HIST-01 | Draft contract | Tranche 3 defines issue fields and append-only intent; event-history versus immutable issue-version representation remains open. |
| 49 | R-REV-GOV-01 | Partial coverage | Tranche 3 revision_annotation and the CSV review crosswalk exist; proposed revision kinds remain unapproved for migration and approval authority/governance is not closed. |
| 50 | R-MAP-PATH-01 | Draft contract | Tranche 3 has proposed_target_field_path; path grammar, target validation and multi-destination mapping rules remain open. |
| 51 | R-REASSESS-DISP-01 | Draft contract | Tranche 3 defines reassessment dispositions, but its own open-design list says the taxonomy and public-correction trigger require resolution. |
| 52 | R-ACERT-UNIV-01 | Draft contract | Tranche 3 defines an A certification record; the certification universe and exact independent calculation procedure remain open. |
| 53 | R-ID-MATCH-01 | Not covered | Reconciliation references identity links, but tranche 3 explicitly leaves the record-level identity map and matching exceptions to a separate contract. |
| 54 | R-REPRO-01 | Partial coverage | Dry-run/report artifacts refer to pinned inputs and hashes; canonical serialization, hash allowlist, runtime pins and reproducible comparison rules remain open. |
| 55 | R-REVIEW-QUAL-01 | Partial coverage | Tranche 3 has reviewer identity/qualification fields; qualification thresholds and conflict/independence criteria remain open. |
| 56 | R-REVIEW-PRIV-01 | Not covered | No reviewer email-retention, access, privacy or public-redaction procedure found. |
| 57 | R-ROLLBACK-01 | Partial coverage | Dry-run manifest references rollback test evidence; rollback procedure and proof of source-state restoration are explicitly still open. |
| 58 | R-REPORT-ACCEPT-01 | Partial coverage | Ten reports are referenced, but tranche 3 explicitly says their schemas and per-report acceptance criteria are not defined. |
| 59 | R-EVID-VOCAB-01 | Draft contract | Tranche 1 lists source-condition and proposition values; final controlled vocabularies, definitions and extension rules remain open. |
| 60 | R-PCOMP-01 | Draft contract | Tranche 2 has checkpoint/contribution records and aggregate references; exact aggregate/unallocated arithmetic and composition rules remain open. |
| 61 | R-VOCAB-GOV-01 | Not covered | No vocabulary registry, owner, versioning or approval/change procedure found. |
| 62 | R-SRC-STATE-HIST-01 | Draft contract | Tranche 1 has source_version, multi-valued source_condition and supersession; exact transition/history semantics and combinations remain open. |
| 63 | R-CLAIM-LINEAGE-01 | Partial coverage | Tranche 1 supports claim supersession and separate contradictory claims, but has no complete explicit contradiction-link model. |
| 64 | R-CLAIM-ATOMIC-01 | Draft contract | Tranche 1 requires one atomic proposition; atomicity criteria and review examples remain open. |
| 65 | R-EVID-SUFF-01 | Partial coverage | Claim assessment has rationale and evidence links; no finalized sufficiency standard or reviewer decision rubric. |
| 66 | R-EVID-INDEP-01 | Not covered | No source-to-source relationship or evidence-independence model found. |
| 67 | R-SRC-WORDING-01 | Draft contract | Tranche 1 preserves source wording on source versions and claim links; translation/normalization separation is not fully specified. |
| 68 | R-HASH-VERIFY-01 | Partial coverage | Source-version has hash and algorithm fields; approved algorithm allowlist, retained-byte verification procedure and failure handling remain open. |
| 69 | R-SRC-CAPTURE-01 | Partial coverage | Source conditions include unavailable states, but failed/partial capture outcomes, retry history and capture-specific provenance are not fully modeled. |
| 70 | R-SRC-DUP-01 | Partial coverage | Source/source-version identity exists; duplicate, repost, mirror and copied-report detection/relationship rules do not. |
| 71 | R-SRC-AUTH-01 | Not covered | No explicit source-authority/evidentiary-weight assessment contract or rationale policy found. |
| 72 | R-CLAIM-ATTR-01 | Partial coverage | Claim has incident_id and source links, but a distinct evidence-linked, unresolved claim-to-incident attribution relationship is not fully specified. |
| 73 | R-INCIDENT-ID-01 | Not covered | Tranches reference existing incident IDs but do not define event matching, identity outcomes or unresolved match handling. |
| 74 | R-INCIDENT-LINEAGE-01 | Not covered | No incident merge/split predecessor-successor contract found. Cohort lineage in tranche 2 is not incident lineage. |
| 75 | R-INCIDENT-FACTS-01 | Partial coverage | Timing assertions cover temporal claims; no complete incident record contract for location/event description or conflicting incident assertions. |
| 76 | R-ATTRIBUTION-01 | Not covered | No distinct responsibility/attribution claim model or controlled attribution vocabulary found. |
| 77 | R-INCIDENT-LIFECYCLE-01 | Not covered | No incident lifecycle state machine or transition contract found. |
| 78 | R-INCIDENT-APPROVAL-01 | Partial coverage | Review/sign-off record exists for the overall review gate; incident-level review authority and separation-of-duties matrix do not. |
| 79 | R-APPROVAL-INVALIDATION-01 | Partial coverage | Supersession and review invalidation are discussed generally; no complete approval-revocation event contract with downstream impact is specified. |
| 80 | R-DEPENDENCY-01 | Not covered | No machine-readable dependency graph or impact-analysis report contract found. |
| 81 | R-CHANGE-AUTH-01 | Not covered | No general change-request/authorization workflow or protected-action matrix found. |

## 3. Cross-check: Decisions 82–100

These requirements concern the system and its operations, not additional fatality/incident fields. The field-level tranches are not the appropriate place to encode most of them. They require separate architecture and operational-policy artifacts.

| Decision | Requirement ID | Cross-check result | Evidence / remaining gap |
|---:|---|---|---|
| 82 | R-CONCURRENCY-01 | Partial coverage | Tranches mention concurrency and stale/current projections as open controls; no transaction protocol, atomicity or idempotency contract. |
| 83 | R-IMMUTABILITY-01 | Partial coverage | Append-only record behavior is specified conceptually; storage-layer enforcement, privileged exceptions and tamper tests are absent. |
| 84 | R-ACTOR-ACCOUNTABILITY-01 | Partial coverage | created_by/recorded_by fields exist; authenticated actor namespace, delegation and attribution controls remain open. |
| 85 | R-RBAC-01 | Not covered | No role/action permission matrix, least-privilege policy or deny-by-default tests. |
| 86 | R-AUDIT-LOG-01 | Not covered | Record history fields are not a system audit-log retention/integrity policy. No such policy found. |
| 87 | R-BACKUP-01 | Not covered | No backup architecture or tested restore policy. |
| 88 | R-RPO-RTO-01 | Not covered | No approved recovery point/time objectives or measured evidence. |
| 89 | R-DR-AUTH-01 | Not covered | No disaster-recovery triggers, authority or runbook. |
| 90 | R-DR-EXERCISE-01 | Not covered | No recovery exercise plan/results; generic fixture planning is not a disaster-recovery exercise. |
| 91 | R-MONITOR-01 | Not covered | No operational metrics, alerts, escalation or monitoring-history policy. |
| 92 | R-SEC-INCIDENT-01 | Not covered | No security incident response runbook. |
| 93 | R-SEC-SEVERITY-01 | Not covered | No security severity taxonomy or escalation targets. |
| 94 | R-VULN-01 | Not covered | No vulnerability inventory, patch policy or exception process. |
| 95 | R-SUPPLY-CHAIN-01 | Partial coverage | Hash/pin concepts appear in artifact and dry-run planning; no SBOM, dependency provenance, build integrity or reproducible-build policy. |
| 96 | R-ENV-SEPARATION-01 | Not covered | No development/test/production separation or promotion policy. |
| 97 | R-CONFIG-01 | Partial coverage | Dry-run pinning references configuration as an input, but no effective-configuration schema, secret handling or drift policy. |
| 98 | R-RELEASE-ID-01 | Partial coverage | Proposal and artifact identities are referenced; no complete release manifest, deployed-artifact verification or release lifecycle policy. |
| 99 | R-ROLLBACK-POLICY-01 | Partial coverage | Rollback is a required dry-run evidence reference; eligibility, forward-fix, authority and data-compatibility policy remain open. |
| 100 | R-GO-NOGO-01 | Partial coverage | Review/certification records have outcomes, but no complete release go/no-go authority and reapproval procedure. |

## 4. Cross-check: Decisions 101–120

| Decision | Requirement ID | Cross-check result | Evidence / remaining gap |
|---:|---|---|---|
| 101 | R-REQ-TRACE-01 | Partial coverage | This requirements register maps decisions to requirement IDs and destinations; it does not yet map every row to exact implementation, test and approval evidence. |
| 102 | R-REQ-CONFLICT-01 | Not covered | No requirements-conflict record/resolution workflow or dissent-preservation procedure. |
| 103 | R-REQ-CHANGE-01 | Not covered | No versioned requirements baseline/change request/impact approval workflow. |
| 104 | R-REQ-CLOSURE-01 | Partial coverage | Decision 32 and the registers preserve incomplete states; no full closure/reopen process with evidence gates. |
| 105 | R-DOC-CONTROL-01 | Partial coverage | Documents have dated names, branch and draft labels; no formal ownership, immutable approval, withdrawal or retention procedure. |
| 106 | R-NORMATIVE-01 | Not covered | No complete normative-language standard, glossary or automated consistency policy. |
| 107 | R-SCHEMA-COMPAT-01 | Partial coverage | Schema version 2.0 is named and compatibility is a migration-report topic; compatibility matrix, consumer rules and deprecation policy remain open. |
| 108 | R-FIELD-NULL-01 | Partial coverage | Field tables state types/requiredness/nullability in places; there is no complete authoritative field catalogue/JSON Schema and raw absent-vs-null-vs-empty semantics remain open. |
| 109 | R-FIELD-NAME-01 | Partial coverage | Individual names are proposed; no global naming convention, glossary or ambiguity audit. |
| 110 | R-SCHEMA-INTEGRITY-01 | Partial coverage | Cross-record constraints are written in prose; no machine-readable schemas or executable cross-record validators. |
| 111 | R-VALIDATION-LAYERS-01 | Partial coverage | Validator responsibilities are described in fixture/governance prose; no implemented layered validator architecture or run contract. |
| 112 | R-VALIDATION-ERROR-01 | Not covered | No stable machine-readable error taxonomy, severity, remediation disposition or output schema. |
| 113 | R-TEST-COVERAGE-01 | Partial coverage | Fixture scenarios are listed by family; no complete requirement-to-test coverage map for all 1–127 decisions. |
| 114 | R-FIXTURE-PROVENANCE-01 | Partial coverage | Fixture plan specifies IDs, versions, input hashes and expected outcomes; no fixture files, manifest or provenance artifacts exist in the PR. |
| 115 | R-TEST-ISOLATION-01 | Partial coverage | Fixture plan requires synthetic isolated data and no canonical writes; no runner/environment/credential isolation evidence. |
| 116 | R-TEST-EVIDENCE-01 | Partial coverage | Fixture plan specifies actual result, output hash and timestamp; no execution records or result interpretation schema. |
| 117 | R-REGRESSION-01 | Not covered | No failure triage, regression selection, retained failure or re-run policy. |
| 118 | R-PERFORMANCE-01 | Not covered | No workload assumptions, thresholds or performance/scalability test plan. |
| 119 | R-ARCHIVE-01 | Not covered | No archive format, retention, retrieval or integrity policy. |
| 120 | R-EXPORT-01 | Not covered | No export schema, semantic-losslessness/redaction policy or round-trip fixtures. |

## 5. Cross-check: Decisions 121–127

| Decision | Requirement ID | Cross-check result | Evidence / remaining gap |
|---:|---|---|---|
| 121 | R-IMPORT-01 | Partial coverage | Legacy migration mappings are specified, but a general external-ingestion contract, quarantine and import authority are not. |
| 122 | R-IMPORT-RECON-01 | Partial coverage | Migration reconciliation preserves mismatches in principle; no general import conflict schema, pre-commit compare or repeatable resolution workflow. |
| 123 | R-API-GOV-01 | Not covered | No integration registry or API governance contract. |
| 124 | R-API-AUTH-01 | Not covered | No API authentication, credential lifecycle or per-operation authorization policy. |
| 125 | R-API-RESILIENCE-01 | Not covered | No rate-limit, retry/idempotency or partial-failure handling contract for APIs. |
| 126 | R-OBSERVABILITY-01 | Not covered | No metrics/logs/traces contract or diagnostic-versus-audit separation policy. |
| 127 | R-MAINTENANCE-01 | Not covered | No service maintenance/lifecycle runbook or post-maintenance verification policy. |

## 6. Fixture-plan coverage: what exists and what does not

The fixture plan provides useful scenario inventories for:

- record envelope and reference integrity;
- source, claim and assessment behavior;
- fatality units, cohorts and scope allocation;
- historical P checkpoints and transitions;
- timing and revision preservation;
- issues, reconciliation, certification and review;
- eleven P1-specific migration edge cases;
- sixteen proposed partition/allocation cases.

However, every item is a planned scenario, not an executed test. The plan itself says no fixture data, runner, JSON Schema, validator, migration script or dry run is created or executed. The additional partition fixtures are expressly blocked pending approval and encoding of the partition model.

Specific gaps:

1. No fixture execution output, actual result, runner version, output hash or retained run record.
2. No stable error-code catalogue for negative fixtures.
3. No complete map from each R-ID (especially 43–127) to one or more fixture IDs.
4. No property-based test implementation, concurrency test harness, storage immutability test or production-write isolation test.
5. No backup/restore, security, API, archive/export, performance or maintenance test suite.
6. D=0 fixture SCOPE-012 remains blocked.
7. Partition fixtures PART-001–016 remain proposed and blocked pending maintainer decision, JSON Schema and executable validator behavior.

## 7. Consolidated audit result

The three tranches provide substantive draft record contracts for the core evidence, adjudication, P-history, revision, issue, reconciliation and review families. They do not constitute a complete schema. Several decisions are represented only by a principle or placeholder; the operational/security/API/release requirements largely need separate policy documents.

The acceptance-fixture plan is a scenario catalogue only. No executable tests or pass results are evidenced by the reviewed PR file set.

Accordingly:

- No requirement in Decisions 43–127 is promoted to implemented or passed by this audit.
- Draft contracts remain provisional until exact machine-readable schemas, closed enums/state transitions, cardinality and cross-record constraints are specified.
- Fixture coverage remains planned until fixtures are encoded, run and their evidence retained.
- Operational requirements must be specified in separate architecture/policy artifacts; they should not be forced into fatality-record fields.
- Decision 32 remains FAIL / NOT YET COMPLETE.
- No canonical data, D/A/P, validators, exports, public pages, migration, merge or release is changed or authorized by this audit.

## 8. Recommended closure order

1. Resolve D=0, partition approval, allocation cardinality, P transition arithmetic and aggregate/unallocated checkpoint semantics.
2. Close source/claim semantics: vocabularies, source capture states, independence, authority, claim contradiction, attribution and hash verification.
3. Define incident identity, event matching, merge/split lineage, incident facts, attribution and lifecycle.
4. Complete exact field catalogue and JSON Schema for all core record families, including absence/null/empty/zero/false.
5. Define identity mapping and all ten migration-report schemas/acceptance criteria; resolve rollback and reproducibility contracts.
6. Convert fixture plan into stable synthetic fixture files and executable tests, map every requirement to tests, run them in isolation and retain results.
7. Specify the separate architecture/security/operations/release/API/archive/export policies without polluting the fatality data model.
8. Commission independent review against exact commit/blob pins; only then reconsider Decision 32 and the separate implementation gate.

**This is a traceability audit, not implementation approval or release authorization.**


## 9. Follow-up: foundational arithmetic proposal

The open D=0, partition/allocation, checkpoint-composition and P-transition issues have been converted into a decision-ready proposal: [P1-V2-FOUNDATIONAL-ARITHMETIC-RESOLUTION-PROPOSAL-2026-12-21.md](P1-V2-FOUNDATIONAL-ARITHMETIC-RESOLUTION-PROPOSAL-2026-12-21.md).

On 21 December 2026, the maintainer approved the D=0 and count-partition/allocation rules in §§2–3 of that proposal as the basis for the next specification revision. This changes their status from unapproved design proposals to approved design direction. It does not change the audit finding that no JSON Schema or executable fixture exists and no test has run. DZERO-001–006, PART-017–018 and ALLOC-017–018 are approved expected scenario definitions for fixture authoring; PTRANS-001–014 and PCHK-001–005 remain proposal-only. P-transition composition remains blocked pending a component-level structure. Decision 32 remains FAIL / NOT YET COMPLETE.


## 10. Maintainer approval update

The D=0 evidence rule, explicit empty zero-D partition, empty complete allocation semantics, component cardinality, disjointness, and treatment of unrepresented remainders are approved as design direction for the next tranche-2 revision. This is not implementation approval. Exact field-level contracts, JSON Schema, fixture files, validators and executed test evidence remain outstanding. P checkpoint composition and P-transition semantics are not approved; P-transition composition is specifically blocked until component-level quantities and correction reclassification are represented.


## 11. Follow-up: source and claim semantics

The next foundational block has been consolidated in [P1-V2-EVIDENCE-MODEL-RESOLUTION-PROPOSAL-2026-12-21.md](P1-V2-EVIDENCE-MODEL-RESOLUTION-PROPOSAL-2026-12-21.md). It addresses the tranche-1 open points and Decisions 23–26 and 33–35: source/version identity, source condition history, capture provenance, preservation/hash rules, proposition vocabulary, claim atomicity, locators, assessment rationale and vocabulary governance.

This is a decision-ready proposal, not an approved schema contract. In particular, the distinction between source content versions and capture observations may require a separate source_observation record family; that structural choice is deliberately not implemented or silently assumed. The new fixture scenarios remain unencoded and unexecuted. Decision 32 remains FAIL / NOT YET COMPLETE.


## 12. Shared infrastructure follow-up

The [record-family inventory](P1-V2-RECORD-FAMILY-INVENTORY-2026-12-21.md) consolidates the 22 families named across the current tranches and addenda and separates them from proposed shared infrastructure. The [shared record infrastructure proposal](P1-V2-SHARED-RECORD-INFRASTRUCTURE-PROPOSAL-2026-12-21.md) proposes an append-only `issue_event` family, immutable vocabulary registry/release manifest, and source publication-time provenance. These proposals are not approved as normative schema and must not be represented as implemented. They address dependencies exposed by the source-observation fixture work. Decision 32 remains FAIL / NOT YET COMPLETE.


## Publication-time provenance coverage update — 21 December 2026

A dedicated [claim-only publication-time provenance proposal](P1-V2-PUBLICATION-TIME-PROVENANCE-RESOLUTION-PROPOSAL-2026-12-21.md) and ten synthetic scenarios (`PUBTIME-001`–`PUBTIME-010`) have been authored. They propose a `publication_time` claim linked to an existing `timing_assertion`, exact claim-source-link evidence, and read-only source display projections. This closes the design exploration enough to request a maintainer decision, but it does not count as approved contract, frozen schema, executed fixture or implementation. Existing tranche-1 `published_at` / `published_date` fields remain unchanged in the historical proposal text until approval and consolidation. Do not remove or transform production fields.


## Decision 129 — typed-reference coverage update

Decision 129 is approved and recorded. The tranche-2 field rows now use `array[typed_reference]` where the evidence array spans multiple record families; fixed-target references remain strings. External publication artifact locators are explicitly distinguished from record references and remain a separate schema task. Ten synthetic `TREF-001`–`TREF-010` fixtures were added; they have not been executed. This does not mean the global reference graph or JSON Schema is complete.

## Decision 130 — external evidence locator coverage

Decision 130 is approved. The field-level specification defines one external locator object and applies it to P checkpoint/transition publication evidence and source retained-copy references. Ten synthetic `ELOC-001`–`ELOC-010` fixtures are added, unexecuted. External locators are distinct from ledger record references and in-source passage locators. Exact URL/commit/archive grammar and frozen schema remain open.

## Decision 131 — source relationship coverage update

Decision 131 is approved and recorded in tranche-1 successor §15. The `source_relationship` family captures evidence-linked relationships between sources, with explicit direction, unresolved states and append-only supersession. Ten synthetic `SREL-001`–`SREL-010` fixtures have been added; they remain `NOT_RUN`. The family does not create a universal source ranking or automatically change claim assessment. Source authority, reliability and independence remain separate dimensions. The record-family inventory now names 23 families. Frozen vocabulary, JSON Schema, executable validator and fixture runner remain outstanding.


## Decision 132 — source assessment coverage update

Decision 132 is approved and recorded in tranche-1 successor §16. The proposed `source_assessment` family separates contextual authority, scoped reliability and pairwise/proposition-sensitive independence. It requires qualitative reasoning, evidence, assessor and supersession; it prohibits numeric/ordinal scoring, universal rankings, fixed source-count thresholds and automatic claim weighting. Ten synthetic `SASM-001`–`SASM-010` fixtures are authored and remain `NOT_RUN`. The inventory now names 24 families. Frozen schema, vocabulary releases, executable validation and tests remain outstanding.

## Decisions 133–145 — coverage cross-check update (21 December 2026)

- **133 — incident identity:** explicit evidence-linked match/merge/split decisions, stable lineage and preservation of predecessor histories are specified in tranche 1 successor §17. Ten synthetic fixtures are authored; executable schema and identity-allocation validation remain open.
- **134 — atomic incident facts:** existing `claim`, `claim_source_link` and `claim_assessment` are reused; no parallel mutable incident-fact family is added. Tranche 1 successor §18 and ten fixtures specify the principle; exact proposition vocabulary and projections remain open.
- **135 — event time and location precision:** occurrence time is separated from publication/retrieval/assessment time; source precision and local expressions are preserved. Tranche 1 successor §19 and ten fixtures specify the principle; exact temporal/location object schemas, CRS and vocabularies remain open.
- **136 — incident attribution:** attribution is an atomic claim using the existing claim model, with source basis and competing claims preserved. Tranche 1 successor §20 and ten fixtures are authored; exact controlled vocabulary and validation remain open.
- **137 — civilian/non-combatant status and scope separation:** status claims/assessments remain distinct from explicit scope decisions; unknown/disputed states are retained. Tranche 1 successor §21 and ten fixtures are authored; exact status vocabulary and field schemas remain open.
- **138 — scope adjudication and allocation integrity:** explicit scope decisions, count partitions, component allocation and non-forced reconciliation are specified in principle. Tranche 1 successor §22, tranche 2 and the partition/allocation addendum contain proposed contracts; the addendum's approval and exact executable constraints remain outstanding.
- **139 — bounded D=0 snapshot:** zero is a scoped, time-bounded evidence finding, never a default from an empty register. Tranche 1 successor §23 and ten fixtures are authored; exact snapshot schema and executable coverage remain open.
- **140 — immutable dated P checkpoint:** P is a historical public reporting checkpoint, independent of D and A. Tranche 1 successor §24 and ten fixtures are authored; exact checkpoint schema and reconciliation rules remain open.
- **141 — signed transition quantities:** positive, negative and zero transition semantics and checkpoint arithmetic are specified in tranche 1 successor §25 with ten fixtures; canonical representation, overflow handling and validator errors remain open.
- **142 — transition identity, ordering and idempotency:** stable transition identity, predecessor binding, duplicate handling and concurrent-successor safeguards are specified in tranche 1 successor §26 with ten fixtures; canonicalization, key format and executable concurrency tests remain open.
- **143 — checkpoint publication and release controls:** internal validity is distinct from authorized public release; exact artifact binding and preservation of prior release are specified in tranche 1 successor §27 with ten fixtures.
- **144 — atomic publication transaction and recovery:** preparation, one commit point, durable-state recovery and idempotent retries are specified in tranche 1 successor §28 with ten fixtures; storage consistency and transaction implementation remain open.
- **145 — authorization validity, revocation and audit:** exact-scope authorization, commit-time policy and historical audit preservation are specified in tranche 1 successor §29 with ten fixtures; identity/grant schema, revocation protocol and role/quorum policy remain open.

### Consolidated status

Decisions 133–145 have documented design principles and synthetic acceptance scenarios. Their expected outcomes are not execution results. Across these decisions, no frozen JSON Schema, executable validator, stable error-code catalogue or fixture runner has been established. Decision 32 therefore remains FAIL / NOT YET COMPLETE; no decision in this cross-check authorizes implementation, migration, canonical-data changes, merge or release.

## Ten migration reports — coverage update (21 December 2026)

All ten required migration reports now have proposed row-level contracts and acceptance criteria, a proposed JSON Schema with ten report variants, and twenty synthetic positive/negative scenarios. See `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`, `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json`, and `fixtures/v2-evidence-model/ten-migration-report-schema-fixtures-v0.1.0-proposed.json`.

Status: provisionally specified at logical and structural-schema level; not JSON-Schema-meta-validated, not semantically validated, not executed. Source pin verification, cross-report joins/arithmetic, global uniqueness, compatibility consumer inventory, stable error codes, deterministic runner and read-only enforcement remain open. No report is generated. Decision 32 remains FAIL / NOT YET COMPLETE.


## Core evidence record schema coverage (21 December 2026)

A proposed structural JSON Schema now covers six core evidence families: `source`, `source_version`, `source_observation`, `claim`, `claim_source_link` and `claim_assessment`. Twelve synthetic scenarios are authored. This advances these six families to provisional structural-schema coverage only; JSON Schema meta-validation, cross-record resolution, lineage/acyclicity, vocabulary registry pinning, actor semantics and fixture execution remain open. The remaining record families are not covered by this schema. Decision 32 remains FAIL / NOT YET COMPLETE.


## Additional evidence-model schema coverage (21 December 2026)

Proposed structural JSON Schema branches now cover `source_relationship`, `source_assessment` and `incident_identity_decision`, with six synthetic scenarios. Combined with the six core evidence families, nine tranche-1/addendum families have structural-schema proposals. Semantic checks remain necessary for source-pair identity, version ownership, dimension-specific subject cardinality, identity-operation cardinality, claim/evidence allocation and append-only supersession. Not meta-validated or executed. Decision 32 remains FAIL / NOT YET COMPLETE.


## JSON Schema family coverage matrix (21 December 2026)

`P1-V2-JSON-SCHEMA-COVERAGE-MATRIX-2026-12-21.md` now inventories the 25 named families plus the count-partition and shared issue/vocabulary infrastructure. Nine record families have proposed structural schema branches; the rest remain prose-only or have unresolved record envelopes. Three schema files are tracked, including the ten report variants. None has been meta-validated or executed. Decision 32 remains FAIL / NOT YET COMPLETE.


## Tranche-two and publication-attempt schema coverage (21 December 2026)

Seven tranche-two ledger families now have proposed structural schema branches and 14 synthetic scenarios. Decision 147 adds the separate append-only `publication_attempt` family, its proposed structural schema and eight synthetic scenarios. See `P1-V2-FIELD-LEVEL-SPECIFICATION-TRANCHE-2-PROPOSED-2026-12-21.md` §14 and `P1-V2-JSON-SCHEMA-COVERAGE-MATRIX-2026-12-21.md`. All fixtures remain NOT_RUN. Cohort overlap, allocation arithmetic, cross-record references, P transition sequencing/idempotency, authorization binding and atomic release-pointer behavior remain semantic/runtime validation requirements.


## Decision 148 — count partition and allocation cardinality

The tranche-two schema now covers `count_partition` as an eighth family and implements the structural part of Decision 148: partition IDs on units/cohorts, count_partition_id on scope decisions, and typed component_refs in allocations. Ten new synthetic scenarios cover partition disjointness, component uniqueness, incomplete/complete arithmetic, allocation cardinality and D=0. All remain NOT_RUN; semantic validation is still required.


## Tranche-three governance and migration schema coverage

A proposed structural schema now covers all nine tranche-three record families, with 18 synthetic scenarios. Together with the earlier tranche-one, tranche-two, publication-attempt and report schemas, all 27 listed ledger record families have proposed structural branches. The two shared infrastructure families `issue_event` and `vocabulary_entry` still need frozen schemas. No schema has been meta-validated or fixture-executed; all scenarios remain NOT_RUN.


## Shared infrastructure schema coverage

Proposed structural schema branches now cover both shared infrastructure families, `issue_event` and `vocabulary_entry`, plus the vocabulary release manifest artifact shape. The issue/vocabulary fixture pack contains 12 scenarios and is aligned to typed evidence references and release-pinned events. This completes proposed structural branch coverage for all 27 ledger record families and the two shared infrastructure families. No meta-validation or fixture execution has occurred.


## Validation contract and stable error catalogue

Added a proposed eight-phase read-only validation contract, deterministic result envelope and 70 proposed error codes, with 14 synthetic cases for code/severity/state behavior. The codes are not frozen or implemented, and fixtures remain NOT_RUN. Structural schemas alone do not satisfy semantic validation or Decision 32.


## Decision 151 — error catalogue version 1.0.0

The 70 validation error codes and their conditions/severities are now approved as design version `1.0.0`. Codes are non-reusable and cannot be repurposed. The validator and fixtures must identify this exact catalogue version. This does not mean a validator exists or tests have run.


## Validation result artifact schema

A separate proposed schema now defines the validator's own result artifact, including source/schema/vocabulary pins, runtime/configuration, error-catalogue version, read-only declaration, overall state, severity counts and findings. Eight synthetic cases are authored. They remain NOT_RUN; no validator execution is implied.


## Decision 152 — raw-value preservation

Revision annotations and legacy mappings now use a presence-aware raw-value wrapper distinguishing present, explicit JSON null and absent. Eight scenarios cover the states and source pin/path integrity. The schema cannot prove exact token extraction/digest without pinned-source semantic validation; fixtures remain NOT_RUN.


## Decision 153 — mapping cardinality safeguards

The tranche-three mapping schema now represents multiple destinations per source, with per-destination validation/justification/transformation/evidence/approval and an independent reconciliation reference for many-to-one groups. Ten fixtures cover these safeguards. This implements the user's earlier approved Decision 50; no re-approval request is made. Path grammar and transformation DSL remain open.


## Decisions 51–52 applied

The field-level reassessment contract now uses `affirmed`, `revised`, `withdrawn`, `unresolved` and `superseded`, preserving prior assessment and lineage. A certification now pins exact current approved scope decisions and confirmed partitions, counts accepted allocations only, retains excluded/pending rows, deduplicates components, and requires independent reproduction from identical pins. Ten fixtures are authored; all remain NOT_RUN.


## Decision 155 — scope-decision approval

Scope-decision records now carry explicit approval state, approver, timestamp and approval evidence. A certification requires exact pinned decisions to be adjudicated and approved and their partitions confirmed. Four fixtures cover missing/invalid approval and invalidation after input changes; all remain NOT_RUN.


## Latest tranche-three reconciliation — Decisions 152–155

Decision 152 distinguishes present, explicit null and absent legacy values with source-bound raw capture. Decision 153 applies previously approved migration Decision 50 to per-destination mapping cardinality, independent many-to-one reconciliation and deterministic/testable transformations. Decision 154 applies previously approved Decisions 51–52 to reassessment dispositions and pinned reproducible A certification. Decision 155 adds explicit approval state to scope decisions; adjudicated alone is insufficient for certified A. New fixture packs cover these rules and remain NOT_RUN.


## Decision 156 — JSON Pointer field-path grammar

Decision 156 freezes RFC 6901 JSON Pointer for source/target mapping paths. The tranche-three schema checks syntax; eight fixtures cover escapes, invalid forms and unresolved paths. Array-index semantics and exact resolution against pinned source/target schemas remain semantic checks. Fixtures remain NOT_RUN.


## Decision 157 — shared infrastructure schemas

The shared infrastructure schema is no longer merely a generic placeholder: it now defines the five controlled issue event kinds and strict payload variants, immutable vocabulary-entry fields and manifest membership shape. The fixture pack includes all five event-kind entries and a valid negative case where the pinned release omits the requested code. Semantic replay, append-only enforcement, uniqueness, release immutability and digest verification remain unexecuted. No production registry or release has been created.


## Current execution and decision reconciliation — 22 December 2026

This addendum supersedes earlier status statements in this cross-check where they say publication-time authority is undecided, Decision 156/157 fixtures remain wholly NOT_RUN, or no semantic execution has occurred.

- Decision 128 is approved: publication-time authority is claim-only (publication_time claim + timing_assertion, exact claim_source_link/source_version evidence); no independently writable published_at/published_date fields in canonical v2 source. Legacy production fields remain unchanged.
- Decision 156: all eight JSON Pointer fixture outcomes matched in bounded CI. Production source/target pin verification and mapping execution remain NOT_RUN.
- Decision 157: five issue-event kinds only, each bound to its strict payload; exactly one opened event at sequence 1; reopened references the exact preceding resolution event; materialized issue projection is checked against event replay. The issue/vocabulary pack has 19 scenarios, all 19 expected outcomes matched (six PASS, eleven REJECT, two BLOCK). Unknown historical occurred_at/actor_id values remain explicit nulls.
- Decisions 158–159: 12 canonical digest vectors matched (ten PASS, two REJECT), including issue_event and vocabulary_release_manifest under RFC8785-JCS-SHA256-v1. This is synthetic digest verification, not production manifest/event verification.
- Current bounded structural inventory: 38 fixture packs, 374 scenarios discovered and 541 embedded record instances checked; three packs / 33 scenarios are excluded; 15 negative scenarios with structural errors are observed but not graded; 14 explicit negative structural outcomes are matched.
- Current bounded cross-record resolver: 96 fixture scenarios, 94 PASS and two BLOCKED. It is not full production graph resolution.
- All eight proposed JSON Schema files pass Draft 2020-12 meta-validation; 44 internal references resolve and no external references remain. The family registry maps 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 branches; 29 record-family contracts are checked.
- Legacy source/revision reference check remains 286 incidents, 858 unique sources, 370 unique revisions and 744 revision-to-source references, with zero duplicates/dangling references.

Durable append-only storage, full production v2 history replay, production vocabulary release immutability/digest verification, operation-level D/A/P non-mutation, full migration dry-run/rollback, authorization/release controls and independent certification remain NOT_RUN/BLOCKED. Decision 32 remains FAIL / NOT YET COMPLETE. The fixture packs' own execution_status metadata is not mutated by these bounded runners.
