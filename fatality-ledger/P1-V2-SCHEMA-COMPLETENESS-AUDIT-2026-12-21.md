# P1 v2 schema completeness audit — 21 December 2026

**Status:** Read-only design audit; findings and recommendations for maintainer review.  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Scope:** Review the reconciled proposal against the ten approved schema decisions, the six approved migration-contract decisions, the P1 audit constraints and the 15 prohibited-inference rules.  
**Non-actions:** No canonical data, production schema, validators, sidecars, migration, exports or public outputs changed. This audit does not approve implementation or merge.

## 1. Executive finding

The proposal consistently records the ten approved design principles, and its P1 arithmetic and exception descriptions align with the reviewed audit inputs. The design is **not yet a complete implementable schema**. It is a sound architecture with several exact record shapes, field contracts, enum definitions, reference rules and validation semantics still unspecified.

The principal gap is not another architectural layer. It is the absence of a complete, cross-referenced contract for every record type and its invariants. The next deliverable should be a versioned schema specification that closes the items in section 5 below, while explicitly preserving the revision-vocabulary and migration-plan gates that remain open by design.

## 2. Ten-decision consistency check

| Approved decision | Proposal coverage | Audit result |
|---|---|---|
| 1. Authoritative scope-decision history | Append-only `scope_decisions.jsonl`; incident pointer and projection; supersession chain | Consistent. Exact decision record shape, ID format and ordering rules remain open. |
| 2. Incomplete allocation | Complete partition of D; incomplete allocations expose unallocated remainder; remainder is not a disposition | Consistent. Need exact derivation/storage rule and handling of zero allocations. |
| 3. Historical P checkpoint | Published total and provenance separate from composition; aggregate/unallocated retained | Consistent. Exact checkpoint and composition record shapes remain open. |
| 4. P contribution granularity | Incremental addition and cumulative membership are distinct and evidence-linked | Consistent. Need explicit arithmetic and temporal ordering rules. |
| 5. Reassessment vs public correction | Separate append-only event types; correction does not overwrite original checkpoint | Consistent. Exact event records, links and correction arithmetic remain open. |
| 6. Timing cohorts | Separate sidecar; source precision preserved; event/publication/recording times distinct | Consistent. Exact interval/cohort semantics and field shape remain open. |
| 7. Revision normalization | Candidate vocabulary; audit of 69 rows and nine separate typed corrections before finalization | Correctly provisional. This is a deliberate blocker, not a defect to resolve by guesswork. |
| 8. Versioning/compatibility | v1 unchanged; explicit v2; parallel validation; pinned reversible migration | Consistent. Exact version identifiers, migration ID, parallel period and rollback protocol belong to later migration plan. |
| 9. Identity/cohorts | Evidence-backed individual IDs; cohort IDs for counts; no synthetic identities | Consistent. Exact unit/cohort record shapes and split/merge validation remain open. |
| 10. A calculation/certification | A sums explicit accepted allocations only; numeric total separate from certification | Consistent. Need a precise certification state machine and definition of the required adjudication universe. |

No contradiction was found between the ten approved decision summaries and the detailed principles in the reconciled proposal. However, the proposal's introductory status and its final approval path correctly continue to say the **complete schema is not yet approved**.

## 3. P1 and migration-contract constraint audit

The reconciled proposal carries forward the critical P1 facts without converting them into new adjudications:

- Nine candidates: D=53; eight partial and one fully included; P-included portions total 39 and remainder outside P totals 14, across distinct evidence boundaries (421 for eight cases; 427 for the 22 October Zaporizhia strike).
- The 318-row register is distinguished as 249 initial rows plus 69 non-initial implicit revision rows; nine typed event-date corrections remain a separate population.
- The 61 null-effective-date rows retain the audited classification: 36 exclusions, 12 interim/superseded toll revisions, two downward corrections, two P-membership indeterminacies, one zero-count placeholder and eight event-date corrections; Kamianske is the ninth typed date correction and retains its existing effective date.
- The two P-membership indeterminacies (Kyiv 8 October and Bilenke 12 November) remain separate from the Sviatoshynsky 2 December incident-attribution exception.
- Izium 5 December remains pending scope, not a resolved exclusion.
- The 249 initial-record source review is not overstated as exhaustive source re-authentication or A certification.
- P=608/D=658 pinned export and later P=609/D=659 current-main checkpoint are kept distinct; A remains uncertified.
- The 421→609 bridge is not used to infer unsupported incident membership; withdrawn and overlapping summary rows are not treated as additive.
- Zimin's delayed death remains attached to the existing incident; legacy `ledger_effective_at` is not silently mapped.
- The proposal excludes injury tracking and prohibits all 15 prohibited inferences.

**Result:** No P1 finding identified in the reconciled proposal requires changing a canonical record or adjudicating a case. The P1 constraints should remain fixtures and migration-report inputs, not hard-coded assumptions that manufacture individual records.

## 4. Required logical record inventory

