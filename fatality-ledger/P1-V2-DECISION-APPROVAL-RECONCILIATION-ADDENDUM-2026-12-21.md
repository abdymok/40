# P1 v2 decision-approval reconciliation addendum

**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** REVIEW ADDENDUM — draft for maintainer review  
**Parent decision log:** `P1-V2-SCHEMA-DECISION-LOG-2026-12-21.md`  
**Related requirements review:** `P1-V2-SCHEMA-COMPLETENESS-REVIEW-2026-12-21.md`

## 1. Purpose

This addendum reconciles the schema-design decisions recorded in the repository with the additional decisions approved by the maintainer in the conversation on 21 December 2026.

It does not replace or rewrite the original decision log. The original log contains Decisions 1–42. Decisions 43–127 were approved in conversation but are not represented in that log at the time this addendum was prepared. This document records that distinction rather than retroactively representing conversation approvals as earlier repository entries.

The companion requirements-traceability addendum maps the additional decisions to requirements, destination documents, completeness status and next evidence.

## 2. Three distinct states

The following states MUST remain distinct:

1. **Conversation approval:** the maintainer explicitly approved the decision in the conversation.
2. **Repository record:** the decision and its scope are recorded in a version-controlled decision document.
3. **Implementation/evidence:** a requirement is implemented, validated or operationally tested, with evidence tied to exact artifact versions.

An approval does not by itself create a repository record or implement a requirement. A repository record does not prove implementation. A passing test does not establish factual truth, scope adjudication, D/A/P values or release authority.

## 3. Decision-series reconciliation

| Series | Decisions | Current record | Meaning |
|---|---:|---|---|
| Schema design | 1–42 | Recorded in the parent schema decision log on this branch | Existing approved schema-design decisions; exact field-level closure remains incomplete. |
| Schema / architecture / operations extensions | 43–127 | Approved in the 21 December conversation; not yet added to the parent decision log | Conversation approvals captured by this addendum; formal repository integration remains a review action. |
| Migration contract | 1–6 | Separate migration-contract decision log on the migration-contract branch | A separate decision series. Do not renumber or merge it into the schema series. |

The existing `P1-V2-SCHEMA-COMPLETENESS-REVIEW-2026-12-21.md` already contains a decision-to-requirement matrix for the earlier schema work and an inventory of 35 requirements. Its reported coverage counts are a historical snapshot of that review, not a count of all decisions now approved through Decision 127. The companion addendum extends that traceability; it does not silently rewrite the historical review result.

## 4. Additional approved decisions: 43–81

These decisions primarily extend core data semantics, evidence, adjudication, migration controls and review authority. Their approval is recorded here as conversation approval; exact schemas, tests and implementation status remain separate.

| Decision | Approved subject | Primary destination |
|---:|---|---|
| 43 | Partition integrity and allocation cardinality | Core schema / field specification / validators |
| 44 | D=0 handling | Core schema / arithmetic invariants / fixtures |
| 45 | P transition arithmetic and direction | P history model / validators |
| 46 | Timing precision and interval semantics | Timing contract / fixtures |
| 47 | Lossless preservation of legacy values | Migration contract / mapping records |
| 48 | Unresolved issue history | Issue record / audit policy |
| 49 | Revision-kind vocabulary and approval authority | Revision mapping / migration governance |
| 50 | Legacy mapping target paths | Legacy mapping contract |
| 51 | Reassessment disposition taxonomy | Reassessment record / workflow |
| 52 | A certification universe and calculation | A certification / adjudication contract |
| 53 | Record identity and matching | Identity mapping / migration reconciliation |
| 54 | Hashing, canonical serialization and reproducibility | Artifact integrity / migration and audit policy |
| 55 | Independent reviewer qualifications and independence | Review governance |
| 56 | Reviewer privacy, email retention and public redaction | Review/privacy policy |
| 57 | Rollback protocol and proof of restoration | Reversible migration / recovery plan |
| 58 | Migration report contracts and acceptance criteria | Migration report specification |
| 59 | Source-condition and claim-proposition vocabularies | Evidence schema |
| 60 | P checkpoint composition and reconciliation | P checkpoint / contribution schema |
| 61 | Source-condition and claim-vocabulary governance | Evidence vocabulary governance |
| 62 | Source-condition transition history | Source-version and status history |
| 63 | Claim supersession and contradiction | Claim/evidence schema |
| 64 | Claim granularity and atomicity | Claim schema / validators |
| 65 | Evidence sufficiency and assessment rationale | Claim-assessment contract |
| 66 | Evidence independence and source relationships | Evidence provenance model |
| 67 | Preservation of original source wording | Source-version contract |
| 68 | Source hash algorithms and verification | Source provenance / integrity policy |
| 69 | Source capture failures and unavailable evidence | Source-version / issue handling |
| 70 | Source identity and duplicate detection | Source registry / validators |
| 71 | Source authority and evidentiary weight | Evidence assessment policy |
| 72 | Claim-to-incident attribution | Claim / incident relationship |
| 73 | Incident identity and event matching | Incident identity / migration matching |
| 74 | Incident merge and split mechanics | Incident lifecycle / lineage |
| 75 | Incident date, location and event description | Incident schema / temporal and location semantics |
| 76 | Incident attribution and responsibility | Incident assessment / provenance |
| 77 | Incident status and lifecycle | Incident lifecycle model |
| 78 | Incident review and approval authority | Adjudication governance |
| 79 | Approval revocation and invalidation | Approval/audit lifecycle |
| 80 | Dependency tracking and impact analysis | Requirements and change governance |
| 81 | Change control and authorization boundaries | Governance / release controls |

