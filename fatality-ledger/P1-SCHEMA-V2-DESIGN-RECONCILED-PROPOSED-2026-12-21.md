# P1 fatality ledger v2 — reconciled schema and sidecar design proposal

**Status:** Reconciled technical proposal for maintainer review; not an approved schema and not implementation.  
**Prepared:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Related proposal retained unchanged:** `P1-SCHEMA-V2-DESIGN-2026-12-21.md`  
**Governing contract:** `P1-V2-MIGRATION-CONTRACT-PROPOSED-2026-12-21.md`  
**Decision log:** `P1-V2-MIGRATION-DECISION-LOG-2026-12-21.md`

This document reconciles the earlier schema proposal with the completed P1 read-only audits and the six maintainer-approved migration-contract decisions. It supersedes the earlier schema proposal **for technical review only**. The earlier file is retained unchanged as provenance. This document does not amend the original P1 decision record or approve its proposed addendum.

No canonical data, schema, validator, export, dashboard, chronology, Ladder or Black Square file is changed by this proposal.

## 1. Governing design invariants

The v2 design must preserve three independent measures:

- **D — documented deaths:** evidence-ledger tolls and their source/revision history.
- **A — accepted contribution:** the quantity currently accepted under explicit civilian/non-combatant scope adjudication.
- **P — public minimum:** the quantity actually published at a dated historical checkpoint.

D is not automatically A. A is not P. P is not recalculated from current A. Differences such as D−A, A−P or D−P are diagnostic arithmetic, never case lists or allocation instructions.

The approved architecture has three logical layers:

1. **Evidence ledger:** incident identity, sources, D, event facts and immutable revision provenance.
2. **Current adjudication:** explicit accepted, excluded and pending quantities; A is derived only from current adjudications.
3. **Publication history:** append-only records of actual P checkpoints, supported incident attribution, aggregate carry-forward, reconciliation limits and later public corrections.

A current adjudication cannot establish that a death appeared in an earlier P checkpoint. An aggregate checkpoint cannot be decomposed into incident contributions without evidence. Unknown, pending, indeterminate and unreconciled states must not be converted into zero or certainty.

## 2. Reconciliation of the earlier design proposal

The earlier `P1-SCHEMA-V2-DESIGN-2026-12-21.md` contains useful architectural ideas but several factual statements are superseded by the completed P1 audit. The corrected position is:

| Earlier proposal statement | Reconciled position | Required treatment |
|---|---|---|
| “Nine existing partial-inclusion incidents / 19 deaths” | Nine candidates, D=53; eight genuinely partial and one fully included; P portions total 39 and remainder outside P totals 14 | Preserve the old 9/19 statement only as legacy provenance; use the reviewed crosswalk and its distinct evidence boundaries |
| 318 “implicit legacy revisions” | The 318-row status register is 249 initial-record rows plus 69 non-initial implicit revision rows | Map the 69 non-initial rows separately; account for 249 initial rows; do not call all 318 implicit revisions |
| Nine event-date revisions treated as part of the implicit map | Nine pre-existing `revision_type=event_date` revisions were separately source-audited | Cross-reference them separately; do not fold them into the 69 |
| 37 exclusions / 24 unexplained null effective dates | The 61 null-effective-date rows classify as 36 exclusions, 12 interim/superseded toll revisions, 2 downward corrections, 2 P-membership indeterminacies, 1 zero-count placeholder and 8 event-date corrections | Use the row-level 61-case inventory; classifications do not authorize field updates |
| Pinned D=658/P=608 described as the working current baseline | D=658/P=608 is the pinned export snapshot; current main later reached D=659/P=609 through the separate Berislav addition | Every report and fixture must identify its exact source pin and checkpoint; never blend snapshots |
| “A cannot exceed 657” | No certified v2 A has been computed; the legacy A label is not accepted as a v2 result | Delete the bound; calculate A only after explicit adjudication under approved rules |
| Seven migration reports | The approved contract requires ten reports and the minimum dry-run fixtures | Ten-report contract controls |
| `injury_date` in timing cohorts | The register's scope does not track injuries | Do not add an injury-tracking field; retain only death and register/publication timing relevant to a documented fatality |

The earlier design's seven-report sequence, outdated arithmetic and outdated revision/null classifications must not be used as migration instructions. The migration contract and this reconciled proposal control future review.

## 3. Source snapshots and historical totals

These are separate snapshots, not competing versions of one source:

| Snapshot | Source pin | D | P | Meaning |
|---|---|---:|---:|---|
| Pinned export used for the nine-candidate crosswalk | `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619` | 658 | 608 | Pinned export snapshot |
| Later current-main checkpoint through Dec. 20 | current-main change includes separate Berislav addition; reported commit `ab8957e728f6972a70b3827cf72414e149dcdbbe` | 659 | 609 | Later checkpoint; not a rewrite of the pinned export |

A is **not certified** for either snapshot. The legacy export's A label must be retained as provenance only and must not populate a v2 adjudicated total.

All migration reports must state the exact source commit, blob IDs, export artifact and D/A/P baseline. Before any future migration, maintainers must reverify that the recorded source pins are still the intended pins.

## 4. Corrected P1 evidence constraints

### 4.1 Nine partial-inclusion candidates

The reviewed crosswalk and the 421→609 carry-forward audit establish:

- Nine original export candidates; D=53 across the nine.
- Eight genuinely partial incidents and one fully included incident: Nova Vodolaha.
- P-included portions sum to 39; 14 documented deaths remain outside P through the P=609 checkpoint.
- The 39/14 totals aggregate incident-level findings at different last-defensible boundaries: P=421 for eight records and P=427 for the Oct. 22 Zaporizhia missile strike. They are **not** a single common-date P checkpoint subtotal.
- Nova Vodolaha is fully included: five deaths are in the 141 baseline and the sixth enters at 142→143.
- The three previously labelled unreconciled remainder cases (Izium public-health institution, Dnipro Nov. 3 morning strike and Chornomorsk market) are explicitly excluded at the audited boundary.
- None of the nine candidate IDs appears in an additive 421→609 transition.

The bridge contains 91 transition rows: 88 additive transitions sum exactly +188; the withdrawn 495→499 +4 row and overlapping 525→537 +12 / 525→557 +32 summary rows are non-additive. The unmatched additive +1 at 517→518 is separately described as a Dec. 7 Sloviansk death, not one of the nine candidates.

These findings constrain P history only. They do not certify A, and they do not authorize canonical scope adjudications.

### 4.2 Historical P indeterminacies and separate attribution exception

Preserve exactly two historical P-membership indeterminacies:

1. Kyiv morning fatality, Oct. 8: death and separation from the three Solomiansky shop victims are established; membership in the rounded Oct. 11 selected-incident subtotal is not.
2. Bilenke fatality, Nov. 12: death is established; victim-level contribution to the 288→292 public increment cannot be established.

Neither is confirmed included or excluded. Their null legacy `ledger_effective_at` values remain null unless a later, separately evidenced decision authorizes a change.

The Kyiv Sviatoshynsky Dec. 2 record is a **separate incident-attribution exception**: the death is confirmed, but the source trail does not establish attribution to that specific incident. It is not a third P-membership indeterminacy. Preserve its current disposition; do not transfer, subtract or reassign the death during migration.

### 4.3 Other bounded findings

- Izium Dec. 5 Lancet death: D=1; current scope remains pending; no accepted contribution while unresolved; current P1 decision-record disposition is P=0. Represent as pending, not as a resolved exclusion.
- The 249 initial-record source reviews are complete at the row level: 248 without an unresolved incident-attribution flag; one Sviatoshynsky attribution exception. This is not an exhaustive re-authentication of every source document and does not certify A.
- The post-P1 Zaporizhia Dec. 2 description issue is an editorial correction candidate only. Preserve the five deaths at the Dniprovsky residential building and one separate Oleksandrivsky death in any later editorial review; do not edit canonical prose as part of schema design.
- Historical aggregate and partially reconciled P checkpoints remain aggregate/partially reconciled where incident-level membership is not supported. The 421→609 arithmetic bridge does not make every earlier checkpoint fully incident-mapped.

## 5. Proposed logical data model

Exact filenames, JSON property names, requiredness, identifiers, enum spellings and schema versions remain subject to a separate schema approval. The following is a concrete design proposal, not an implementation instruction.

### 5.1 Evidence ledger — existing incident record

Retain the existing incident record as the evidence anchor:

- immutable `incident_id`;
- existing `documented_deaths` as D;
- existing `incident_date` as the event/attack date;
- existing source IDs, source URLs/references and source metadata;
- original revision objects and legacy values, including `ledger_effective_at`;
- existing descriptions and attribution/uncertainty notes.

Do not rename or reinterpret existing fields during the first migration. Additive v2 metadata must not erase the original record.