The proposal implies the following record families. A final specification must define each family once, identify its authority, and specify all cross-record references.

| Record family | Logical authority | Minimum relationships |
|---|---|---|
| v2 incident/evidence record | Existing incident remains evidence anchor; v1 preserved | Stable incident ID; sources; documented toll D; legacy revisions and fields |
| Scope decision | Append-only decision history | One incident; zero or one superseded decision; one current incident projection |
| Allocation | Part of a scope decision | Exactly one disposition; positive quantity; evidence; optional individual-unit or cohort references |
| Fatality unit | Evidence-backed identifiable death only | Incident; evidence; optional timing assertions; no synthetic identity |
| Count cohort | Evidence-backed count where individual identities unavailable | Incident; source/count basis; quantity; optional timing cohort; no overlap with separately represented units |
| P checkpoint | Actual published historical P fact | Publication evidence; methodology reference; composition entries/components |
| P contribution | Incident's evidenced checkpoint membership | One checkpoint and one incident; incremental and cumulative values distinguished |
| Aggregate/unallocated P component | Unsupported or aggregate carry-forward/composition | One checkpoint; amount or documented unknown; provenance; reconciliation status |
| Reassessment event | Internal reassessment | Target incident/decision/contribution; prior and new state; evidence; rationale |
| Public correction event | Explicit correction to a prior publication | Original checkpoint; corrected publication/checkpoint; reason; publication evidence |
| Timing assertion/cohort | Separate temporal evidence sidecar | Incident and/or unit/cohort; event category; source; original precision and normalized value |
| Revision annotation | Additive interpretation of legacy revision | Original revision identity; evidence; rationale; review status; provisional normalized kind |

The specification must distinguish authoritative records from convenience projections. In particular, the incident's current scope projection must never become a second authority to the append-only scope-decision history.

## 5. Unresolved schema-completeness items

These are genuine design gaps. They are not authorization to modify canonical records.

### 5.1 Exact JSON shapes and requiredness — OPEN

Define required, optional and nullable fields for each record family in section 4. Specify whether unknown values are represented by omission, explicit null, or a typed unknown state. A missing value must not silently mean zero, false, excluded or not applicable.

### 5.2 Identifier policy — OPEN

Define stable ID syntax and uniqueness scope for:
- scope decisions;
- allocations;
- fatality units;
- count cohorts;
- P checkpoints;
- P contribution entries;
- aggregate/unallocated components;
- reassessments;
- public corrections;
- timing assertions/cohorts;
- normalized revision annotations;
- migration runs.

IDs must be stable across export and migration, never derived from names or row order, and must not imply unsupported identity.

### 5.3 Scope-decision state and allocation rules — OPEN

The proposal names `not_assessed`, `pending`, `adjudicated`; coverage `complete`/`incomplete`; and dispositions `accepted`/`excluded`/`pending`. Specify:
- which combinations are valid;
- whether `not_assessed` must have no allocations;
- whether a `pending` decision may contain accepted/excluded/pending allocations;
- whether zero accepted quantity is represented by no accepted allocation or an explicit zero (recommended: no zero-quantity allocation);
- whether an incomplete decision may still be `adjudicated`;
- how `unallocated_quantity` is calculated and whether it is stored or derived;
- how supersession selects the current decision and prevents branching or cycles.

Recommended invariant: all allocation quantities are positive integers; no zero-quantity allocation records; complete coverage sums exactly to D; incomplete coverage has a positive derived remainder unless D itself is zero; stored projection values must exactly equal the referenced authoritative decision.

### 5.4 Fatality unit and cohort semantics — OPEN

Define the exact distinction between an individual fatality unit and a count cohort, their fields and evidence threshold. Define non-overlap constraints so a death cannot appear both as a unit and inside a cohort. Specify how a partially identified source-reported group is represented and how later evidence can split a cohort only through a documented reassessment that preserves the prior state. Do not require names or personal details where they are unavailable or unnecessary.

### 5.5 P checkpoint and contribution arithmetic — OPEN

Define:
- checkpoint identity and chronological ordering;
- exact `published_at`, `as_of_date`, displayed total and publication-evidence requirements;
- how a documented opening carry-forward is represented;
- contribution entry fields for incremental addition and cumulative membership;
- how cumulative membership is checked against the checkpoint's supported incident-level composition;
- how negative/withdrawn adjustments, overlapping summary rows and non-additive rows are represented without being summed as additions;
- how a fully reconciled checkpoint is proven to equal its displayed total;
- how partial/legacy-unallocated checkpoints retain a known total while composition remains incomplete.

Recommended invariant: incremental contribution is a non-negative addition only when supported as a new addition; any correction/withdrawal is separately typed and never silently netted into an addition. Cumulative membership is a checkpoint-specific state, not an additive flow. Aggregate/unallocated composition must be explicit and may not be allocated by subtraction alone.

### 5.6 Reassessment and correction linkage — OPEN