## 5. Additional approved decisions: 82–120

These decisions establish system-wide operational, security, release, requirements, testing, archival and interoperability controls. They MUST NOT be converted automatically into fields on fatality, incident, source or claim records. Their primary home is architecture, operational policy, requirements governance, test governance or migration/export specifications.

| Decision | Approved subject | Primary destination |
|---:|---|---|
| 82 | Concurrency and simultaneous changes | Architecture / transaction controls |
| 83 | Append-only enforcement and immutable records | Storage architecture / audit controls |
| 84 | Actor identity and accountability | Identity and audit policy |
| 85 | Role and permission matrix | Authorization policy |
| 86 | Audit-log retention and integrity | Audit/security policy |
| 87 | Backup strategy and disaster recovery | Operations / recovery plan |
| 88 | Backup frequency and recovery objectives | Operations / recovery objectives |
| 89 | Disaster-recovery authority and procedure | Operations / incident response |
| 90 | Disaster-recovery exercises and evidence | Operations / test evidence |
| 91 | Operational monitoring and alerting | Operations / observability |
| 92 | Incident response and security-event management | Security operations |
| 93 | Security incident severity and escalation | Security operations |
| 94 | Vulnerability management and security updates | Security operations / supply-chain |
| 95 | Software supply-chain integrity | Build and release policy |
| 96 | Development, testing and production separation | Environment and deployment policy |
| 97 | Configuration management and reproducibility | Configuration / build governance |
| 98 | Release versioning and artifact identification | Release policy |
| 99 | Release rollback and forward-fix policy | Release / recovery policy |
| 100 | Release acceptance and go/no-go criteria | Release governance |
| 101 | Requirements traceability | Requirements register |
| 102 | Requirements conflict resolution | Requirements governance |
| 103 | Requirements change and impact control | Change governance |
| 104 | Requirements completeness and closure | Requirements governance |
| 105 | Specification publication and document control | Document governance |
| 106 | Specification structure and normative language | Specification governance |
| 107 | Schema versioning and compatibility policy | Schema/version policy |
| 108 | Field definitions and nullability | Field-level schema |
| 109 | Field naming and semantic consistency | Field-level schema |
| 110 | Schema constraints and cross-record integrity | JSON Schema / validators |
| 111 | Validation architecture | Validator architecture |
| 112 | Validation error classification and remediation | Validator contract / operations |
| 113 | Validation coverage and test completeness | Test plan / acceptance criteria |
| 114 | Test data governance and fixture provenance | Test governance |
| 115 | Test execution isolation and reproducibility | Test execution policy |
| 116 | Test result interpretation and evidence sufficiency | Acceptance policy |
| 117 | Test failure triage and regression control | Test / release policy |
| 118 | Performance and scalability requirements | Non-functional requirements / performance tests |
| 119 | Data archival and long-term accessibility | Data lifecycle / archive policy |
| 120 | Data export and interoperability | Export contract / interoperability tests |

## 6. Additional approved decisions: 121–127

| Decision | Approved subject | Primary destination |
|---:|---|---|
| 121 | Import controls and external data ingestion | Import contract / ingestion controls |
| 122 | Import reconciliation and conflict handling | Import reconciliation / issue workflow |
| 123 | External system integrations and API governance | Integration architecture |
| 124 | API authentication and authorization | API security policy |
| 125 | API rate limits, availability and failure handling | API operational policy |
| 126 | API observability and operational diagnostics | Observability / audit policy |
| 127 | Operational maintenance and service lifecycle | Operations / maintenance policy |

## 7. Cross-cutting interpretation rules