### 5.2 Current scope adjudication

**Proposed incident projection:**

`scope_adjudication` contains the current decision reference and a readable current allocation projection. The projection should identify:

- `status`: `not_assessed`, `pending`, or `adjudicated`; `not_assessed` is a projection-only state and means no authoritative decision record exists;
- `current_decision_id`: stable identifier, null when no decision exists;
- `decided_at`: timestamp of the referenced decision, null when no decision exists; this is not limited to completed adjudications;
- `allocation_coverage`: `complete` or `incomplete` only when a decision exists; otherwise null;
- `allocations`: the readable allocation projection; it is empty when `status` is `not_assessed`, and reflects the authoritative decision's allocations when a decision exists;
- `unallocated_quantity`: derived remainder only when coverage is incomplete; never a disposition and never counted in A.

The authoritative `scope_decisions.jsonl` record has status `pending` or `adjudicated`; `not_assessed` is never serialized as a decision. The projection may therefore have no allocations only in the `not_assessed` state. Exact minimum allocation cardinality and edge-case constraints for authoritative decisions remain part of the field-level JSON Schema work.

Each allocation disposition is one of:
- `accepted` — contributes to current A;
- `excluded` — documented in D but outside A;
- `pending` — unresolved and contributes neither to A nor P.

Allocation quantities are positive integers. An allocation may refer to stable fatality-unit IDs only when person-level identity is supported. Otherwise it is a count-based cohort with an explicit basis. Never manufacture individual identities.

For complete coverage, accepted + excluded + pending quantities must equal D exactly. For incomplete coverage, allocated quantities must not exceed D; the remaining quantity is exposed as `unallocated_quantity` and the adjudication is explicitly marked incomplete. The unallocated remainder is not a disposition: it is neither accepted, excluded nor pending, and must never be silently assigned to any of those categories. A is the sum of accepted quantities in the current valid adjudications only. Pending, excluded and unallocated quantities do not contribute to A. Validators must enforce these distinctions and the arithmetic.

**Decision history (approved design choice 1):** each adjudication version has a stable decision ID, decision timestamp, rationale, evidence references and optional `supersedes_decision_id`. The authoritative history is an append-only JSONL sidecar, proposed path `fatality-ledger/scope_decisions.jsonl`. Each incident carries `current_decision_id` plus the readable current allocation projection in `scope_adjudication`; that projection is a cache/view of the referenced authoritative decision, not a second authority. A decision is never edited in place: a changed adjudication appends a new decision and points to the prior decision it supersedes. Validators must check unique decision IDs, valid incident references, supersedes-chain integrity, and exact agreement between the incident's current pointer/projection and the latest applicable decision. This is a design approval only; the production sidecar, incident fields and validators remain unimplemented pending the remaining schema and implementation gates.

Do not infer civilian/non-combatant status from age, occupation, silence, location or incident category. The scope rule and evidence must support the decision.

### 5.3 Historical public-minimum record

The proposed append-only checkpoint record (candidate path: `fatality-ledger/public-minimum/checkpoints.jsonl`) represents what was actually published, not current A. **Approved design choice 3:** keep the checkpoint's published total and provenance distinct from its composition. The checkpoint record preserves the actual displayed P, publication date/time, publication evidence and documented aggregate carry-forward. Its composition records incident-level contributions only where supported, alongside any aggregate/unallocated or otherwise unreconciled component. The exact published total remains authoritative as the historical publication fact even when its full incident-level composition cannot be reconstructed.

Each checkpoint should carry:

- stable `checkpoint_id`;
- `published_at` at the precision actually supported by the publication evidence: preserve date-only or unknown precision as such, and include a timezone offset only when the source supports it; never manufacture an exact instant or timezone;
- `as_of_date` where known;
- `displayed_total` (the actual P value published);
- contemporaneous method/version reference;
- publication evidence (URL, commit, archived artifact or equivalent);
- explicit opening carry-forward only where documented, with provenance;
- incident-level contribution entries only where supported by evidence;
- aggregate/unallocated component information where the displayed total cannot be fully attributed;
- reconciliation status and explanation.

Recommended reconciliation states: `reconciled`, `partially_reconciled`, `legacy_unallocated`. Do not use a fabricated zero carry-forward where the opening composition is unknown. A reconciled checkpoint must satisfy its documented arithmetic. A partially reconciled checkpoint preserves the actual displayed total and identifies the known and aggregate/unallocated components without invented incident membership. The checkpoint total and its composition are separate facts: incomplete composition does not erase or alter the total actually published.

**Contribution semantics require a distinction between a checkpoint total and an incident assessment.** A contribution quantity is the evidenced quantity actually included in P. A confirmed exclusion is not an included contribution. A partial incident may have an included quantity and a separately evidenced excluded remainder. An indeterminate membership must remain indeterminate, not be encoded as an included quantity of zero. An unreconciled amount is not synonymous with an exclusion.

For the nine candidates, preserve their incident-specific P evidence boundaries (421 or 427) and the bridge finding that none appears in additive 421→609 transitions. Do not create a fictitious common P=421 or P=609 subtotal of 39 for those records.

### 5.4 Later reassessments and public corrections

A later finding must be represented as a new append-only reassessment event linked to the affected incident, decision or checkpoint/contribution, as applicable. It records:

- stable reassessment ID and recorded timestamp;
- affected record reference and prior state;
- new finding, evidence and rationale;
- the resulting reassessment disposition and any new scope decision reference, where applicable;
- an optional reference to a separate public-correction record, if one is issued.

A reassessment record does not contain the public correction's corrected figure or publication details. A public correction is a distinct append-only record type that links to the original P checkpoint, records the correction rationale and evidence, and identifies the corrected publication/figure. Never overwrite the original checkpoint. A reassessment may motivate a public correction but does not itself alter P. Exact fields and link cardinalities remain subject to schema specification.

### 5.5 Timing fields

All v2 timing assertions belong in the separate timing sidecar, not as newly embedded timing fields on incident records. Each assertion identifies its subject (incident, fatality unit, count cohort, source, claim, scope decision or P checkpoint, as applicable) and its temporal role. Keep distinct, where evidenced and relevant:

- event/incident time or date;
- death time or date;
- source-publication time;
- retrieval time;
- ledger-recording time;
- accepted-contribution effective time, where applicable;
- P publication-checkpoint time.

Preserve source precision and original wording; date-only values remain date-only, and unknown values/timezones remain unknown. Use an explicit timezone offset only where supported. Existing v1 `incident_date` and `ledger_effective_at` remain unchanged during migration preparation; do not silently map or reinterpret them. P membership is represented by checkpoint/contribution records and must never be inferred from a timing assertion. Do not add an injury-tracking field.

**Zimin fixture:** preserve event date 6 October, death date 16 November, first report 17 November and legacy ledger date 18 November, subject to the source/audit record. Do not create a new incident for the delayed death. The precise mapping of the old 18 November value remains subject to row-level verification.

## 6. Revision history

Preserve each original revision object, ID, ordering, timestamp, old/new values, reason, source references and legacy `revision_type`. Normalized revision semantics are additive metadata and must not replace legacy values.

Correct inventory counts:

- The P1 status register has 318 rows: 249 initial-record rows plus 69 non-initial implicit revision rows.
- The nine pre-existing `revision_type=event_date` revisions were separately source-audited; they are not part of the 69 non-initial rows.
- The proposed 318-row semantic map remains `PROPOSED_NOT_APPROVED`; source review does not itself approve normalized revision kinds.
- The 61 null-effective-date review is a separate inventory, not a revision-kind map.

The 61 null-effective-date classifications are:

| Classification | Rows |
|---|---:|
| Established historical exclusions | 36 |
| Interim/superseded toll revisions | 12 |
| Downward corrections | 2 |
| Historical P-membership indeterminacies | 2 |
| Zero-count placeholder | 1 |
| Event-date corrections (eight of the nine typed corrections) | 8 |
| **Total** | **61** |

The ninth typed event-date correction is Kamianske; its existing `ledger_effective_at=2026-12-15` remains unchanged. All nine typed event-date revisions are source-supported date corrections, not death-count changes or P additions.

These classifications are audit findings, not automatic field updates. In particular, a null effective date does not prove exclusion and must not be populated from event date, report date, revision date or a neighbouring checkpoint.

## 7. Validator model — proposed requirements

Validator implementation is not authorized by this design. The eventual suite should cover:

### Structural checks
- Versioned validation for incident records, adjudication records and publication sidecars.
- Unique stable IDs for decisions, allocations, timing cohorts, checkpoints, reassessments and revisions.
- Every incident/source reference resolves.
- Valid date/time formats and an explicit timezone policy.
- Legacy fields and revision objects remain present and unchanged during the compatibility phase.