Define separate schemas for internal reassessment and public correction. Specify immutable event IDs, target references, prior/new state, evidence, rationale, publication evidence, and how a corrected publication relates to (but does not overwrite) the original checkpoint. Define whether correction creates a new checkpoint or a distinct correction event referencing a new published artifact; the final design must preserve both the original displayed total and the corrected public statement.

### 5.7 Timing assertion/cohort semantics — OPEN

Decision 6 approves a sidecar and source precision but not its record contract. Define event categories (at minimum event occurrence, death, first public report, ledger recording, and accepted-effective time where evidenced), interval vs point semantics, source wording, normalized date/time, timezone offset, precision, and how multiple sources disagree. Do not add injury timing. Do not map legacy `ledger_effective_at` automatically.

### 5.8 Revision annotation contract — OPEN / BLOCKED BY AUDIT

Define the additive annotation shape and how it links to each legacy revision. The candidate enum remains provisional until the 69 non-initial rows and nine typed event-date corrections are cross-referenced and separately reviewed. No row may be assigned a normalized kind by numeric inference. Preserve `unclassified` and unresolved review state where evidence is insufficient.

### 5.9 A certification state — OPEN

Define a finite certification state and the evidence required to move between states. Specify the universe of incidents/decisions required for certification, treatment of incomplete and not-assessed records, whether any unresolved attribution/scope cases block certification, and who/what records approval. Keep numeric A available as the sum of explicit accepted allocations even when certification is not achieved. A green structural validator alone cannot certify A.

### 5.10 Version and timestamp contract — OPEN (some details belong to migration plan)

Define v2 schema version field and compatibility policy. Use ISO 8601 timestamps with explicit offsets when time precision is supported; preserve original source strings/precision. Distinguish source event time, publication time and ledger-recording time. Exact migration IDs, parallel-validation duration and rollback mechanics should be specified in the later migration plan, not improvised in the schema.

## 6. Prohibited-inference regression matrix

The eventual specification and validators must explicitly test these examples:

| Prohibited inference | Required guard |
|---|---|
| D copied to A | A computed only from accepted allocations |
| A copied to P | P sourced only from publication checkpoints |
| Legacy A=53 treated as certified | Legacy aggregate stored as provenance, not adjudication |
| Partial incident forced wholly in/out | Quantity allocation supports partial disposition |
| Pending/unknown/indeterminate converted to zero | Typed state distinct from numeric zero |
| Null `ledger_effective_at` filled from date arithmetic | Legacy field preserved; no automatic mapping |
| P inferred from event/report date or chronology appearance | Checkpoint membership requires publication evidence |
| P inferred from D−P or aggregate arithmetic | Unsupported remainder remains aggregate/unallocated |
| Synthetic person IDs generated from counts | Cohort IDs represent count-based groups |
| Cohort and individual records double-count same death | Non-overlap and split lineage validation |
| Delayed death becomes duplicate incident | Timing assertion links to original incident |
| Date correction treated as death/P addition | Revision type and D/P semantics kept separate |
| Reassessment silently rewrites P | Append-only reassessment; immutable checkpoint |
| Public correction overwrites old checkpoint | Original and correction event both retained |
| Non-additive summary rows summed as additions | Contribution type and arithmetic validation |
| Injury data added to scope | No injury fields or injury cohorts |

## 7. Recommended order for closing the gaps

Resolve in this order so that foundational choices are not made twice:

1. **Record envelope and identifier policy** — version, IDs, provenance, timestamps, source references.
2. **Fatality-unit and cohort model** — establishes what allocation quantities can point to.
3. **Scope-decision and allocation state machine** — uses those identities and cohorts.
4. **P checkpoint and contribution model** — independent historical publication semantics.
5. **Reassessment and public-correction event model** — links to decisions and checkpoints.
6. **Timing sidecar** — references incidents/units/cohorts without reinterpreting legacy dates.
7. **Revision annotation** — shape can be specified, but final enum assignment remains blocked on row audit.
8. **A certification state machine** — defines reporting and sign-off without conflating arithmetic with certification.
9. **Cross-record JSON Schemas and validator matrix** — prove references, invariants and prohibited-inference fixtures.
10. **Independent completeness review** — no missing record family, field, enum, reference or fixture.

## 8. Recommendation

Do not begin schema coding yet. First resolve the open contracts above and produce one final, internally consistent v2 schema specification with:
- record catalog and authority;
- field-by-field tables (type, requiredness, nullability, meaning, source and validation);
- controlled enums and state transitions;
- identifier and reference policy;
- arithmetic and temporal invariants;
- JSON Schema documents for every record family;
- validator and regression-fixture matrix;
- compatibility mapping that preserves all v1 fields and provenance.

Revision normalization remains explicitly provisional pending its source cross-reference audit. The P1 addendum, migration reports, dry-run, migration plan, implementation, independent reconciliation and release remain separate approval gates.

**Audit conclusion:** The fourteen decisions are faithfully reflected, but the complete schema is not yet implementation-ready. The next maintainer review should proceed to Decision 15: P checkpoint and contribution model. Decisions 11–14 are approved at the principle level; their exact field-level contracts remain open.