- The D/A/P separation remains mandatory: D is documented deaths, A is the result of explicit accepted-contribution adjudication, and P is the actual published public minimum at a dated checkpoint. None is derived from another.
- No unknown, pending, indeterminate, unreconciled, partial or source-conflicted state may be converted to zero, silently resolved or filled by arithmetic.
- Individual fatality units require evidence for individual deaths. Count cohorts represent supported quantities without invented identities. Units and cohorts must not overlap.
- Historical P checkpoints remain records of what was actually published. Corrections append new events; they do not overwrite historical checkpoints.
- Evidence status, claim assessment, incident status, scope allocation and publication status are distinct concepts. A change in one does not automatically change another.
- Append-only and auditability requirements require enforcement and tests; a prose promise alone is not implementation evidence.
- Operational success, validator success, reviewer sign-off and release authorization are distinct gates.
- No decision in this addendum authorizes canonical-data changes, D/A/P recalculation, A certification, migration execution, production validator changes, PR merge, publication or release.

## 8. Known cross-document issue: injury wording

The parent migration-contract proposal on PR #383 contains a timing phrase that refers to injury dates. The schema proposal and the standing project scope exclude injury tracking. No injury field, injury cohort or injury analysis is authorized or to be introduced.

The wording defect must be corrected through the migration-contract PR's own review path. This addendum does not edit PR #383 or silently alter its approved decision log. If exact raw legacy source text contains injury references, such text may only be retained as source provenance where necessary; it is not a modeled injury datum.

## 9. Independent review record: bounded statement

The maintainer reported that independent reviewer Credis Dervish replied: “PASS” after reviewing items A–D. That is recorded as a reviewer-reported result for those items only. The brief reply, as currently evidenced, does not enumerate the exact artifact hashes, review date, qualifications, detailed findings or conditions. It must not be represented as an independent pass of the entire 1–127 decision set, the complete schema, the migration, or Decision 32.

A later formal review record must identify the exact artifacts and pins, review scope, reviewer qualification/independence, findings, severity, evidence, disposition and approval authority.

## 10. Current gate and non-actions

- Decisions 1–42 are present in the repository decision log.
- Decisions 43–127 have conversation approval and are listed in this addendum; their formal incorporation into the main decision log remains a document-governance action.
- The existing requirements review covers its stated baseline and must be read with the companion addendum.
- Exact field contracts, JSON Schema, complete enums, cross-record constraints, executable validators, fixture execution and migration-report acceptance remain open to the extent identified in the companion register.
- No implementation, migration or dry run is authorized or claimed.
- No canonical data, sidecars, D/A/P values, production validators, exports, dashboards or public pages have been changed by this addendum.
- PR #384 remains a draft proposal. PR #383 remains a separate migration-contract proposal.

**This addendum records and classifies approvals. It does not declare the schema complete, pass Decision 32, or authorize implementation or release.**


## 11. Decision 129 — typed-reference rule approved

Decision 129 was approved by the maintainer on 21 December 2026. Fixed-target references use simple ID strings with strict namespace and record-family validation. Multi-target references and arrays spanning multiple families use typed objects containing exactly `record_type` and `record_id`. No mixed string/object representations or prefix-based type inference are allowed for multi-family fields. Publication-time source and claim-source-link references are fixed-target strings. This is approval for specification, reference-graph and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 129 — typed-reference representation approved (21 December 2026)

The maintainer approved fixed-target string references and multi-target typed objects containing exactly `record_type` and `record_id`. Multi-family arrays must use typed objects consistently; no heuristic prefix inference, mixed representation or silent coercion. Wrong type, namespace mismatch, dangling/cross-release target and duplicate logical reference are rejection conditions. Publication-time `subject_ref` and `evidence_refs` remain fixed-target strings (`source` and `claim_source_link`). Tranche-2 evidence arrays that span families use typed objects. This approval authorizes specification, reference-graph and fixture work only, not production changes, migration, validator deployment, merge or release.

## Decision 130 — external evidence locator contract approved (21 December 2026)

Approved a distinct external `evidence_locator` object with exactly `locator_type`, `locator_value`, `content_digest`, `captured_at` and `source_version_id`. Allowed locator types are `url`, `git_commit`, `archive_object` and `artifact`. The exact locator is preserved; SHA-256 applies to retained bytes, never to a URL string as a substitute for content. Capture time is distinct from publication time. A source-version reference is fixed-target and must resolve in the pinned dataset. A locator's existence or digest does not establish authenticity, truth or claim support. This is specification/fixture approval only; no production change, migration, validator deployment, merge or release is authorized.
## Decision 131 — source relationships and independence (approved, 21 December 2026)