### Adjudication checks
- D equals the existing `documented_deaths`.
- Allocation quantities are positive integers and do not exceed D.
- Complete adjudications partition D exactly.
- Incomplete adjudications explicitly expose unallocated quantity and cannot silently count it as accepted.
- A equals the sum of accepted quantities in current adjudications only.
- Pending, excluded and unallocated quantities do not contribute to A.
- Reassessment history is linked and prior decisions remain preserved.

### Historical-P checks
- Checkpoint references resolve and displayed totals remain the recorded historical P.
- Only evidenced included quantities contribute to checkpoint composition.
- Confirmed exclusions, indeterminacies and unreconciled aggregates remain distinct.
- Fully reconciled composition matches the displayed total, including documented carry-forward.
- Partially reconciled/unallocated checkpoints retain actual displayed totals and explicit composition limits.
- Reassessment/correction events never mutate the original checkpoint.
- Historical P is never recalculated from current A, D−P arithmetic, event dates or current incident records.

### Compatibility/release checks
- Existing v1 records and consumers remain supported through a separately approved transition.
- Existing public paths and CSV/JSON consumers remain unchanged until release approval.
- Ladder inputs and validators remain compatible until a separately approved release pin.
- No dashboard, chronology, Ladder or Black Square regeneration occurs as part of schema design.

## 8. Mandatory migration preparation inherited from the approved contract

Before any canonical migration, all ten reports must be complete and reviewed:

1. Exact source commits, blobs, export and D/A/P baselines.
2. Incident-ID preservation; no omissions or duplicates.
3. Revision mapping: 69 non-initial implicit rows and 249 initial rows accounted for separately; nine typed event-date corrections cross-referenced.
4. Individual evidence-backed disposition of all 61 null-effective-date rows.
5. Nine-candidate partial-inclusion report: D=53, eight partial/one full, P=39/14 remainder, separate evidence boundaries and source lineage.
6. Historical P checkpoint inventory with actual displayed totals, publication evidence, carry-forward and reconciliation limits.
7. Indeterminacy/exception report: two P-membership indeterminacies, separate Sviatoshynsky attribution exception, Izium pending scope and all other unresolved cases.
8. Delayed-death timing report, including Zimin, with distinct event/death/report/ledger/A/P timing.
9. Independent before/after D, A and every P checkpoint arithmetic; explain every difference without balancing adjustments.
10. Compatibility report for existing public paths, v1 consumers, exports, Ladder inputs and validators.

Minimum dry-run fixtures must include partial and full inclusion; legacy A=53; both historical P indeterminacies; the Sviatoshynsky attribution exception; Izium pending scope; all nine event-date corrections including Kamianske; Zimin; a null date that is an established exclusion; a null date that remains indeterminate; an aggregate-only/partially reconciled checkpoint; and a public correction that leaves the original checkpoint untouched.

Every fixture must assert both the expected preserved state and the prohibited inference it is intended to catch. No canonical migration until all reports and fixtures are complete, reviewed and exceptions explicitly accounted for.

## 9. Approved schema decisions and remaining specification work

The first ten schema-design decisions are summarized below as the original design baseline. Subsequent approved decisions (11–32) are recorded in the sections that follow and in the schema decision log. This proposal therefore reflects 32 approved schema decisions in total; approval of those principles does **not** approve this exact schema or its implementation. The approved decisions establish policy and architecture; the field-level specification and implementation details remain to be completed and reviewed.

1. **Decision history storage — APPROVED (21 December 2026):** append-only `fatality-ledger/scope_decisions.jsonl` is authoritative; each incident stores a pointer to its current decision and a readable current allocation projection. The projection is not a competing authority. See the schema decision log.
2. **Incomplete allocation representation — APPROVED (21 December 2026):** complete coverage requires accepted + excluded + pending allocations to equal D. Incomplete coverage records only supported allocations and exposes the remainder as `unallocated_quantity`. Unallocated is not a disposition and is neither accepted, excluded nor pending; it never contributes to A. See the schema decision log.
3. **P checkpoint representation — APPROVED (21 December 2026):** preserve the actual published P total, publication date/time, evidence and documented aggregate carry-forward as checkpoint facts. Keep composition separate: record incident-level contributions only where supported and explicitly retain aggregate/unallocated or unreconciled components. An incomplete reconstruction must never alter the actual historical total or invent incident membership. See the schema decision log.
4. **P contribution granularity — APPROVED (21 December 2026):** record both (a) the incremental contribution attributable to an incident at a particular checkpoint and (b) its cumulative incident-level membership by that checkpoint. These are distinct, explicitly labelled measures linked to the checkpoint and supporting evidence. Never sum cumulative membership as though it were new additions; never infer an increment from a cumulative total unless the source evidence supports it. Preserve aggregate/unallocated components separately where incident-level attribution is unsupported. See the schema decision log.
5. **Reassessment and public correction — APPROVED (21 December 2026):** model reassessment and public correction as separate, linkable event types. A reassessment records an internal change to incident evidence, classification or accepted allocation and does not by itself alter a published P checkpoint. A public correction explicitly corrects a previously published figure, links to the original checkpoint and records the reason and change. A reassessment may motivate a correction, but no public checkpoint changes without an explicit correction event. See the schema decision log.
6. **Timing granularity — APPROVED (21 December 2026):** store timing cohorts in a separate sidecar rather than embedding them in incident records. Use ISO 8601 timestamps with explicit timezone offsets when a source supports that precision; preserve the source's original wording and precision; never invent a time when only a date is known. Distinguish event time, source-publication time and ledger-recording time. See the schema decision log.
7. **Revision normalization — APPROACH APPROVED; VOCABULARY PROVISIONAL PENDING CROSS-REFERENCE AUDIT (21 December 2026):** use a controlled candidate vocabulary: `count_increase`, `count_decrease`, `event_date_correction`, `source_correction`, `scope_reassessment`, `publication_correction`, `other_documented` and `unclassified`. Do not assign or finalize a category until each of the 69 non-initial implicit revision rows and all nine separately typed event-date corrections has been cross-referenced to its source record and supporting evidence. A category must describe the documented revision, not be inferred from a numerical change. Use `unclassified` and flag for review whenever the evidence does not support a category; do not force a mapping. The vocabulary remains provisional until the cross-reference audit is complete and reviewed. See the schema decision log.
8. **Schema versioning and compatibility — APPROVED (21 December 2026):** keep v1 operational and unchanged throughout migration preparation. Introduce v2 as an explicitly versioned schema with its own validators. Run v1 and v2 validation in parallel during migration and the agreed transition period. Give every migration a unique ID and record its exact source commit. Require reversible migration steps and a tested rollback path. Retire v1 validation only after independent D/A/P reconciliation and explicit approval. No silent reinterpretation of v1 fields or records is permitted. See the schema decision log.
9. **Identity policy — APPROVED (21 December 2026):** assign a fatality-unit ID only where an individual death is independently identifiable and supported by evidence. Represent reported groups or count-based populations with cohort IDs, never synthetic person IDs. A cohort may retain a known count without individual identities. Where some deaths are individually identified and others are not, represent supported individuals separately and retain the remainder as a cohort. Never split, merge or redistribute cohorts without documented evidence and an auditable reassessment. Keep source-reported counts distinct from independently verified individual identities. See the schema decision log.
10. **A calculation and certification — APPROVED (21 December 2026):** A is the sum of explicitly accepted quantities in valid current adjudications only. Excluded, pending and unallocated quantities do not contribute. An incomplete adjudication may contribute its explicitly accepted portion, but its incompleteness must remain visible and the total must not be represented as fully certified. Report the accepted total separately from its certification status. Label A certified only after all required adjudications, source reviews, arithmetic checks and validation gates have passed. See the schema decision log.

These approved decisions are not invitations to modify canonical data. The remaining field-level specification work is listed in the schema-completeness audit. No implementation is authorized by this proposal.



11. **Record envelope and identifier policy — APPROVED (21 December 2026):**

- Every v2 record carries explicit `schema_version` and `record_type` values, including records stored in separate JSONL sidecars.
- New v2 records use opaque, stable, type-prefixed UUID identifiers (for example, `sdec_` for scope decisions, `coh_` for count cohorts and `pchk_` for P checkpoints). The complete prefix registry and exact UUID encoding are part of the field-level specification.
- Existing incident IDs and source IDs are preserved exactly; they are not renumbered or regenerated.
- IDs are never derived from names, dates, row order, reported counts or inferred identity.
- Once referenced, a record ID remains stable. Corrections and reassessments create new records and preserve prior records rather than replacing them.
- Migration runs use the same opaque unique-ID principle; exact source commit and artifact hashes are recorded as separate provenance fields.

**Scope boundary:** This approves the record-envelope and identifier principles only. It does not approve exact JSON schemas, the complete prefix registry, production record creation, migration IDs or migration implementation. No canonical data, schema, validator, sidecar, migration, merge or publication is authorized.