## 9. Cross-document wording issue requiring resolution

The governing migration-contract proposal currently describes the delayed-death timing report as keeping “event/injury/death/report/ledger/A/P timing” distinct. The reconciled schema proposal correctly says the register does not track injuries and must not add an injury-tracking field. These statements are inconsistent. Before finalizing the timing specification, the contract wording must be corrected through its own review/approval path; this audit does not amend the contract or authorize injury data.

The reconciled schema's timing subsection also lists proposed fields such as `death_date`, `first_reported_at`, `ledger_recorded_at` and `accepted_effective_at` without fully specifying their physical placement. Decision 6 approves a separate timing sidecar. The field-level specification must make that placement explicit and preserve existing `incident_date` and `ledger_effective_at` semantics unless a separate approved mapping says otherwise.



## 10. Decision 12 — evidence and source-reference contract

**Status:** APPROVED (21 December 2026).

The maintainer approved these principles for v2:

- Stable source IDs; preserve existing source IDs exactly.
- Preserve original URLs and available publisher, publication-date, retrieval and archive/snapshot provenance; do not fabricate missing metadata.
- Keep original source wording and reported quantities distinct from project D, adjudication, A and P.
- Scope decisions and allocations must link to claim-level supporting evidence, identifying the specific quantity, identity, date or attribution supported.
- Conflicting sources remain separately visible; no silent selection, averaging or manufactured consensus. Any resolution requires an explicit reasoned decision.
- Source references establish provenance, not automatic truth or acceptance.

**Still open:** exact source-record fields, representation of claim-level evidence links, source-version identity and validation rules. Existing source records have not been re-reviewed or changed. This approval authorizes no production IDs, adjudications, schema coding, migration, validator changes, merge or publication.

**Next design decision:** fatality-unit and count-cohort semantics (Decision 13), following the approved order in section 7.


## 11. Decision 13 — fatality-unit and count-cohort semantics

**Status:** APPROVED (21 December 2026).

The maintainer approved these principles:

- Individual fatality units require independently supported identity.
- Unidentified members of source-reported groups are represented as count cohorts, never synthetic person IDs.
- Identified individuals and an unidentified remainder are represented separately and without overlap.
- A death cannot be counted both as an individual unit and inside a cohort.
- Cohort split/merge/redistribution requires new evidence and an append-only reassessment preserving lineage.
- Source-reported group counts remain distinct from independently verified individual identities.

**Still open:** exact unit/cohort fields, identity evidence threshold, overlap and lineage validation algorithms, and cross-record references. This approval authorizes no production records or IDs, source re-review, schema coding, migration, validator changes, merge or publication.

**Next design decision:** scope-decision and allocation state machine (Decision 14), following the approved order in section 7.


## 12. Decision 14 — scope-decision and allocation state machine

**Status:** APPROVED (21 December 2026).

The maintainer approved the following policy:

- `not_assessed` means no allocations; `pending` may contain supported allocations while unresolved; `adjudicated` means an explicit reasoned adjudication, even if its coverage remains incomplete.
- Coverage can be complete or incomplete for pending and adjudicated records; incompleteness must remain explicit.
- All allocation quantities are positive integers; zero-quantity allocations are prohibited.
- Complete allocations sum exactly to D. Incomplete allocations cannot exceed D and expose the positive derived unallocated remainder.
- Unallocated is not a disposition and contributes neither to A nor to exclusion.
- Explicit accepted portions of incomplete adjudications may contribute to A, but do not establish certification.
- Supersession is explicit and append-only, with no branching/cycles or silent replacement.
- Current incident pointers/projections must exactly match the authoritative decision record.

**Still open:** exact JSON representation, enum combinations, supersession selection and cycle/branch checks, arithmetic implementation and validator rules. No production adjudication, allocation, canonical data change, schema coding, migration, validator changes, merge or publication is authorized.

**Next design decision:** checkpoint transitions, withdrawals and correction semantics (Decision 16), following the approved order in section 7.


## 13. Decision 15 — P checkpoint and contribution model

**Status:** APPROVED (21 December 2026).

The maintainer approved the following principles:

- Preserve each actual published P total, its publication date/time at available precision and supporting publication evidence.
- Record incident-level membership only where evidence supports that checkpoint.
- Keep checkpoint-specific incremental contributions distinct from cumulative incident membership; cumulative membership is not summed as new additions.
- Preserve aggregate, unallocated or unreconciled components where incident attribution is unsupported.
- Explicitly type and evidence withdrawals and public corrections; never silently net them into additions or rewrite original checkpoint facts.
- Preserve the published total even where its composition is only partially reconciled.
- Never infer P membership from D, A, event dates, arithmetic residuals or current incident status.

**Still open:** exact checkpoint/contribution/correction fields, transition semantics, aggregate-component representation and validation. No historical P value or membership has been changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.

**Next design decision:** revision, correction and supersession event taxonomy (Decision 19).