Approved a `source_relationship` record family for evidenced relationships between stable sources, optionally scoped to exact versions. It distinguishes mirrors, republication, syndication, translation, quotation, derivation, shared origin and unspecified relatedness. Direction is explicit (`a_to_b`, `b_to_a`, `undirected`, `unknown`); unknown is not coerced into independence or dependence. Relationships are evidence-linked, reasoned and append-only with supersession lineage. Similar wording alone does not prove derivation. Related copies are not independent corroboration of the same underlying report, though they remain useful evidence of dissemination and publisher treatment. Relationship status does not automatically change claim assessment, source authority/reliability or D/A/P. Authority, reliability and independence remain separate dimensions. Exact field contract is in tranche-1 successor §15; executable schema and fixtures remain to be authored.
## Decision 132 — source authority, reliability and independence (approved, 21 December 2026)

Approved distinct, scoped, qualitative assessments for authority, reliability and independence. Authority is contextual competence/standing for a subject; reliability is demonstrated dependability for the information and scope; independence is separate evidentiary origin for the source pair and proposition. None implies another.

A proposed append-only `source_assessment` family records the dimension, typed subject references, explicit scope, qualitative conclusion, status, evidence, rationale, assessor and supersession. No numeric or ordinal score, star rating, universal ranking, fixed source-count threshold or automatic trusted-source list. Independence assessment must cite relevant source-relationship evidence; no recorded relationship is not proof of independence. These assessments do not automatically determine claim status or change scope, attribution, D, A or P. Exact proposed field contract is tranche-1 successor §16. This approval authorizes specification and fixture work only, not implementation, migration, merge or release.

## Decision 133 — incident identity, matching, merging and splitting (approved under standing maintainer instruction, 21 December 2026)

Approved stable incident identity and explicit, evidence-linked identity decisions. Similar dates, locations or descriptions do not establish identity by themselves. Match decisions must record their evidence, rationale, qualitative confidence and unresolved alternatives. Merge and split operations preserve all predecessor identifiers and histories through append-only lineage; they never overwrite or erase prior incident records. A split must explicitly allocate claims and evidence to successor incidents or leave them unallocated with reasons. Unresolved identity conflicts remain unresolved. No merge, split or identity decision automatically changes D, A or P; any count consequence requires separate explicit adjudication. This authorizes proposal/specification/fixture work only, not production implementation, canonical data changes, migration, validators, merge or release.
## Decision 134 — incident facts as atomic claims (approved under standing maintainer instruction, 21 December 2026)

Approved the existing atomic `claim` / `claim_source_link` / `claim_assessment` model as the representation for incident facts; no parallel mutable `incident_fact` record family is introduced. Incident-specific claims retain `incident_id` and, where appropriate, `subject_ref`. Separately assessable propositions (including event date, location, damage type, attribution, identity, quantity and civilian status) must be separate claims. Source-reported statements are evidence-linked propositions, not automatically accepted incident facts. Contradictory claims remain separately attributable and visible; no silent winner, averaging or narrative overwrite. Claim assessments preserve their own append-only histories. Incident summaries are reproducible projections of claims and assessments, not independent evidence. Corrections to one proposition do not overwrite unrelated claims. No claim or summary automatically changes D, A or P; scope and publication effects require their separate explicit decisions. This authorizes specification and fixture work only, not production implementation, migration, validator deployment, merge or release.
## Decision 135 — event time and location precision (approved under standing maintainer instruction, 21 December 2026)

Approved explicit preservation of the precision and uncertainty of event-time and location claims. Event occurrence time is distinct from publication time, retrieval/capture time and assessment time. Date-only, approximate, bounded-interval and exact-time reports must retain their stated precision; no artificial hour, minute, timezone or ordering is inferred. Timezone and offset are retained only when evidenced; local civil time and UTC conversion must not erase the original expression. Location claims preserve the source's actual geographic granularity and wording, including district, settlement, street, facility or coordinate precision where supported. A broad place name must not be silently upgraded to a precise point, nor a precise point generalized in a way that loses material provenance. Conflicting or overlapping time/location claims remain separately attributable and assessed. No derived time or location projection is independent evidence, and no such claim automatically changes incident identity, D, A or P. Specification/fixture work only; no production implementation, migration, validator deployment, merge or release is authorized.
## Decision 136 — incident attribution as a distinct, evidence-linked claim (approved under standing maintainer instruction, 21 December 2026)

Approved attribution as an atomic `incident_attribution` claim, distinct from source wording, evidence and project assessment. Preserve the exact attributed target and role as stated; use a stable target reference only when an existing verified identity record resolves it, otherwise retain the source's exact label and an unresolved reference. Distinguish the source's attribution basis/stance (direct observation, official statement, eyewitness statement, analytical assessment, unverified allegation, denial or other) without treating that category as proof. Competing attributions and denials remain separate claims, with their own source links and assessments. Do not infer an actor from weapon type, direction, location, political context or other circumstantial detail alone. Unknown target or attribution remains unknown. Attribution does not automatically establish civilian status, combatant status, scope eligibility, incident identity or D/A/P. Specification and fixture work only; no production implementation, migration, validator deployment, merge or release is authorized.
## Decision 137 — civilian/non-combatant status and scope eligibility remain separate (approved under standing maintainer instruction, 21 December 2026)