## 10. Explicit non-actions

Until separate approvals are obtained:

- Do not edit canonical `incidents.json` or any revision object.
- Do not edit `incident.schema.json` or create production sidecars.
- Do not populate or reinterpret `ledger_effective_at`.
- Do not calculate or publish a certified v2 A.
- Do not rewrite historical P checkpoints or change D/A/P totals.
- Do not edit the original P1 decision record or merge its proposed addendum.
- Do not change the 249 source-review records, the 69 revision rows or the 61 null-date rows.
- Do not regenerate the dashboard, chronology, Ladder or Black Square.
- Do not move/delete existing public export paths or begin P3 physical reorganization.
- Do not merge PR #382 or PR #383 as a substitute for the separate approvals.

## 11. Approval path

This proposal is ready for technical review, not implementation. The next approvals remain separate:

1. Maintainer review/approval or amendment of the original P1 decision record and proposed addendum.
2. Maintainer approval of this exact reconciled schema/sidecar design.
3. Completion/review of all ten read-only reports and dry-run fixtures.
4. Separate approval of a reversible migration plan with an exact source pin.
5. Separate implementation PRs for schema, migration and validators.
6. Independent D, A and P reconciliation.
7. Explicit release approval before any public output is regenerated.

**The six approved migration-contract decisions govern this proposal. They do not authorize schema implementation, canonical migration, validator changes, PR merge or publication.**


## 12. Evidence and source-reference contract — APPROVED (21 December 2026)

- Every source is represented by a stable source ID. Existing source IDs are preserved exactly; they are not regenerated or renumbered.
- Preserve the original source URL and, where available, publisher, publication date, retrieval details, archived copy or snapshot reference, and other provenance needed to identify the version actually reviewed. Missing metadata remains unknown; it is not fabricated.
- Preserve source wording and source-reported quantities as source evidence. Keep them distinct from project-entered D, scope decisions, accepted allocations and P publication membership.
- Every scope decision and allocation must link to the evidence supporting it. Evidence references must identify the specific claim, quantity, identity, date or attribution they support, rather than merely attaching a general article without a stated relationship.
- Conflicting or inconsistent sources remain separately represented and attributable. The schema must not silently select one, average them, or manufacture consensus. Any adjudication of a conflict requires an explicit, reasoned decision with its supporting evidence references.
- A source reference establishes provenance, not automatic truth or acceptance. Source count, publisher reputation or repetition alone does not substitute for claim-level assessment.

**Scope boundary:** This approves evidence and source-reference principles only. It does not authorize source re-review, changes to existing source records, new production IDs, adjudication of conflicting evidence, schema implementation, migration, validators, merge or publication. Exact source-record fields, claim/evidence-link structure and validation rules remain field-level specification work.


## 13. Fatality-unit and count-cohort semantics — APPROVED (21 December 2026)

- Represent an individually identifiable death as a fatality unit only when the evidence independently supports that identity.
- Represent a source-reported group whose members are not individually established as a count cohort. Do not manufacture person-level IDs to fit a count into an individual-record model.
- Where a source supports some individual identities and a group remainder, represent the supported individuals separately and the remainder as a cohort, without overlap.
- Enforce non-overlap: the same death cannot be represented both by an individual fatality unit and within a count cohort.
- Splitting, merging or redistributing a cohort requires new supporting evidence and an explicit, append-only reassessment that preserves the prior cohort state and lineage.
- Keep source-reported group quantities distinct from counts of independently verified individual identities.

**Scope boundary:** This approves the identity/cohort principles only. Exact unit and cohort fields, identity evidence thresholds, overlap/lineage algorithms and validation rules remain field-level specification work. No production units, cohorts or IDs may be created or changed; no source re-review, schema implementation, migration, validators, merge or publication is authorized.


## 14. Scope-decision and allocation state machine — APPROVED (21 December 2026)

The following state combinations and invariants are approved at the policy level:

- `not_assessed`: no allocations; no adjudication is asserted.
- `pending`: unresolved adjudication may record any explicitly supported accepted, excluded and/or pending quantities. Coverage may be complete or incomplete; unresolved status must remain visible.
- `adjudicated`: an explicit, reasoned adjudication exists. Coverage may be complete or incomplete; an adjudicated incomplete record is not represented as fully resolved.
- Allocation quantities are positive integers. Do not create zero-quantity allocations. If no quantity has a given disposition, record no allocation for that disposition.
- Complete coverage requires accepted + excluded + pending quantities to equal D exactly.
- Incomplete coverage requires allocated quantities not to exceed D and exposes a positive `unallocated_quantity`, derived as D minus allocated quantities. The remainder is not a disposition and contributes neither to A nor to an exclusion.
- An incomplete adjudication may contribute its explicitly accepted quantity to A, but its incompleteness remains visible and cannot by itself support certification of A.
- A revised decision explicitly supersedes the prior decision. The history must not branch or cycle; no decision is silently replaced.
- The incident's current decision pointer and readable allocation projection must agree exactly with the authoritative append-only decision record.

**Scope boundary:** This approves the state-machine principles only. Exact JSON shapes, enum constraints, supersession selection algorithm, arithmetic implementation and validation rules remain field-level specification work. No production adjudication, allocation, canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 15. P checkpoint and contribution model — APPROVED (21 December 2026)

The following historical-publication principles are approved:

- A P checkpoint preserves the actual published public-minimum total, publication date/time at the precision available, and supporting publication evidence.
- Incident-level contributions are recorded only where evidence supports membership in that specific checkpoint.
- Record checkpoint-specific incremental contributions separately from cumulative incident-level membership. Cumulative membership is not an additive flow and must never be summed as new additions.
- Preserve aggregate, unallocated or unreconciled components separately whenever incident-level membership cannot be established. Do not invent incident attribution to force a complete composition.
- Withdrawals and public corrections are explicitly typed and evidenced; do not silently net them into additions or rewrite the original checkpoint.
- A checkpoint retains its actual published total even when its composition is only partially reconciled.
- Never infer historical P membership or contribution from D, A, event dates, arithmetic residuals or current incident status.

**Scope boundary:** This approves historical P representation principles only. Exact checkpoint, contribution, correction and aggregate-component fields; transition semantics; and validation rules remain field-level specification work. No historical checkpoint values or memberships are being changed or certified by this decision. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 16. P checkpoint transitions, withdrawals and corrections — APPROVED (21 December 2026)

The following publication-history rules are approved:

- Each published checkpoint is immutable. A later publication is represented by a new checkpoint, not by overwriting the earlier one.
- Additions and withdrawals are explicit, separately typed and evidenced transitions between identified checkpoints.
- A correction to a previously published P figure is a distinct, linked correction record. Preserve the original checkpoint and its originally published figure; record the correction and corrected publication separately.
- Each transition identifies its source checkpoint, resulting checkpoint and supporting evidence.
- An internal reassessment of incident evidence does not automatically change P. A public correction requires an explicit publication decision and its own evidence trail.
- If a transition or checkpoint bridge cannot be reconciled, preserve the actual published figures and flag the unresolved bridge. Do not force arithmetic agreement or manufacture missing components.

**Scope boundary:** This approves transition and correction principles only. Exact event types, fields, links, ordering, arithmetic and validation rules remain field-level specification work. No historical P checkpoint, transition, figure or membership is being changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 17. Publication evidence, provenance and checkpoint reproducibility — APPROVED (21 December 2026)

The following evidence and reproducibility principles are approved:

- Every P checkpoint links to the exact publication or archived evidence supporting the published figure.
- Preserve the original URL, publisher, publication timestamp and retrieval/archive details wherever available.
- Preserve the actual published wording and figure, not merely a normalized number extracted into the ledger.
- Missing, inaccessible or unavailable evidence and metadata remain explicit limitations. Never fabricate an archive, timestamp, publisher or source detail.
- A checkpoint should be reproducible from its preserved publication evidence and recorded composition to the extent the evidence permits.
- Where reproduction or composition is incomplete, label that limitation explicitly. A reconstructed composition does not silently become authoritative and must not replace the actual published checkpoint fact.

**Scope boundary:** This approves provenance and reproducibility principles only. Exact evidence fields, archive identifiers, snapshot/hash requirements, retrieval metadata and reproducibility tests remain field-level specification work. No historical P checkpoint or evidence record is being changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 18. Timing and chronology semantics — APPROVED (21 December 2026)

The following temporal principles are approved:

- Keep event time, source-publication time, retrieval time, ledger-recording time and P publication-checkpoint time as distinct temporal facts.
- Preserve source precision. Date-only evidence remains date-only; never manufacture a time or greater precision than the source supports.
- Store explicit timezone offsets where the source supports them. Do not silently convert an unknown or absent timezone into a presumed local or UTC time.
- Corrections to dates or times are auditable revisions that preserve the original value and its provenance.
- Conflicting timestamps remain separately attributable to their respective sources until an explicit, reasoned reconciliation is recorded. Do not average, silently select or manufacture consensus.
- Chronological ordering alone never establishes fatality identity, incident attribution, scope acceptance, or P checkpoint membership.

**Scope boundary:** This approves temporal semantics only. Exact fields, precision/offset representation, interval conventions, correction links and validation remain field-level specification work. No existing date/time, fatality attribution, adjudication or P membership is being changed. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 19. Revision, correction and supersession taxonomy — APPROVED (21 December 2026)

The maintainer approved these revision principles:

- Distinguish source corrections, event-date corrections, documented count increases, documented count decreases, scope reassessments and public-minimum publication corrections. These categories describe different facts and must not be collapsed into a generic revision label.
- Treat supersession as an explicit relationship between immutable records, not as a revision type that erases or replaces the earlier record.
- Preserve, for every change, the original value/state, revised value/state, reason, supporting evidence and ledger-recording time at the precision available. Preserve original legacy revision objects and provenance alongside any future v2 annotation.
- Use `unclassified` whenever available evidence does not support a specific normalized revision kind.
- Never infer a revision type merely from the numerical direction or size of a change. A count increase/decrease label requires evidence of what changed; a scope reassessment or publication correction is not a count revision by arithmetic alone.
- Keep the 69 non-initial implicit revision rows and the nine separately typed `revision_type=event_date` corrections unmapped until each is cross-referenced to its source record and evidence. The nine date corrections remain separate from the 69-row inventory.

**Scope boundary:** This approves taxonomy principles only. Exact annotation fields, final enum vocabulary, per-row mapping and validation remain open. The candidate vocabulary remains provisional pending the complete source crosswalk. No individual legacy row is reclassified; no source re-review, canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## 20. A calculation and certification state machine — APPROVED (21 December 2026)

The maintainer approved a finite distinction between calculation status and certification status:

- `not_calculated`: no current A total has been calculated.
- `provisional`: a numeric A exists, calculated only from explicitly accepted quantities in valid current adjudications, but certification requirements have not all passed.
- `blocked`: a numeric A exists, but identified unresolved issues prevent certification; blockers must be recorded and visible.
- `certified`: all defined certification gates have passed for a precisely identified, source-pinned dataset.

Certification requires:

- Every incident in the defined in-scope universe has a current, complete adjudication.
- No unresolved scope, identity or incident-attribution issue could change the accepted total.
- Required source reviews are complete and material evidence conflicts have documented dispositions.
- Allocation arithmetic and cross-record integrity checks pass.
- Independent D/A reconciliation is complete.
- The certification record identifies the dataset and exact source commit, review evidence, validation results, certification date and approving authority.

A numeric A may exist without certification. A successful structural validator alone cannot certify A. A subsequent material change requires a new certification assessment; certification is not silently inherited.

**Scope boundary:** This approves certification policy only. It does not recalculate A, certify the current register, define the exact certification record schema, change canonical data, implement validators, migrate data, merge or publish.


## 21. Scope-decision and allocation record contract — APPROVED (21 December 2026)

The maintainer approved the following field-level contract for the proposed append-only `fatality-ledger/scope_decisions.jsonl` authority.

**Scope-decision record**

- `schema_version`: required; explicit v2 schema version.
- `record_type`: required; `scope_decision`.
- `decision_id`: required, stable opaque `sdec_` UUID.
- `incident_id`: required; preserve the existing incident ID.
- `status`: `pending` or `adjudicated`. `not_assessed` is represented by the absence of a decision, not a fabricated decision record.
- `allocation_coverage`: `complete` or `incomplete`.
- `documented_deaths_at_decision`: D value assessed by this decision, with provenance to the corresponding evidence-ledger state/revision.
- `decided_at`: timestamp with explicit offset when supported; preserve source precision and uncertainty.
- `rationale`: required explanation.
- `evidence_refs`: claim-relevant supporting evidence references.
- `allocations`: array of explicit allocation records.
- `supersedes_decision_id`: optional reference to the prior decision explicitly superseded.

**Allocation record**

- `allocation_id`: required stable opaque `alloc_` UUID.
- `disposition`: `accepted`, `excluded` or `pending`.
- `quantity`: positive integer; zero allocations are prohibited.
- `basis`: explanation of the allocation.
- `evidence_refs`: supporting evidence references.
- Identity linkage uses fatality-unit IDs or a count-cohort ID only where independently supported. Never create synthetic identities or overlap individual units with cohort counts.

**Derived values and invariants**

- Complete coverage requires allocation quantities to sum exactly to the recorded D snapshot.
- Incomplete coverage prohibits allocated quantities exceeding D; `unallocated_quantity` is derived, not independently entered.
- A is calculated only from accepted quantities in valid current decisions.
- The incident's current decision pointer and readable projection must agree with the authoritative decision record.
- Supersession chains must be unique, acyclic and unbranched.
- The D snapshot must be traceable to the corresponding evidence-ledger state or revision. If provenance is unavailable, it remains explicitly unknown and must not be reconstructed by guesswork.

**Scope boundary:** This approves the proposed record contract only. It does not authorize production records, IDs, sidecars, validators, canonical data changes, implementation, migration, merge or publication. Any remaining JSON Schema syntax, serialization details and edge-case validation must be resolved in the complete specification before implementation.


## 22. Fatality-unit and count-cohort record contract — APPROVED (21 December 2026)

The maintainer approved the following record-level principles for the two fatality representation types referenced by scope allocations.

**Fatality-unit record**

- Represents one individual death only where the evidence independently supports that individual fatality.
- Carries the required v2 record envelope (`schema_version`, `record_type`) and a stable opaque, type-prefixed UUID identifier (`funit_`).
- Links to the existing incident ID and claim-relevant evidence references.
- A person's name or other publicly identifying personal detail is not a prerequisite. The evidence must support the individual death; it need not disclose a public identity.

**Count-cohort record**

- Represents a source-supported group quantity where individual identities are not independently established.
- Carries the required v2 record envelope and a stable opaque `coh_` UUID identifier.
- Records a positive integer quantity, existing incident reference, supporting evidence references and documented source/count basis.
- Does not manufacture person-level identities from an aggregate count.

**Identity, quantity and lineage invariants**

- A death cannot be represented both as an individual fatality unit and within a cohort quantity.
- Where some individual deaths are independently evidenced and the remainder are not individually identified, represent the supported individual units separately and the remaining supported quantity as a cohort, without overlap.
- Cohorts may not be split, merged or have quantities redistributed without new supporting evidence and an explicit append-only reassessment that preserves prior records and lineage.
- Allocation references must resolve to the appropriate evidence-supported fatality-unit or cohort record; no synthetic identities or unsupported identity linkage.

**Scope boundary:** Decision 22 approves these record principles only. Exact field-level JSON shapes, identity-evidence threshold, cohort basis vocabulary, allocation-to-unit/cohort cardinality, lineage representation and validator mechanics remain specification work. No production units, cohorts or IDs are created; no canonical data, implementation, migration, validators, merge or publication is authorized.


## 23. Claim-level evidence model — APPROVED (21 December 2026)

The maintainer approved the following principles for connecting preserved source records to specific evidence claims.

- A source may support multiple distinct claims; it is not treated as one undifferentiated evidence assertion.
- Each claim identifies the specific proposition it supports, such as a death, quantity, identity, event date, incident attribution or another material fact.
- Claim-to-source links must identify the relevant supporting passage, statement or source location to the extent available. Missing precision remains explicit; it must not be fabricated.
- Conflicting or inconsistent claims remain separately visible and attributable to their respective sources. They are not silently selected, averaged or converted into consensus.
- A source record or source count alone does not establish the truth, sufficiency or acceptance of any claim.
- Scope decisions, fatality-unit and count-cohort records, and other adjudication records must link to the claim-level evidence relevant to their conclusions.
- Evidence references must resolve to preserved source records; unresolved references are validation failures or explicitly recorded unresolved items, not grounds for inventing replacement evidence.

**Scope boundary:** Decision 23 approves the claim-level evidence principles only. Exact claim record fields, claim identifiers, source-location representation, claim status vocabulary, many-to-many link structure, conflict-resolution workflow and validator mechanics remain specification work. No claim records, production source changes, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## 24. Source preservation and version history — APPROVED (21 December 2026)

The maintainer approved the following source-preservation principles:

- Preserve the original source record, original URL and available publisher, publication, retrieval and archival metadata.
- Once a source record is referenced by a claim, decision or other historical record, do not silently overwrite or erase it. A correction to source metadata or source representation creates an auditable new version linked to the prior version.
- Preserve archived copies or snapshots where available. Record content hashes and retrieval details where technically supported and actually obtained; never invent a snapshot, hash, retrieval time or archive reference.
- Distinguish source inaccessibility, removal or later modification from evidence withdrawal, retraction or disproof. These are different states and must not be conflated.
- Historical claims and decisions must remain resolvable to the exact source version they relied upon, even when a later source version exists.
- A later publisher correction or retraction is recorded as new source/version information and may prompt reassessment; it does not silently rewrite the earlier evidence or automatically change an adjudication or published P checkpoint.

**Scope boundary:** Decision 24 approves preservation and version-history principles only. Exact source-version fields, version identifiers, content-addressing/hash rules, snapshot storage, source-state vocabulary, retraction/correction links and validator mechanics remain specification work. No source records are altered or re-reviewed; no production versions or snapshots are created; no adjudication, canonical data, implementation, migration, validators, merge or publication is authorized.


## 25. Explicit source and claim status — APPROVED (21 December 2026)

The maintainer approved separate status semantics for source records and evidence claims.

**Source status**

The source model must distinguish, at minimum, these conditions:

- `available`: the referenced source can currently be accessed.
- `inaccessible`: it cannot currently be accessed; this alone does not establish removal, retraction or disproof.
- `removed`: the publisher or host has removed the source from its prior location, where that fact is supported.
- `corrected`: the publisher has issued a correction or replacement version; prior versions remain preserved.
- `retracted`: the publisher has explicitly retracted the source or report, where supported.
- `archived`: a preserved archival copy or snapshot exists. Archival availability is provenance and preservation information; it does not by itself establish current publisher availability or evidential reliability.

These conditions must not be treated as interchangeable. Where more than one applies, the model must preserve the distinct facts rather than force a misleading single status.

**Claim status**

The claim model must distinguish:

- `supported`: current evidence review supports the specific proposition.
- `disputed`: material evidence conflicts or the proposition is challenged on documented grounds.
- `superseded`: a later, explicitly linked claim replaces this claim for current use; the historical claim remains preserved.
- `unresolved`: available evidence does not support a determinate conclusion.

A claim's status is an explicit evidence assessment, not a mechanical reflection of source status. A source correction, removal, inaccessibility or retraction may prompt claim reassessment but does not automatically determine the status of every claim linked to that source. Likewise, source accessibility or repetition does not itself make a claim supported.

Status changes must be auditable, attributable to the relevant evidence and rationale, and preserve prior states. No silent status changes or automatic acceptance/rejection based solely on source status are permitted.

**Scope boundary:** Decision 25 approves status semantics only. Exact enums, status-transition rules, timestamps, actor/rationale fields, multi-condition source representation, claim reassessment links and validator mechanics remain specification work. No existing source or claim is reclassified; no production records, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## 26. Evidence assessment and adjudication boundaries — APPROVED (21 December 2026)

The maintainer approved the separation of evidence assessment from scope adjudication.

- Evidence claims and their assessments describe what the available sources support, dispute or leave unresolved. They do not themselves allocate deaths to accepted, excluded or pending scope.
- A claim may be assessed as supported without any automatic consequence for A or P.
- Acceptance into A requires an explicit current scope decision under the approved allocation and adjudication rules, supported by relevant claim-level evidence.
- Disputed and unresolved claims remain visible. They cannot silently be treated as accepted evidence or converted into accepted allocations.
- Every accepted allocation must be traceable through its scope decision to the claim-level evidence and preserved source versions supporting it.
- A change in claim assessment may prompt reassessment but does not itself alter an allocation, A or a historical P checkpoint. Any resulting adjudication or public correction is a separate explicit, auditable operation.
- Evidence assessment must not be used to bypass incomplete coverage, unresolved attribution, identity/cohort constraints or other approved adjudication requirements.

**Scope boundary:** Decision 26 approves the separation and traceability principles only. Exact claim-to-decision linkage fields, evidence sufficiency criteria, reassessment triggers and workflow, and validation remain specification work. No claims are reassessed, no allocations or A/P values change, and no production records, canonical data, implementation, migration, validators, merge or publication are authorized.


## 27. Unresolved-case and migration-blocker register — APPROVED (21 December 2026)

The maintainer approved explicit, traceable representation of unresolved matters that could affect evidence, adjudication, certification or migration.

- An unresolved-case record identifies the affected incident, claim, source, fatality unit, count cohort, allocation, checkpoint or migration mapping, as applicable.
- It states the specific unknown or conflict, why it matters, the evidence currently available and what additional evidence or decision could resolve it. Unknown information remains unknown; the record must not manufacture a resolution.
- The record distinguishes an issue that can affect D, A, P, scope, identity or incident attribution from one that is informational or does not affect a specified certification gate.
- Certification impact is explicit: an issue is identified as blocking, potentially material pending assessment, or not blocking, with rationale and reference to the applicable gate. No issue may be deemed non-blocking merely because it is inconvenient or difficult to resolve.
- Unresolved matters remain visible until an explicit, evidence-backed resolution is recorded. Resolution preserves the original issue and links the resolution, evidence and any resulting reassessment or correction; no silent closure or deletion.
- Migration must stop and flag a case whenever a required mapping, identity, attribution, allocation, revision type or historical P membership would otherwise depend on guesswork or a prohibited inference.
- A migration blocker is not itself an adjudication. Recording or clearing a blocker does not automatically change D, A, P, scope decisions or published history.

**Scope boundary:** Decision 27 approves unresolved-case and blocker principles only. Exact record fields and identifiers, status and impact vocabularies, resolution/supersession links, gate mapping and validator mechanics remain specification work. No existing unresolved case is reclassified or resolved; no production issue records, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.

## Decision 27 — unresolved cases and migration blockers

**Status:** APPROVED (21 December 2026).

Approved principles:

- Unresolved issues are explicit, trackable records rather than notes that can be lost during migration.
- Each issue identifies the affected incident, claim, source, allocation or other record, and states what is unknown, why it matters and what evidence or action could resolve it.
- The record distinguishes blockers to A certification from issues that do not affect certification; it does not imply that every open issue blocks A.
- Resolution is explicit, reasoned and evidence-linked, preserving the prior unresolved state and its history.
- Migration stops wherever a required mapping or disposition would depend on unsupported inference; the issue remains visible for review.

**Still open for full specification:** exact issue record fields and IDs, issue categories/severity, blocker-impact vocabulary, ownership and review workflow, resolution/supersession links, closure criteria and validation.

**Scope boundary:** Decision 27 approves principles only. It creates no production issue records, does not resolve or reclassify existing uncertainties, does not change A/P or canonical data, and authorizes no implementation, migration, validator changes, merge or publication.


## Decision 28 — migration treatment of unresolved legacy fields

**Status:** APPROVED (21 December 2026).

Approved principles:

- Preserve every unresolved legacy value exactly as present in the pinned source; retain its original representation and provenance.
- Do not replace unknown or unresolved values with null, zero, guessed dates, inferred classifications or other apparently definitive substitutes.
- Record any proposed v2 mapping separately from the unchanged legacy value, with its evidence and rationale.
- Mapping status is explicit: confirmed, provisional, blocked or unmapped. A provisional mapping is not a confirmed migration result.
- Blocked and unmapped fields cannot silently pass as completed migration; required migration gates must surface them for review.
- Every exception is included in the relevant migration report and traceable to its source record and exact source pin.

**Still open for full specification:** exact mapping-record fields and identifiers, status-transition rules, evidence threshold for confirmation, report placement, treatment of provisional mappings in dry runs, and validation/gate mechanics.

**Scope boundary:** Decision 28 approves principles only. No legacy values or v2 mappings have been changed or created; no production records, canonical data, implementation, migration, validator changes, merge or publication are authorized.


## Decision 29 — migration reconciliation and sign-off

**Status:** APPROVED (21 December 2026).

Approved principles:

- Every migrated record must be traceably linked to its exact legacy source record and pinned source snapshot.
- Reconcile source and target record counts and documented-death totals, with scope and known limitations stated; aggregate agreement alone does not prove record-level correctness.
- Reconcile source references and versions, revisions, fatality units, count cohorts, scope decisions/allocations, publication checkpoints/contributions, timing records and unresolved exceptions, as applicable to the migration.
- Report every mismatch, omission, duplication, unsupported mapping and unresolved exception explicitly. Do not force agreement through arithmetic residuals or inferred case assignments.
- Run the unchanged v1 validation and the separate v2 validation against the exact pinned migration output; retain results and validation versions.
- Require independent D/A/P reconciliation and documented sign-off before migration approval or release. A successful script run or structural validation alone is insufficient.
- Preserve a tested rollback path to the exact original source snapshot and its artifact identities.

**Still open for full specification:** exact reconciliation report schemas and tolerances (where any are legitimate), independent reviewer/authority, validation execution environment and version capture, sign-off record fields, rollback test protocol and release-gate wiring.