## 14. Decision 16 — P checkpoint transitions, withdrawals and corrections

**Status:** APPROVED (21 December 2026).

The maintainer approved the following rules:

- Published checkpoints are immutable; later publications create new checkpoints.
- Additions and withdrawals are separately typed, evidenced transitions between identified checkpoints.
- A public correction is a distinct linked record; the original checkpoint and originally published figure remain preserved.
- Each transition identifies its source checkpoint, resulting checkpoint and supporting evidence.
- Internal incident reassessment does not automatically change P; public correction requires an explicit publication decision and evidence trail.
- Unreconciled transitions remain flagged; published figures are preserved and no arithmetic agreement or missing component is manufactured.

**Still open:** exact event types, fields, links, ordering, arithmetic and validation rules. No historical checkpoint or P figure/membership has been changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.

**Next design decision:** publication evidence, provenance and checkpoint reproducibility (Decision 17).


## 15. Decision 17 — publication evidence, provenance and checkpoint reproducibility

**Status:** APPROVED (21 December 2026).

The maintainer approved these principles:

- Each P checkpoint links to the exact supporting publication or archive.
- Preserve original URL, publisher, publication timestamp and retrieval/archive details where available.
- Preserve actual published wording and figure, not just a normalized number.
- Missing or inaccessible evidence and metadata remain explicit; never fabricate archive or source details.
- Reproduce checkpoints from preserved evidence and recorded composition as far as the evidence allows.
- Incomplete reproduction/composition remains labelled incomplete; reconstructed composition does not silently become authoritative or replace the actual publication fact.

**Still open:** exact evidence fields, archive identifiers, snapshot/hash requirements, retrieval metadata and reproducibility tests. No historical P checkpoint or evidence record is changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.

**Next design decision:** timing and chronology semantics across evidence, adjudication and publication (Decision 18).


## 16. Decision 18 — timing and chronology semantics

**Status:** APPROVED (21 December 2026).

The maintainer approved these rules:

- Event, source-publication, retrieval, ledger-recording and P publication-checkpoint times are distinct.
- Source precision is preserved; date-only stays date-only and no unsupported time is manufactured.
- Explicit timezone offsets are retained where supported; missing zones are not presumed local or UTC.
- Date/time corrections preserve original values and provenance in auditable revisions.
- Conflicting timestamps remain separately attributable until explicitly reconciled; no averaging or silent selection.
- Chronology alone cannot establish identity, incident attribution, scope acceptance or P membership.

**Still open:** exact fields, precision/offset representation, interval conventions, correction links and validators. No existing dates, attributions, adjudications or P memberships have been changed. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.

**Next design decision:** revision, correction and supersession event taxonomy (Decision 19).


## Decision 19 — revision, correction and supersession taxonomy

**Status:** APPROVED (21 December 2026).

Completeness-audit record of the approved principles:

- Revision causes remain distinct: source correction, event-date correction, documented count increase, documented count decrease, scope reassessment and public-minimum publication correction.
- Supersession links immutable records; it does not erase the prior record or act as a revision type.
- Each change preserves original and revised values/states, reason, evidence and ledger-recording time at supported precision, alongside legacy provenance.
- `unclassified` is required where evidence is insufficient. Numerical direction/size alone never determines revision type.
- The 69 non-initial implicit revision rows and nine separately typed event-date corrections remain unmapped until source-level cross-reference; the nine are not folded into the 69.

**Still open:** exact annotation fields, final enum vocabulary, row-level mapping and validation. No individual row has been reclassified; no canonical data, schema implementation, migration, validator, merge or publication is authorized.


## 17. Decision 20 — A calculation and certification state machine

**Status:** APPROVED (21 December 2026).

The maintainer approved these certification states:

- `not_calculated`: no current numeric A.
- `provisional`: A is calculated from explicit accepted allocations, but certification gates remain incomplete.
- `blocked`: A exists, but identified unresolved issues prevent certification; blockers are visible.
- `certified`: all certification gates pass for a precisely identified, source-pinned dataset.

Certification requires complete current adjudication across the defined in-scope incident universe; no unresolved scope, identity or attribution issue that could change A; required source reviews and documented material-conflict dispositions; passing arithmetic and cross-record integrity checks; independent D/A reconciliation; and a certification record identifying dataset/source commit, review evidence, validation results, date and approving authority.

A numeric A does not imply certification, and a structural validator passing is insufficient. Material subsequent changes require a new certification assessment.

**Still open:** exact certification record fields, the formal definition/versioning of the in-scope universe, blocker taxonomy and validation mechanics. This decision does not recalculate or certify A and authorizes no canonical data change, schema implementation, migration, validator change, merge or publication.

**Next specification task:** close the field-level contracts for the record families and invariants, then run the cross-record validator and prohibited-inference fixture review.


## 18. Decision 21 — scope-decision and allocation record contract

**Status:** APPROVED (21 December 2026).

The approved field-level contract specifies:

- An append-only scope-decision record with explicit v2 `schema_version`, `record_type=scope_decision`, stable `sdec_` decision ID, existing incident ID, `pending` or `adjudicated` status, complete/incomplete allocation coverage, D snapshot with evidence-ledger provenance, supported-precision decision timestamp, rationale, claim-level evidence references, allocations and optional superseded-decision reference. `not_assessed` means no decision record.
- Allocation records with stable `alloc_` IDs, accepted/excluded/pending disposition, positive integer quantity, basis, evidence references and only evidence-supported fatality-unit or count-cohort linkage.
- Complete allocations equal D; incomplete allocations do not exceed D and expose a derived (not independently entered) unallocated remainder.
- A sums accepted quantities in valid current decisions; incident current pointer/projection matches authoritative decision; supersession chain is unique, acyclic and unbranched.
- D snapshot provenance must point to the corresponding evidence-ledger state/revision. If unavailable, it stays unknown and is not guessed.

**Still open for full specification:** JSON Schema syntax and serialization details; exact representation of missing/unknown D provenance; edge-case validation for identity links, allocations with no individual/cohort linkage, and consistency between D snapshots and evidence-ledger revisions. These are specification tasks, not permission to infer missing data or create production records.

**Scope boundary:** Decision 21 approves the proposed contract only. No production records, IDs, sidecars, validators, canonical data, implementation, migration, merge or publication are authorized.


## 19. Decision 22 — fatality-unit and count-cohort record contract

**Status:** APPROVED (21 December 2026).

Approved record principles:

- Individual fatality units represent only independently evidenced individual deaths; no public name or identifying personal detail is required. Use the v2 record envelope, stable opaque `funit_` ID, incident reference and claim-level evidence.
- Count cohorts represent supported group quantities without independently established individual identities; use the v2 envelope, stable opaque `coh_` ID, positive integer quantity, incident reference, evidence and source/count basis.
- Individual units and cohort quantities must never overlap.
- Partially identified groups use separate individual units and a cohort for the unidentified remainder.
- Cohort splits, merges or redistribution require new evidence and append-only reassessment preserving prior records and lineage.

**Still open for full specification:** exact JSON fields, evidence threshold for individualization, cohort basis vocabulary, allocation-reference cardinality, lineage structure and validation rules.

**Scope boundary:** Decision 22 approves record principles only. No production units/cohorts/IDs, canonical data, implementation, migration, validators, merge or publication are authorized.


## 20. Decision 23 — claim-level evidence model

**Status:** APPROVED (21 December 2026).

Approved principles:

- One source may support multiple distinct claims.
- Each claim identifies the proposition supported: for example, a death, quantity, identity, event date or incident attribution.
- Claim-to-source links identify the supporting passage or source location where available; unavailable precision remains unknown.
- Conflicting claims remain separately visible and attributable, without silent selection, averaging or manufactured consensus.
- A source record or source count alone does not establish claim truth, sufficiency or acceptance.
- Scope decisions, fatality units, count cohorts and other adjudications link to the relevant claims.
- Evidence references resolve to preserved source records; unresolved references remain explicit.

**Still open for full specification:** exact claim fields and IDs, source-location representation, claim status vocabulary, link cardinality, conflict-resolution workflow and validation.

**Scope boundary:** Decision 23 approves principles only. No production claim records, source changes, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## 21. Decision 24 — source preservation and version history

**Status:** APPROVED (21 December 2026).

Approved principles:

- Preserve original source records, URLs and available provenance metadata.
- Referenced source records are not silently overwritten or erased; corrections create linked, auditable versions.
- Preserve available archived copies/snapshots and record hashes/retrieval details only when actually obtained.
- Inaccessibility, removal or modification is distinct from withdrawal, retraction or disproof.
- Historical claims and decisions resolve to the exact source version relied upon.
- Later publisher corrections/retractions may prompt reassessment but do not silently rewrite prior evidence or automatically alter adjudications or P checkpoints.

**Still open for full specification:** source-version fields and IDs, hash/content-addressing rules, snapshot storage, source-state vocabulary, correction/retraction links and validation.

**Scope boundary:** Decision 24 approves principles only. No source re-review, source-record changes, production versions/snapshots, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## 22. Decision 25 — explicit source and claim status

**Status:** APPROVED (21 December 2026).

Approved semantics keep source conditions separate from claim assessments.

- Source conditions distinguish available, inaccessible, removed, corrected, retracted and archived. These may coexist; an archived copy does not establish publisher availability or reliability.
- Claim assessments distinguish supported, disputed, superseded and unresolved. Supersession links a later claim and preserves the earlier claim.
- Source status does not automatically determine claim status. A correction, removal, access failure or retraction may prompt reassessment but does not mechanically invalidate or validate linked claims.
- Accessibility or repetition alone does not establish evidential support.
- All status changes are explicit, evidence-based, reasoned and auditable, preserving prior states.

**Still open for full specification:** exact enums, transition rules, timestamps, actor/rationale fields, multi-condition source representation, claim reassessment links and validation.