Approved a strict separation between evidence about a person's status, the project's scope adjudication and any ledger allocation. Civilian/non-combatant status is represented as an atomic, time- and event-relevant claim with evidence and explicit assessment; source labels are preserved as attributed statements, not accepted classifications. Distinguish `civilian`, `combatant`, `other_non_combatant`, `unknown` and `disputed` only as descriptive status conclusions where evidence supports them; `unknown` and `disputed` are not forced into either side. Military affiliation, employment, reserve status, leave status, uniform, location or occupation alone do not mechanically determine status at the relevant event. A person's status at the time/event is not inferred from status at another time. Project scope eligibility is a separate explicit, reasoned scope decision; neither a status claim nor its assessment automatically admits or excludes a death. No status claim changes D, A or P automatically. Specification and fixture work only; no production implementation, migration, validator deployment, merge or release is authorized.
## Decision 138 — scope decisions and allocation integrity (approved under standing maintainer instruction, 21 December 2026)

Approved that scope adjudication and quantitative allocation are explicit, evidence-linked decisions, separate from source claims and status assessments. Every scope decision identifies its subject, scope rule/version, disposition, evidence and rationale; accepted, excluded, pending and indeterminate outcomes remain distinguishable. A quantity allocation must identify the documented-death unit or aggregate unit it allocates, state a positive integer quantity, identify its evidence-backed basis and preserve its decision history. Where a documented quantity is completely allocated, the mutually exclusive allocations must reconcile exactly to D. Where allocation is incomplete, the unallocated remainder must be explicit and non-negative; no forced balancing or invented identity is permitted. Reassessment, reversal and correction are append-only and preserve prior decisions and their effects. A changes only through the accepted-allocation process; changes to A do not silently rewrite D or historical/public P. This is a contract decision, not authorization to alter canonical ledger data, validators, migration or production outputs.
## Decision 139 — zero documented deaths requires a bounded evidence snapshot (approved under standing maintainer instruction, 21 December 2026)

Approved that D=0 is a substantive, scoped and time-bounded finding, never a default inferred from an empty register, missing file, failed import or absence of currently recorded rows. A zero snapshot must identify its scope, cutoff/as-of time, governing definition and version, evidence sources and source versions reviewed, search/review coverage, inclusion/exclusion rules, unresolved limitations and responsible assessment provenance. It must show that the defined review was completed and that no qualifying documented-death units were found within that boundary. Incomplete source coverage, unavailable sources, unresolved candidate deaths, unknown scope or incomplete review prevent a definitive D=0; preserve the result as incomplete, unknown or provisional as appropriate. A zero snapshot is reproducible and supersedable, not a claim that no deaths occurred outside its scope or evidence boundary. It does not imply A=0 or P=0; those require their own independent, valid checkpoint evidence. Specification/fixture work only; no canonical data or production changes are authorized.
## Decision 140 — public minimum P is an immutable dated checkpoint (approved under standing maintainer instruction, 21 December 2026)

Approved that P is a dated public reporting checkpoint, not a value derived from D or A. Each checkpoint preserves the exact published minimum, as-of time, publication time/reference, definition and scope, evidence basis, and composition/attribution only to the degree actually known at that checkpoint. Unknown composition remains unknown; later evidence must not be retroactively inserted into an earlier checkpoint. Corrections, additions, withdrawals and reattributions are represented as explicit, append-only transitions from a prior checkpoint, with reason, evidence, quantities and component-level effects. Reattribution may produce a zero net total change while materially changing components; both sides must remain visible. No transition silently overwrites history, and no arithmetic from D/A alone may manufacture P. Injury counts are outside scope and must not enter P. Specification/fixture work only; no public output or production checkpoint is changed.
## Decision 141 — signed transition quantities and checkpoint arithmetic (approved under standing maintainer instruction, 21 December 2026)

Approved one explicit signed-integer convention for public-minimum transitions: positive quantities add to P; negative quantities withdraw from P; zero is permitted only for a component movement that is genuinely non-additive to the total or for a transition whose total effect is explicitly zero. Each transition records predecessor P, signed total delta and successor P, with the invariant `successor_P = predecessor_P + total_delta` and `successor_P >= 0`. When component composition is complete and known, component signed deltas must sum exactly to the total signed delta. When composition is partial or unknown, known component movements remain explicit and the unallocated/unknown component effect remains unknown; the transition must not claim full component reconciliation. Reattribution records offsetting component movements and zero total delta where applicable. Use integer quantities only; reject fractional, malformed, contradictory or overflowed arithmetic. No transition may silently infer quantities from D/A or alter a historical checkpoint. Specification/fixture work only; no public output or production checkpoint is changed.
## Decision 142 — transition identity, ordering and idempotent application (approved under standing maintainer instruction, 21 December 2026)