**Scope boundary:** Decision 29 approves principles only. No migration has run; no source/target records, D/A/P values, validators or canonical data have changed. No implementation, migration, merge or publication is authorized.


## Decision 30 — migration dry-run acceptance criteria

**Status:** APPROVED (21 December 2026).

Approved principles:

- A dry run operates only on an exact pinned copy of source data and must not write to canonical files or production records.
- It produces a complete proposed v2 output plus all ten migration reports required by the approved migration contract.
- It executes the required dry-run fixtures, including partial allocations, unresolved identity, conflicting evidence, historical P-membership indeterminacy, delayed deaths, legacy revisions and rollback.
- Prohibited-inference rules are tested as enforced constraints: prohibited mappings or assignments must be rejected, not merely warned about or silently passed through.
- The dry run is deterministic: the same source pin, migration version and declared configuration produce the same output and report artifacts.
- The run fails closed if any required report, fixture, validation, reconciliation or provenance item is missing, incomplete or fails its acceptance condition.
- Dry-run outputs, logs, report versions, fixture results and source/artifact hashes are retained for independent review; a plausible-looking output alone is not evidence of acceptance.

**Still open for full specification:** the exact ten report schemas and their pass conditions, fixture inventory and expected outputs, deterministic comparison method, execution/configuration pinning, failure severity rules and artifact-retention location.

**Scope boundary:** Decision 30 approves acceptance principles only. No dry run has been executed; no canonical data, production records, validators, migration scripts or public outputs have changed. No implementation, migration, merge or publication is authorized.


## Decision 31 — independent review and approval authority

**Status:** APPROVED (21 December 2026).

Approved principles:

- The person preparing or executing the migration cannot be its sole independent reviewer.
- Independent review examines the exact source pin and migration version, mapping decisions and exceptions, all ten required reports, dry-run fixtures and results, v1/v2 validation outputs, and independent D/A/P reconciliation.
- Review findings, discrepancies, required corrections and their dispositions are recorded in an auditable review record; informal or undocumented resolution is insufficient.
- Approval identifies the reviewer and approving authority, exact source snapshot and artifact identities, migration version/configuration, reviewed outputs and reports, validation/reconciliation evidence, and approval date.
- A material change to source data, mapping, migration code/configuration, reports or outputs after review invalidates the affected approval and requires reassessment against the changed pinned artifacts.
- Technical completion, independent verification and explicit maintainer authorization to release are separate gates. Reviewer sign-off does not itself authorize merge, migration or publication.

**Still open for full specification:** reviewer qualification and independence criteria, approval authority/role, materiality/change-impact rules, review-record fields, finding severity and closure criteria, and the exact relationship between independent sign-off and maintainer release approval.

**Scope boundary:** Decision 31 approves governance principles only. No reviewer has been appointed, no review or migration has been performed, and no approval or release has been granted. No canonical data, validators, implementation, migration, merge or publication is authorized.

## Decision 32 — final schema completeness gate

**Status:** APPROVED (21 December 2026).

Approved principles:

- Every approved schema decision (Decisions 1–31) must map to one or more explicit, traceable schema requirements.
- Every requirement must map to a defined record type, field, relationship, constraint or validation rule, or be explicitly identified as a policy/governance requirement outside the data schema.
- The completeness review must identify contradictions, omissions, duplicate or competing authorities, ambiguous semantics and principles without a feasible implementation path. Approved principles must not be weakened or silently dropped to make the specification appear complete.
- Every unresolved field-level or implementation question must be listed with its impact, dependency and next action; unresolved questions cannot be represented as settled specification.
- The audit must distinguish at least: specified, provisionally_specified, blocked and not_yet_specified, with explicit criteria for each status.
- An independent completeness pass must examine the full reconciled proposal against the decision log and requirements traceability, not merely confirm that decisions are present in the log.
- Passing this gate means only that the design is sufficiently specified to prepare a separate implementation plan. It does not approve implementation, migration, production data changes, validator changes, merge or publication.

**Still open for full specification:** the requirements-traceability matrix format, assignment of requirement IDs, status criteria and evidence, reviewer independence/authority for this gate, handling of disputed mappings, and the formal sign-off artifact.

**Scope boundary:** Decision 32 approves the completeness-gate principles only. No completeness review has yet been performed or passed by this decision; no implementation plan or production change is authorized. No canonical data, validators, migration, merge or publication is authorized.

## Decision 33 — source and source-version records

**Status:** APPROVED (21 December 2026).

Approved principles:

- Represent a publisher/source identity separately from each particular version or observed evidence state of that source.
- A source record carries a stable `source_id`; all existing source IDs are preserved exactly and never regenerated or renumbered.
- The source record preserves the original URL and publisher, plus available title, source type, language and publication-date/time metadata. Missing metadata remains explicitly unknown; it is never fabricated.
- The source record links to its current source-version record where one is established. A current pointer is a convenience/projection and does not erase prior versions.
- Each source-version record carries a stable opaque `source_version_id` and a link to its `source_id`. It represents the particular source state/version relied upon, not merely the publisher identity.
- Source-version records preserve observation/retrieval time at supported precision and the source condition(s): available, inaccessible, removed, corrected, retracted or archived. Multiple conditions may coexist; an archived copy does not prove current publisher availability or reliability.
- Preserve original wording or a reference to a preserved copy. Archive/snapshot references, content hashes and retrieval details are recorded only when actually obtained; never invent a snapshot, hash, timestamp or archive reference.
- Where documented, versions link to earlier/later versions. Corrections, retractions, removal or inaccessibility do not overwrite prior source-version records or automatically invalidate linked claims or adjudications.
- Claims and historical decisions must resolve to the exact source version relied upon. Later source changes may prompt explicit reassessment but do not silently rewrite historical evidence, scope decisions, A or P.

**Still open for full specification:** exact JSON fields and requiredness/nullability; source and source-version ID prefix registry; version identity and deduplication rules; current-version pointer semantics; multi-condition source-state representation; original-content storage/reference policy; hash algorithm and canonicalization; version-lineage cardinality; claim/decision exact-version link cardinality; and validation rules.

**Scope boundary:** Decision 33 approves record-family and preservation principles only. It does not authorize source re-review, creation or modification of production source/source-version records, new snapshots or hashes, claim reassessment, adjudication changes, canonical-data changes, implementation, migration, validator changes, merge or publication.

## Decision 34 — claim records and source links

**Status:** APPROVED (21 December 2026).

Approved principles:

- Represent each evidential proposition as a distinct claim record with a stable opaque, type-prefixed identifier. A claim states one clearly defined proposition, such as death, quantity, identity, event date, incident attribution or another relevant fact.
- Link each claim to the exact source-version record relied upon, not merely to a publisher/source identity.
- Where available, identify the supporting passage, paragraph, page, timestamp or other source location. If source-location precision is unavailable, preserve that limitation explicitly; never invent a locator.
- Preserve source-reported wording and quantities separately from project interpretation, normalized values, D, scope adjudication, A and P.
- One source version may support multiple distinct claims; a claim may have multiple supporting or conflicting source-version references where evidence warrants it.
- Conflicting or inconsistent claims remain separately visible and attributable. Do not silently select, average or manufacture consensus.
- Claims may be linked to scope decisions, fatality units, count cohorts and other adjudications as supporting evidence, but a claim is not itself a scope allocation or an automatic change to D, A or P.
- Superseding a claim requires an explicit link to the later claim and preserves the earlier claim and its provenance. Claim status and assessment transitions remain governed by the separately approved status/evidence-assessment principles; they do not silently rewrite the claim history.

**Still open for full specification:** exact claim and claim-source-link JSON fields; claim ID prefix and UUID syntax; proposition-type vocabulary; source-version link cardinality; source-location representation; source wording/content preservation; claim-to-decision/unit/cohort link structure; conflicting-claim grouping; supersession rules; and validation requirements. Exact claim status/assessment record fields and transitions remain separate field-level work.

**Scope boundary:** Decision 34 approves the claim record family and source-link principles only. It does not authorize source re-review, creation or modification of production claims or links, claim reassessment, source changes, adjudication changes, D/A/P changes, canonical-data changes, implementation, migration, validator changes, merge or publication.

## Decision 35 — claim assessments

**Status:** APPROVED (21 December 2026).

Approved principles:

- Assessments are explicit records about the evidential support for a claim; they are not source records, claims themselves, scope decisions or fatality allocations.
- The approved claim-assessment statuses are `supported`, `disputed`, `superseded` and `unresolved`. A status describes the current assessment of that claim, not a universal or permanent truth value.
- Each assessment is reasoned and evidence-linked, identifies the claim assessed, and records the assessment time at source-supported precision. Missing precision remains unknown; it is not fabricated.
- Assessment changes are explicit and auditable. A later assessment supersedes or otherwise links to the earlier assessment while preserving its original status, rationale, evidence references and history; no silent in-place rewrite.
- A superseded claim links to the later claim that supersedes it. The earlier claim and its prior assessments remain preserved. Claim supersession and assessment-record supersession are distinct relationships and must not be conflated.
- Source condition/status and claim assessment are independent dimensions. A source being available, inaccessible, removed, corrected, retracted or archived does not automatically set a linked claim's assessment status. A source change may prompt reassessment, but does not mechanically validate or invalidate the claim.
- Repetition, source accessibility, publisher status or source count alone does not establish evidential support. Conflicting and unresolved evidence remains visible and attributable.
- Claim assessment does not itself allocate deaths to scope, change incident attribution, revise D, alter accepted allocations or A, or change historical/public P. Those effects require separate explicit evidence-ledger or scope/publication decisions under their own rules.

**Still open for full specification:** exact assessment-record JSON fields and ID prefix; allowed status-transition rules; whether and how a current-assessment pointer/projection is represented; rationale and evidence-reference requirements; actor/authority metadata; assessment timestamp precision; explicit links for reassessment and claim supersession; handling of multiple concurrent assessments; and validation rules. No transition is to be inferred solely from source status or numeric change.

**Scope boundary:** Decision 35 approves claim-assessment semantics only. It does not authorize reassessment of existing claims, source re-review or source changes, production assessment records, adjudication changes, D/A/P changes, canonical-data changes, implementation, migration, validator changes, merge or publication.


## Decision 36 — P contribution records

**Status:** APPROVED (21 December 2026).

Approved principles:

- Each incident-level P contribution record identifies one incident and one specific published P checkpoint.
- The record distinguishes the checkpoint-specific `incremental_quantity` from the incident's `cumulative_quantity` at that checkpoint. They are different measures and must never be conflated.
- Incremental quantity records only the supported contribution for the identified checkpoint transition. Cumulative quantity records the supported total incident membership at that checkpoint.
- Incremental and cumulative quantities may each remain unknown independently when evidence does not support them. Neither may be inferred from the other, from D/A, event dates, arithmetic residuals or later checkpoint totals.
- Each quantity has its own supporting evidence references and provenance. A cumulative membership value is never summed again as a new addition.
- Withdrawals and public corrections remain separately typed and evidenced; they are not represented as negative additions or silently netted into contribution quantities.
- Aggregate, unallocated and unattributed components remain separate from incident-level contributions. No incident membership is invented to balance a checkpoint.

**Still open for full specification:** exact record types and JSON fields; stable ID prefixes; checkpoint transition and ordering rules; evidence-link structure; representation of unknown quantities; withdrawal/correction linkage; aggregate-component interaction; and validation preventing double counting or unsupported derivation.

**Scope boundary:** Decision 36 approves P contribution semantics only. It does not authorize historical P reconstruction or certification, changes to checkpoint totals/composition, production contribution records, canonical-data changes, implementation, migration, validator changes, merge or publication.


## Decision 37 — timing assertion records

**Status:** APPROVED (21 December 2026).

Timing is represented as distinct assertions rather than collapsed into one generic timestamp. The temporal categories remain separate: event time, source-publication time, retrieval/observation time, ledger-recording time and public P-checkpoint time. Each assertion links to the relevant incident, fatality unit, cohort, source/source version or decision as applicable. Source precision is preserved: date-only evidence remains date-only, and a time or timezone offset is recorded only when supported. Conflicting time assertions remain separately attributable and visible until explicitly reconciled; no preferred value is silently selected. Corrections append a new assertion and preserve the earlier assertion and its provenance.

Exact record types and fields, stable identifiers, point-versus-interval semantics, interval boundaries, temporal-role vocabulary, source wording/locator requirements, unknown-value representation, conflict grouping/reconciliation, correction lineage and validation remain open.

**Scope boundary:** Decision 37 approves timing assertion semantics only. It does not authorize new production timing records, retrospective timestamp inference, changes to chronology, D/A/P, canonical data, implementation, migration, validator changes, merge or publication.


## Decision 38 — P checkpoint transition records

**Status:** APPROVED (21 December 2026).

Each transition between two published P checkpoints is represented explicitly and identifies its preceding and succeeding checkpoints. Additions, withdrawals and public corrections are distinct transition types. Each transition has its own quantity, supporting evidence and publication provenance. Original published checkpoint totals and the complete transition history are preserved; earlier totals are never silently rewritten and transition quantities are never silently netted. A transition may remain partly or wholly unexplained when evidence is insufficient. No incident contribution is inferred merely to balance checkpoint arithmetic.

Exact record types and fields, stable identifiers, transition ordering, quantity and direction semantics, aggregate/unallocated/unattributed component handling, links to incident-level contributions and publication evidence, unknown-value representation and validation remain open.

**Scope boundary:** Decision 38 approves P checkpoint-transition semantics only. It does not authorize historical P reconstruction or certification, alteration of published checkpoint totals/composition, production transition records, canonical-data changes, implementation, migration, validator changes, merge or publication.


## Decision 39 — unresolved issue and blocker records

**Status:** APPROVED (21 December 2026).

A dedicated, auditable issue register represents unresolved cases and migration blockers. Each issue has a stable identifier and references the affected record or records; states precisely what is unknown or unresolved; explains its materiality and whether it blocks A, migration, validation or release; and links supporting evidence and a next action where known. Resolution is recorded as history, including the resolving actor, time and supporting evidence. An issue and its history are not deleted or erased merely because a later report no longer displays it.

Exact record types and fields, identifier rules, issue-category vocabulary, status and transition rules, actor/authority and timestamp requirements, affected-record cardinality, evidence/action links, resolution/supersession semantics, current-status projection and validation remain open.

**Scope boundary:** Decision 39 approves issue-register semantics only. It does not resolve any existing case or blocker, change any A/D/P adjudication, certify A, authorize migration or implementation, change canonical data or validators, or authorize merge or publication.


## Decision 40 — legacy mapping and exception records

**Status:** APPROVED (21 December 2026).

Original legacy values are preserved exactly as found and are never overwritten by a proposed v2 mapping. Each mapping/exception record has a stable identifier and points to the exact source snapshot, file, field and original value. A proposed mapping is separate from the legacy value and carries its supporting evidence and rationale. Mapping status is explicit: `confirmed`, `provisional`, `blocked` or `unmapped`. Mapping changes and reviewer decisions remain auditable history. Unresolved mappings are reported as exceptions; they are never silently forced into a v2 category.

Exact record types and fields, identifier rules, source-pin granularity, evidence/rationale requirements, status-transition rules, reviewer/approval requirements, history/supersession semantics, exception reporting and validation remain open.

**Scope boundary:** Decision 40 approves legacy-mapping and exception semantics only. It does not adjudicate or map any existing legacy row, alter legacy values, finalize the revision crosswalk, authorize migration or implementation, change canonical data or validators, or authorize merge or publication.


## Decision 41 — migration reconciliation records

**Status:** APPROVED (21 December 2026).

Migration reconciliation must produce a durable, independently reviewable record containing exact source and target snapshot pins; record-by-record source-to-target identity links; reconciliation of record counts and documented-death totals; separate D, A and P results with their own definitions and evidence; an explicit mismatch register; links to validation reports and dry-run outputs; and reviewer findings and approval evidence distinct from release authorization. Unresolved mismatches remain visible and may block the migration gate. No arithmetic balancing or silent correction is permitted.

Exact report schemas, matching rules, acceptance thresholds, treatment and classification of mismatch types, reviewer fields/qualification, approval evidence structure, and validation remain open.

**Scope boundary:** Decision 41 approves reconciliation-record semantics only. It does not perform or certify a migration, resolve any mismatch, calculate or certify A, reconstruct P, change canonical data or validators, authorize implementation, merge or publication, or grant release authorization.


## Decision 42 — independent review and sign-off records

**Status:** APPROVED (21 December 2026).

A distinct review/sign-off record must capture the reviewer's identity, qualification and independence from preparation/execution; the exact artifacts and source/target pins reviewed; findings, severity, evidence and required disposition; explicit acceptance, rejection or conditional acceptance; reviewer authority and approval timestamp; material changes that invalidate an earlier sign-off; and a release-authorization decision kept separate from review sign-off.

Exact record schema and fields, reviewer qualification/independence criteria, finding taxonomy and severity, disposition and approval transitions, authority model, timestamp precision, material-change invalidation rules, sign-off history and validation remain open.

**Scope boundary:** Decision 42 approves independent review/sign-off semantics only. It does not conduct a review, approve any migration artifact, resolve findings, authorize implementation, certify A, reconstruct P, change canonical data or validators, merge or publish, or grant release authorization.