**Scope boundary:** Decision 25 approves semantics only. No existing source/claim reclassification, production records, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## 23. Decision 26 — evidence assessment and adjudication boundaries

**Status:** APPROVED (21 December 2026).

Approved separation:

- Evidence claims and assessments describe source support, dispute or uncertainty; they do not themselves allocate deaths to scope.
- A supported claim does not automatically affect A or P.
- Accepted contribution to A requires an explicit current scope decision under the approved allocation rules and links to relevant claim-level evidence.
- Disputed/unresolved claims remain visible and cannot silently become accepted evidence or allocations.
- Accepted allocations trace through decisions to supporting claims and preserved source versions.
- Claim reassessment does not itself change allocations, A or historical P; any adjudication or public correction is separate and auditable.
- Evidence assessment cannot bypass incomplete coverage or identity, attribution and allocation constraints.

**Still open for full specification:** claim-to-decision linkage, evidence sufficiency criteria, reassessment workflow/triggers and validation.

**Scope boundary:** Decision 26 approves principles only. No claims reassessed, allocations/A/P changed, production records, canonical data, implementation, migration, validators, merge or publication are authorized.


## 24. Decision 27 — unresolved-case and migration-blocker register

**Status:** APPROVED (21 December 2026).

Approved principles:

- Unresolved-case records explicitly identify the affected incident, claim, source, unit, cohort, allocation, P checkpoint or migration mapping.
- They state the unknown/conflict, why it matters, available evidence and what could resolve it.
- Certification impact is explicit and justified: blocking, potentially material pending assessment, or not blocking, tied to a defined gate.
- Issues remain visible until explicit evidence-backed resolution. Preserve the original issue and link resolution, evidence and resulting reassessment/correction.
- Migration stops and flags any required mapping or conclusion that would rely on guesswork or prohibited inference.
- Blocker tracking is not adjudication and does not itself change D, A, P or published history.

**Still open for full specification:** record fields/IDs, status and impact vocabularies, resolution links, gate mapping and validation.

**Scope boundary:** Decision 27 approves principles only. No existing issue reclassified/resolved, production records, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.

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

## 11. Superseding full-decision completeness review

This document's original sections 1–8 were written against the earlier ten-/fourteen-decision review stage. Their recommendation to proceed to Decision 15 and their decision-count statements are historical and are not the current completeness finding. Decisions 15–32 have since been approved and recorded.

The current full traceability review is `fatality-ledger/P1-V2-SCHEMA-COMPLETENESS-REVIEW-2026-12-21.md`. It maps Decisions 1–32 to requirement IDs, classifies each requirement's coverage, reconciles the record-family inventory, identifies internal wording conflicts and missing record contracts, and records the Decision 32 outcome as FAIL / NOT YET COMPLETE. Use that review as the current status; do not rely on the earlier recommendation in section 8 as a present-day readiness decision.

## Decision 33 — source and source-version records

**Status:** APPROVED (21 December 2026).

The approved source contract separates stable source identity from immutable source-version/evidence-state records. Existing source IDs and original URLs are preserved; available publisher and source metadata are retained without fabrication. Each version has a stable opaque ID, source link, supported-precision observation/retrieval time, explicit multi-condition source status, and original wording or a reference to preserved content. Snapshot/archive references, hashes and retrieval details are recorded only when actually obtained. Version history is append-only, and claims/historical decisions must point to the exact version relied upon. Later source changes may prompt reassessment but do not automatically rewrite claims, decisions, A or P.

Exact JSON fields, ID prefixes, version identity/deduplication, pointer semantics, multi-condition representation, content preservation, hash rules, lineage and link cardinality remain open. No source re-review, production source/version records, snapshots, hashes, adjudication changes, canonical data, implementation, migration, validator changes, merge or publication are authorized.

## Decision 34 — claim records and source links

**Status:** APPROVED (21 December 2026).

Claims are distinct, stable records of individual evidential propositions (for example, death, quantity, identity, event date or incident attribution). Each claim resolves to exact source-version evidence and, where available, a passage/page/time or other source locator. Source wording and source-reported quantities remain distinct from project interpretation and D/A/P. One source version may support multiple claims; claims may link to multiple supporting or conflicting source versions. Conflicts remain separately attributable, and supersession preserves the earlier claim. Claims can support decisions, units and cohorts but do not themselves allocate scope or automatically alter D, A or P.

Exact fields, IDs, proposition vocabulary, source-version cardinality, source locators, decision/unit/cohort links, conflict grouping, supersession and validation remain open. Claim-status and assessment record contracts remain separate field-level work. No source re-review, production claim/link creation, reassessment, adjudication or D/A/P change, canonical-data change, implementation, migration, validator change, merge or publication is authorized.

## Decision 35 — claim assessments

**Status:** APPROVED (21 December 2026).