Approved that every P transition has a globally unique immutable transition ID and an idempotency key scoped to its publication series and predecessor checkpoint. Replaying the same request/key with identical canonical content returns the original recorded result and must not apply the transition twice; reuse of the same key with different content is a conflict and is rejected. Each transition identifies exactly one predecessor and one successor within one checkpoint series. Transitions must be applied in a valid predecessor-to-successor order; stale predecessor references, missing predecessors, duplicate applications and concurrent competing successors are rejected or held for explicit reconciliation, never silently resolved by last-write-wins. A corrected transition is a new transition with explicit supersession/correction lineage, not mutation or reuse of the prior ID/key. Independent publication series may have separate branches only when their scope and series identity are explicit; they must not be combined as one linear history without an explicit reconciliation decision. This governs history integrity, not public release authorization.

## Decision 143 — checkpoint publication and release controls (approved under standing maintainer instruction, 21 December 2026)

Approved that internal checkpoint validity and public publication are separate states. A checkpoint may be internally complete/valid without being authorized or published. Public release requires an explicit, attributable authorization bound to the exact checkpoint/version and release action. A release record must identify the publication series, exact checkpoint/version, artifact identity and release time; a preview, draft, test or staging artifact must never be represented as a public release. A failed or interrupted publication must leave the prior public release intact and must not create a partially visible successor. Corrections and retractions are explicit, authorized, append-only release events linked to the affected release and successor/corrective state; prior release history is retained. Publication is blocked if required evidence, validation, authorization or ledger-integrity gates fail. This decision specifies controls only; it does not authorize any current public release, change canonical data or define the final authorization/signature/channel implementation.


## Decision 144 — atomic publication transaction and recovery (approved under standing maintainer instruction, 21 December 2026)

Approved that publication is executed as a controlled transaction with a distinct prepared state and a single externally visible commit point. Preparation, validation, authorization verification and artifact staging MUST occur without changing the currently published pointer or public release state. The new release becomes current only after the complete artifact and release record are durably committed and all required gates pass. A failure before commit leaves the prior release current; a failure after commit MUST be resolved by reading the durable committed state, not by blindly repeating or reversing the operation. Retries MUST be idempotent and bound to the same release attempt, checkpoint, artifact identity and authorization. Recovery MUST distinguish not-started, prepared, committed and failed/aborted attempts; ambiguous outcomes are quarantined for reconciliation and MUST NOT be guessed. A compensating correction or retraction is a new authorized append-only event, not deletion or mutation of a committed release. This decision defines transaction invariants, not a specific database, hosting provider, deployment mechanism or transaction protocol.


## Decision 145 — authorization validity, revocation and audit (approved under standing maintainer instruction, 21 December 2026)

Approved that publication authorization is evaluated against the exact release action, publication series, checkpoint/version and artifact identity, under the authorization policy in force at the commit point. The system must retain an auditable verification record identifying the authorizing actor or authority, applicable policy/version, grant or authorization reference, verification time and outcome, without exposing secrets. Authorization that is absent, expired, revoked, out of scope or unverifiable before commit blocks publication. A later revocation or policy change does not rewrite the historical fact that a release was authorized under the recorded policy at its commit time; it may trigger a separately authorized review, correction or retraction. No permission may be inferred from role names, prior approvals, operational access or authorization for another artifact/action. This decision does not prescribe a specific identity provider, role hierarchy, quorum or separation-of-duties rule.


## Decision 146 — canonical P-transition quantity and identity contract (approved under standing maintainer instruction, 21 December 2026)

Approved the `ptrans_` transition ID namespace and `signed_total_delta` quantity field. Positive adds to P, negative withdraws, zero leaves the total unchanged and may encode reattribution only with evidenced offsetting component deltas. Each transition is bound to one publication series, predecessor and successor; idempotency key scope is series plus predecessor. Identical replay is idempotent; changed content under the same key is rejected. A predecessor has at most one accepted successor in a series. The successor total equals predecessor total plus signed delta and cannot be negative. Complete known component deltas sum to the total; partial/unknown composition preserves an explicit unknown/unallocated residual. Corrections append a new transition and lineage. Transition records do not themselves authorize publication; Decisions 143–145 remain controlling for release authorization, atomic commit and recovery. The earlier non-negative `quantity` field and `ptr_` matrix shorthand are superseded. No public P or release changes.


## Decision 147 — append-only publication-attempt and authorization-verification record (approved under standing maintainer instruction, 21 December 2026)

Approved a separate append-only `publication_attempt` event record, with unique `pubatt_` event IDs, stable attempt identity, publication series, exact checkpoint/transition, artifact identity/digest, state and sequence/previous-event linkage. Prepared, committed, failed, aborted and ambiguous states are explicit; not-started is absence of a prepared event. Every state change appends an event. Authorization verification is bound to the exact action, series, checkpoint and artifact, and records actor/authority, policy version, grant reference, verification time and outcome without secrets. Missing, denied, expired, revoked, out-of-scope or unverifiable authorization blocks commit. Commit records durable release identity/time; failed pre-commit attempts do not change the current release. Ambiguous outcomes are quarantined and resolved by reading durable state. Corrections/retractions are new authorized append-only events. Identity provider, role hierarchy, quorum, separation of duties and concrete storage/deployment protocol remain open. No release is performed.


## Decision 148 — count partition and allocation component cardinality (approved under standing maintainer instruction, 21 December 2026)

Approved tranche-2 §§10.1–10.4 as the normative partition/allocation model. Count partition (`part_`) represents the incident's mutually exclusive fatality units and indivisible cohorts against one D snapshot. Units contribute one; cohorts contribute their evidenced positive quantity. Non-overlap must be evidenced, never inferred from different IDs. Confirmed complete partition total equals D; incomplete partition is a supported subset no greater than D, with only a derived unrepresented remainder. Components appear at most once in the current partition; history is immutable. Units/cohorts carry their introduction partition. Scope decisions bind to one partition and matching D snapshot. Allocations use one non-empty typed `component_refs` array, not separate unit/cohort arrays; each component is assigned once, in full, and allocation quantity equals its component total. Complete allocation requires confirmed complete partition and exact D coverage; incomplete coverage leaves whole components/remainder unallocated. A is accepted allocation quantities only. D=0 requires the evidenced zero-D snapshot, empty confirmed complete partition and empty complete allocation list; A=0 follows only from that adjudicated decision. No zero allocation, synthetic remainder or cohort split by arithmetic. Specification/fixture work only; no canonical data or production action.


## Decision 149 — external artifact references in tranche-three records (approved under standing maintainer instruction, 21 December 2026)

Approved application of Decision 130 to tranche-three artifact references. Public-correction publication evidence; migration report/fixture/validator/reconciliation/mismatch artifacts; reviewer sign-off; dry-run fixture/output/report/validator/rollback artifacts use `evidence_locator` objects, never bare strings or ledger typed references. Internal v2 record references remain IDs/typed refs. Locator digest establishes byte identity only, not authenticity or correctness. No new locator kinds and no migration/release authority.


## Decision 151 — freeze semantic validation error-code catalogue v1.0 (approved under standing maintainer instruction, 21 December 2026)

Approved the 70 proposed error codes, conditions, stages and severities as catalogue version `1.0.0`. Code meanings/severities cannot be repurposed; new conditions require new codes and a versioned catalogue update; retired codes are never reused. Fixtures/results identify the exact catalogue version. PASS requires all required checks for the declared gate to execute and pass; BLOCKED, NOT_RUN, FAIL and PASS remain distinct. This is design approval only; no validator or test execution is implied.


## Decision 152 — explicit legacy raw-value presence and preservation (approved under standing maintainer instruction, 21 December 2026)

Approved explicit raw-value states `present`, `explicit_null` and `absent`. Present values retain parsed JSON type/value including empty values; explicit null is JSON null; absent carries no value payload. These states are not interchangeable. Every capture is bound to exact source commit/snapshot, file, record and field path. Immutable source bytes remain authoritative for exact token spelling; optional raw-token SHA-256 hashes exact source token bytes, not reserialized data. Revision annotations and legacy mappings use this wrapper for all captured raw values. No default null, normalization or mapping overwrites source evidence.


## Decision 153 — implementation of previously approved migration Decision 50

This is not a re-approval request. It carries the user's approved Decision 50 into the field-level `legacy_mapping` contract: exact source/target traceability; validated paths against pinned schemas; one-to-many only with per-destination justification, transformation, evidence and approval; many-to-one only with independently reviewed reconciliation; ambiguous collisions rejected; transformations separate/testable; unmapped values preserved as exceptions; no mapping may alter identity, D, A, P or scope. Exact path grammar and transformation DSL remain open.


## Decision 154 — implementation of previously approved migration Decisions 51 and 52