Claim assessments are explicit, reasoned, evidence-linked records distinct from source records, claims and scope decisions. The approved statuses are `supported`, `disputed`, `superseded` and `unresolved`. Assessment changes are auditable and preserve prior assessments; claim supersession is a separate relationship from assessment-record supersession. Source condition/status does not mechanically determine claim status. Accessibility, repetition or source count alone does not establish support. Claim assessment does not itself allocate scope or change incident attribution, D, accepted allocations, A or P; any such effect requires a separate explicit decision under the relevant rules.

Exact fields/IDs, transition rules, current-assessment projection, rationale/evidence requirements, actor metadata, timestamp precision, reassessment and supersession links, concurrent-assessment handling and validation remain open. No existing claims are reassessed and no production records, source records, adjudications, D/A/P, canonical data, implementation, migration, validators, merge or publication are authorized.


## Decision 36 — P contribution records

**Status:** APPROVED (21 December 2026).

P contribution records identify an incident and a specific published checkpoint, while distinguishing checkpoint-specific incremental contribution from cumulative incident membership at that checkpoint. The two quantities are separately evidenced and may remain independently unknown. Cumulative membership is never summed as a new addition. Withdrawals/corrections remain separately typed; aggregate, unallocated and unattributed components remain separate. No quantity or incident membership is inferred from D/A, dates, residual arithmetic or later totals.

Exact record types/fields, identifiers, checkpoint ordering, evidence links, unknown-value representation, correction linkage, aggregate interaction and validation remain open. No historical P reconstruction/certification or production data changes are authorized.


## Decision 37 — timing assertion records

**Status:** APPROVED (21 December 2026).

Timing assertions distinguish event, source-publication, retrieval/observation, ledger-recording and public P-checkpoint times. Each assertion links to the applicable incident, unit, cohort, source/source version or decision. Precision is preserved; date-only remains date-only and timezone offsets are recorded only when supported. Conflicting assertions remain separately attributable pending explicit reconciliation. Corrections append a new assertion without erasing prior values or provenance.

Exact fields, identifiers, point/interval semantics, boundaries, temporal roles, source locators, unknown representation, conflict reconciliation, correction lineage and validation remain open. No retrospective inference or production change is authorized.


## Decision 38 — P checkpoint transition records

**Status:** APPROVED (21 December 2026).

P checkpoint transitions explicitly identify the preceding and succeeding published checkpoints. Additions, withdrawals and public corrections are separately typed, each with its own quantity, evidence and publication provenance. Original totals and transition history are preserved without silent rewriting or netting. Unsupported transition quantities and unexplained portions remain unknown; incident contributions are not inferred to balance arithmetic.

Exact fields/types, IDs, ordering, direction semantics, aggregate-component treatment, contribution/publication links, unknown representation and validation remain open. No historical P reconstruction or production change is authorized.


## Decision 39 — unresolved issue and blocker records

**Status:** APPROVED (21 December 2026).

A dedicated issue register records unresolved cases and migration blockers with stable IDs, affected-record references, the precise unknown, materiality and gate impact, evidence and next action where known, and an auditable resolution history including actor, time and evidence. Issue history is retained even when later reports omit an issue.

Exact fields/types, IDs, categories, status transitions, authority/time, cardinality, evidence/action links, resolution/supersession and validation remain open. No existing issue is resolved and no adjudication or production change is authorized.


## Decision 40 — legacy mapping and exception records

**Status:** APPROVED (21 December 2026).

Legacy values remain exactly preserved. Separate mapping/exception records identify the exact source snapshot, file, field and original value, and store any proposed v2 mapping with evidence and rationale. Statuses are `confirmed`, `provisional`, `blocked` and `unmapped`. Mapping changes and reviewer decisions retain auditable history; unresolved mappings remain exceptions rather than being forced into a v2 category.

Exact fields/types, IDs, source pins, evidence/rationale, transitions, reviewer requirements, history, reporting and validation remain open. No existing row is mapped and no production change is authorized.


## Decision 41 — migration reconciliation records

**Status:** APPROVED (21 December 2026).

Migration reconciliation is represented by a durable, independently reviewable record with exact source/target pins, record-level identity links, record-count and D reconciliation, separately evidenced D/A/P results, a visible mismatch register, validation/dry-run links, and reviewer findings and approval evidence distinct from release authorization. No balancing arithmetic or silent correction is allowed; unresolved mismatches may block migration.

Exact schemas, matching rules, thresholds, mismatch handling, reviewer requirements, approval evidence and validation remain open. No migration or certification is performed or authorized.


## Decision 42 — independent review and sign-off records

**Status:** APPROVED (21 December 2026).

Independent review/sign-off is represented separately from release authorization. The record captures reviewer identity, qualification and independence; exact reviewed artifacts and pins; findings, severity, evidence and disposition; acceptance/rejection/conditional acceptance; authority and approval time; and material changes that invalidate prior sign-off.

Exact schema, reviewer criteria, finding taxonomy, transitions, authority, timestamp precision, invalidation, history and validation remain open. No review or release is performed or authorized.