This is not a re-approval request. It carries forward Decision 51's reassessment dispositions (`affirmed`, `revised`, `withdrawn`, `unresolved`, `superseded`), prior-assessment preservation, explicit reason/evidence/actor/lineage, and separation from source status, scope and D/A/P. It also carries forward Decision 52's pinned, reproducible A certification: exact versioned scope-decision and count-partition inputs; only valid/current/approved decisions with confirmed partitions; A as accepted allocations only; excluded/pending visible but excluded; duplicate detection; record IDs/quantities/unresolved items; calculation version/input/result digests; independent reproduction from pinned inputs; invalidation on basis changes; and separation from P.


## Decision 155 — explicit scope-decision approval state (approved under standing maintainer instruction, 21 December 2026)

Approved that scope decisions carry explicit `approval_status` (`approved`/`not_approved`), `approved_at`, `approved_by` and an approval reference. Adjudicated status alone does not authorize inclusion in certified A. Only adjudicated, explicitly approved decisions bound to confirmed partitions are eligible. Pending decisions cannot be approved for A certification; later basis changes invalidate prior certification. Approval authority is not inferred from role or authorship.


## Decision 156 — JSON Pointer path grammar (approved under standing maintainer instruction, 21 December 2026)

Approved RFC 6901 JSON Pointer string paths for legacy source and target field paths. Require a non-empty `/`-prefixed field pointer; only `~0` and `~1` escapes; no URI-fragment encoding, dotted paths, wildcards, implicit array traversal or `-` append token. Array indices are exact non-negative decimal indices without leading zeroes except `0`. Paths must resolve against exact pinned source/target schema and record. Transformation DSL remains separate/open.


## Decision 157 — issue-event and vocabulary registry contracts (approved under standing maintainer instruction, 21 December 2026)

Approved the field-level contract for `issue_event`, `vocabulary_entry` and `vocabulary_release_manifest`. Issue events use the five event kinds `opened`, `triaged`, `evidence_added`, `resolved`, `reopened`, each with a strict payload shape; per-issue event history is contiguous, predecessor-linked, append-only and replayable. Event kinds resolve to active entries in the exact pinned vocabulary release. Vocabulary entries are immutable; revisions use new IDs and supersession; codes remain unique/reserved within a vocabulary/release. A release manifest pins exact entry IDs by vocabulary name and is immutable after freeze. A null manifest hash denotes draft only; a frozen release requires a verified SHA-256 digest under the separately specified canonicalization rule. Fourteen synthetic fixtures are aligned and remain NOT_RUN; two additional cases cover duplicate codes and frozen-release digest blocking. This is specification approval, not production implementation or release.


## Decision 158 — canonical JSON digest profile

Approved the versioned structured-JSON digest profile `RFC8785-JCS-SHA256-v1`. Structured v2 JSON artifacts covered by this profile MUST be canonicalized according to RFC 8785 (JSON Canonicalization Scheme), encoded as UTF-8, and hashed with SHA-256. The profile identifier MUST be recorded with each digest or pinned by the enclosing immutable schema/release manifest; implementations MUST NOT silently substitute a different canonicalizer or hash algorithm.

The digest preimage MUST use domain separation: the UTF-8 profile/domain prefix `P1V2:<record_type>:RFC8785-JCS-SHA256-v1:\n` followed by the canonicalized JSON bytes. A record's own digest-bearing property is excluded from its preimage (`event_hash`, `content_hash`, or `result_digest`, as applicable); all other fields, including explicit nulls, remain part of the canonicalized object. Absent properties remain absent. Duplicate object member names MUST be rejected by strict parsing before canonicalization. Where integer semantics are required, values outside the interoperable safe-integer range MUST be rejected rather than rounded. RFC 8785 does not authorize Unicode normalization; strings are preserved as supplied.

This profile applies to structured JSON records, manifests and reports only. Hashes of retained source files or original source tokens continue to cover their exact original bytes and MUST NOT be replaced by canonicalized/re-serialized hashes. Hashing proves byte identity under the declared profile, not authenticity, authorization, truth or correctness. Signature algorithms, key custody, signing identities and external attestations remain separate.


## Decision 159 — bind digest-profile identity in schema records

Approved explicit digest-profile identity on each digest-bearing structured artifact. `issue_event.event_hash_profile` and `vocabulary_release_manifest.content_hash_profile` MUST identify `RFC8785-JCS-SHA256-v1`; `validation_run_report.result_digest_profile` MUST identify the same profile. The profile identifier is present even when a draft fixture or report has a null digest, so the intended digest contract is unambiguous before persistence/finalization. A non-null digest with a missing or different profile is invalid. Exact-source-byte hashes remain separately identified by their existing byte-scope and algorithm fields and are not relabelled as canonical JSON digests.
