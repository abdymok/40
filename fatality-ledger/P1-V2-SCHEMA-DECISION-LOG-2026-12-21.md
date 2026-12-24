# P1 v2 schema-design decision log

**Status:** Active schema-design decisions; separate from the approved migration-contract decision log.  
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Related proposal:** `P1-SCHEMA-V2-DESIGN-RECONCILED-PROPOSED-2026-12-21.md`

This log records explicit maintainer decisions on technical schema choices. Approval of a design choice does not approve the complete schema, production sidecars, canonical data edits, migration, validators, merge or publication. Those remain separate gates.

## Decision 1 — authoritative scope-decision history

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Store scope-decision history in an append-only JSONL sidecar at the proposed path `fatality-ledger/scope_decisions.jsonl`. This sidecar is the authoritative history. Each incident record carries a pointer to its current decision (proposed field `scope_adjudication.current_decision_id`) and a readable current allocation projection (proposed field `scope_adjudication.allocations` and associated status/coverage fields).

**Rules:**
- A decision receives a stable unique ID and records its incident ID, decision timestamp, rationale, evidence references and, when applicable, the ID of the decision it supersedes.
- Existing decisions are never edited in place or deleted. A revised adjudication is a new appended decision.
- The incident-level current pointer and allocation projection are a convenient current view, not a competing authority. They must correspond exactly to the referenced current decision.
- Validators must check unique IDs, incident references, supersedes-chain integrity, and agreement between the incident projection and the authoritative decision record.
- No decision, allocation or identity may be inferred merely to complete a record; the approved migration prohibitions continue to apply.

**Scope boundary:** This approves the storage architecture only. The exact JSON property names, record schema, identifier format, validation details and final path remain subject to approval of the complete schema. No production `scope_decisions.jsonl` file, canonical incident-field change, validator or migration is authorized by this decision.


## Decision 2 — incomplete allocation representation

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** A complete adjudication must account for all documented deaths (D) through explicit accepted, excluded and pending allocations whose quantities sum exactly to D. An incomplete adjudication records only supported allocations and exposes the remaining quantity as `unallocated_quantity`.

**Rules:**
- `unallocated_quantity` is a derived remainder when allocation coverage is incomplete; it is not a disposition.
- Unallocated quantity is neither accepted, excluded nor pending. It must not be silently assigned to any disposition to make the arithmetic appear complete.
- Allocated quantities may not exceed D. Complete coverage must sum exactly to D; incomplete coverage must expose the remainder explicitly.
- Unallocated, pending and excluded quantities do not contribute to A. A includes only explicitly accepted quantities in valid current adjudications.
- Validators must enforce the arithmetic and preserve the distinction between incomplete coverage and an explicit pending allocation.

**Scope boundary:** This approves the logical semantics only. Exact field names, requiredness, validation implementation and production migration remain subject to complete schema approval and later gates. No canonical records or validators are changed by this decision.



## Decision 3 — historical P checkpoint representation

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Keep the historical checkpoint's actual published P total and publication provenance distinct from the checkpoint's incident-level composition. The checkpoint preserves the number actually published, its publication date/time, publication evidence and any documented aggregate carry-forward. Composition records incident-level contributions only where supported and explicitly preserves aggregate/unallocated or otherwise unreconciled components.

**Rules:**
- The displayed checkpoint total is a historical publication fact; incomplete reconstruction of its composition does not erase, revise or reduce that total.
- Record incident-level contributions only where evidence supports membership and quantity.
- Preserve aggregate carry-forward where documented. If the opening composition is unknown, do not fabricate a zero carry-forward.
- Retain aggregate/unallocated or unreconciled components explicitly; do not force them into incident-level records or infer membership from arithmetic differences.
- A fully reconciled checkpoint must satisfy its documented arithmetic. A partially reconciled or legacy-unallocated checkpoint retains the actual displayed total and states the limits of its composition.
- Current A, current D, or a later incident adjudication must never be used to reconstruct or rewrite historical P membership.

**Scope boundary:** This approves the logical separation of checkpoint facts and checkpoint composition only. Exact record shape, field names, reconciliation states and sidecar implementation remain subject to complete schema approval. No production checkpoint file, historical P rewrite, validator, migration or publication is authorized.


## Decision 4 — P contribution granularity

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Record both checkpoint-specific incremental contribution and cumulative incident-level membership at each historical P checkpoint, with distinct explicit semantics and evidence links.

**Rules:**
- An incremental contribution records the amount attributable to the incident at that checkpoint as a new addition to P.
- Cumulative incident-level membership records the amount from that incident included in P by that checkpoint.
- These measures are not interchangeable. Cumulative membership must never be summed as though it were a new increment.
- Do not infer an increment from a cumulative total unless source evidence supports that increment.
- Preserve aggregate/unallocated or unreconciled components separately whenever incident-level attribution is unsupported.
- Link each recorded measure to its checkpoint and supporting evidence; preserve the historical checkpoint total independently under approved Decision 3.

**Scope boundary:** This approves the semantic distinction and requirement to record both measures. Exact field names, record layout, reconciliation rules and implementation remain subject to complete schema approval. No production checkpoint file, historical P rewrite, validator, migration or publication is authorized.

## Decision 5 — reassessment and public correction

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Model reassessment and public correction as separate, linkable event types.

**Rules:**
- A **reassessment** records an internal change to an incident's evidence, classification or accepted allocation. It does not by itself change any previously published P checkpoint.
- A **public correction** explicitly corrects a previously published figure, links to the original checkpoint, and records the reason and the change.
- A reassessment may provide the basis for a public correction, but it does not automatically trigger one.
- Historical P remains the amount actually published at each checkpoint. Any correction must be explicit, attributable and auditable; it must not silently rewrite the original publication record.
- The exact event fields, linkage structure and implementation remain subject to complete schema approval.

**Scope boundary:** This approves the conceptual separation and linkage of the two event types only. No production reassessment or correction records, checkpoint edits, validator, migration, merge or publication are authorized.

## Decision 6 — timing cohort representation and precision

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Store timing cohorts in a separate sidecar rather than embedding them in incident records.

**Rules:**
- Store timestamps in ISO 8601 with explicit timezone offsets when the source supports that precision.
- Preserve the source's original wording and precision; do not manufacture precision or convert a date-only source into an invented time.
- Distinguish **event time**, **source-publication time** and **ledger-recording time**. They are separate temporal facts and must not be substituted for one another.
- Preserve source provenance for each timing assertion and allow multiple timing cohorts/intervals to be associated with an incident without bloating or ambiguating the core incident record.
- The exact sidecar record fields, interval semantics and validation remain subject to complete schema approval.

**Scope boundary:** This approves the sidecar location and timing principles only. No production sidecar, incident edits, validators, migration, merge or publication are authorized.

## Decision 7 — revision normalization vocabulary and audit gate

**Status:** APPROACH APPROVED; VOCABULARY PROVISIONAL PENDING CROSS-REFERENCE AUDIT  
**Approved:** 21 December 2026  
**Decision:** Adopt a controlled candidate vocabulary for revision normalization, but do not finalize the vocabulary or assign categories to individual historical rows until the complete cross-reference audit has been performed and reviewed.

**Candidate vocabulary:**
- `count_increase`
- `count_decrease`
- `event_date_correction`
- `source_correction`
- `scope_reassessment`
- `publication_correction`
- `other_documented`
- `unclassified`

**Mandatory audit and classification rules:**
- Cross-reference all **69 non-initial implicit revision rows** to their source records and supporting evidence.
- Separately cross-reference all **nine typed event-date corrections**; do not fold them into the 69-row set or assume the two populations are interchangeable.
- Assign a category only where the source record and evidence support what the revision actually represents.
- Never infer a revision type from a numerical increase or decrease alone.
- Use `unclassified` and flag the row for review where evidence does not support a category. Do not force a mapping merely to complete the table.
- Record the mapping, evidence reference, rationale and unresolved status for each row; retain the original legacy representation and provenance.
- The vocabulary remains provisional until the cross-reference audit is complete, exceptions are documented, and the result is reviewed and separately approved.

**Scope boundary:** This approves the candidate vocabulary and the audit-first approach only. It does not approve any individual row classification, change to canonical revision data, validator, migration, merge or publication.

## Decision 8 — schema versioning, compatibility and rollback

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Keep v1 operational and unchanged during migration preparation; introduce v2 as an explicitly versioned schema with separate validators; use a parallel-validation transition; and require uniquely identified, source-pinned, reversible migrations with tested rollback.

**Rules:**
- Do not alter the meaning of v1 fields or records silently. Preserve v1 as the reference representation throughout migration preparation.
- Introduce v2 explicitly, with its own schema version and validators.
- Run v1 and v2 validation in parallel during migration and the transition period. The exact duration and retirement criteria must be documented in the migration plan.
- Assign every migration a unique migration ID and record the exact source commit (and relevant source artifact identities) from which it was performed.
- Make migration steps reversible, preserve the source snapshot, and test rollback before any production migration.
- Do not retire v1 validation until independent D/A/P reconciliation is complete and the maintainer has explicitly approved that retirement.
- Any compatibility exceptions or records that cannot be represented without inference must be reported, not silently coerced.

**Scope boundary:** This approves the versioning and compatibility principles only. Exact version identifiers, parallel-validation duration, migration-ID format, rollback mechanics and retirement criteria must be specified in the migration plan. No schema implementation, validator change, migration, merge or publication is authorized.

## Decision 9 — fatality identity and count-based cohorts

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** Assign fatality-unit IDs only to independently identifiable individual deaths supported by evidence. Represent group-reported or count-based populations with cohort IDs, not synthetic person IDs.

**Rules:**
- An individual fatality-unit ID requires evidence sufficient to identify that death as an individual unit. A reported number alone does not authorize creation of person-level identities.
- A cohort may carry a supported count even where no individual identities are available.
- Where evidence identifies some individuals within a reported group but not others, represent the supported individuals separately and retain the unidentifiable remainder as a count-based cohort. Ensure the same death is not represented in both.
- Never split, merge or redistribute cohorts without documented evidence and an auditable reassessment.
- Preserve source-reported counts and their provenance separately from independently verified individual identities.
- Do not infer identities, cohort membership or equivalence merely to make totals reconcile.
- Exact ID formats, cohort linkage and validation mechanics remain subject to complete schema approval.

**Scope boundary:** This approves the identity and cohort principles only. It does not authorize creation or reassignment of production IDs, cohort edits, validator changes, migration, merge or publication.

## Decision 10 — A calculation and certification

**Status:** APPROVED  
**Approved:** 21 December 2026  
**Decision:** A is the sum of explicitly accepted quantities in valid current adjudications only. The accepted total and its certification status must be reported separately.

**Rules:**
- Explicitly accepted quantities contribute to A.
- Excluded quantities do not contribute to A.
- Pending quantities do not contribute to A.
- Unallocated quantities do not contribute to A.
- An incomplete adjudication may contribute its explicitly accepted portion, but its incompleteness must remain visible. This does not make the overall A total fully certified.
- Do not imply that an incomplete or partially reconciled A is certified. State its limitations and status clearly.
- Label A **certified** only after all required adjudications, source reviews, arithmetic checks and validation gates have passed.
- Certification must be a distinct status, not inferred merely from the existence of a numeric A value or from successful arithmetic alone.

**Scope boundary:** This approves the calculation and certification principles only. It does not authorize production recalculation, migration, validator changes, exports, publication, merge or release.



## Decision 11 — record envelope and identifier policy

**Status:** APPROVED (21 December 2026).

**Decision:** Adopt explicit record typing/versioning and opaque, stable identifiers for new v2 records.

- Every v2 record carries `schema_version` and `record_type`, including records in separate JSONL sidecars.
- New v2 records use opaque, stable, type-prefixed UUID identifiers (examples: `sdec_`, `coh_`, `pchk_`). The full prefix registry and exact encoding remain field-level specification work.
- Preserve existing incident IDs and source IDs exactly; do not renumber or regenerate them.
- Never derive IDs from names, dates, row order, reported counts or inferred identity.
- Referenced record IDs remain stable. Corrections and reassessments create new records rather than replacing historical records.
- Migration runs use the same opaque unique-ID principle; exact source commit and artifact hashes are separate provenance fields.

**Scope boundary:** This approves the principles only, not exact JSON schemas, the complete prefix registry, production record creation, migration IDs or migration implementation. No canonical data, schema, validator, sidecar, migration, merge or publication is authorized.

## Remaining schema decisions

No additional policy decision is currently awaiting a yes/no ruling: Decisions 1–10 above are recorded as approved, with Decision 7 explicitly limited to its approved audit-first approach and provisional vocabulary.

This does **not** mean the complete schema is finished. Field-level structures, exact property names and types, nullability, identifier formats, enum finalization, cross-record relationships, validation algorithms and compatibility mechanics remain specification work. They must be documented and reviewed before the complete schema can be presented for approval.

**Next gate:** complete the field-level schema specification and its independent completeness review. The reconciled schema remains a proposal; no implementation, migration, validator change, merge or publication is authorized.


## Decision 12 — evidence and source-reference contract

**Status:** APPROVED (21 December 2026).

**Decision:** Adopt stable, provenance-preserving source references and claim-level evidence links for v2.

- Every source has a stable source ID. Preserve existing source IDs exactly; do not regenerate or renumber them.
- Preserve original URLs and available publisher, publication-date, retrieval and archive/snapshot metadata. Unknown metadata remains unknown; never fabricate it.
- Preserve source wording and source-reported quantities separately from project D, scope adjudication, accepted allocations and P membership.
- Every scope decision and allocation links to the evidence supporting it. References identify the particular claim, quantity, identity, date or attribution supported, not merely a general article.
- Conflicting sources remain separately visible and attributable. Do not silently select, average or manufacture consensus; resolving a conflict requires an explicit reasoned decision with evidence references.
- A source reference is provenance, not automatic truth or acceptance. Repetition or source count alone is not claim-level assessment.

**Scope boundary:** This approves the principles only. It does not authorize source re-review, changes to source records, new production IDs, adjudication, schema implementation, migration, validators, merge or publication. Exact source-record fields, claim/evidence-link structure and validation rules remain field-level specification work.


## Decision 13 — fatality-unit and count-cohort semantics

**Status:** APPROVED (21 December 2026).

**Decision:** Use evidence-backed individual fatality units and count cohorts for deaths whose individual identities are not established.

- Create an individual fatality unit only when evidence independently supports the identity.
- Represent source-reported groups without individually established members as count cohorts; never invent person-level IDs.
- If some individuals are identified and a remainder is not, represent the identified units separately and the remainder as a cohort, with no overlap.
- Enforce that a death cannot be counted both as an individual unit and inside a cohort.
- Cohort splits, merges or redistributions require new evidence and an explicit append-only reassessment preserving prior state and lineage.
- Keep source-reported group counts distinct from independently verified individual identities.

**Scope boundary:** This approves principles only. Exact record fields, identity thresholds, overlap/lineage algorithms and validators remain field-level specification work. No production record or ID creation/change, source re-review, schema implementation, migration, validators, merge or publication is authorized.


## Decision 14 — scope-decision and allocation state machine

**Status:** APPROVED (21 December 2026).

**Decision:** Adopt explicit, constrained states and allocation arithmetic for current scope adjudication.

- `not_assessed` has no allocations and asserts no adjudication.
- `pending` may contain any supported accepted, excluded and/or pending allocations; coverage may be complete or incomplete, and unresolved status remains visible.
- `adjudicated` records an explicit reasoned adjudication; coverage may still be incomplete, which must remain visible.
- Allocation quantities are positive integers; zero-quantity allocations are prohibited. Absence of a disposition is represented by no allocation for it.
- Complete coverage requires accepted + excluded + pending quantities to equal D exactly.
- Incomplete coverage requires allocated quantities not to exceed D and exposes positive derived `unallocated_quantity` = D minus allocated quantities. Unallocated is not a disposition and contributes neither to A nor to exclusion.
- An incomplete adjudication may contribute its explicit accepted portion to A, but does not establish A certification.
- Revised decisions explicitly supersede prior decisions; the append-only chain must not branch or cycle, and no prior decision is silently replaced.
- The incident's current pointer and readable allocation projection must exactly match the authoritative decision record.

**Scope boundary:** This approves policy principles only. Exact JSON shapes, enum constraints, supersession algorithm, arithmetic implementation and validation rules remain field-level specification work. No production adjudication/allocation, canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 15 — P checkpoint and contribution model

**Status:** APPROVED (21 December 2026).

**Decision:** Preserve the public-minimum history as a record of what was actually published, while separating supported incident composition from aggregate or unreconciled composition.

- Each P checkpoint preserves the actual published total, publication date/time at available precision and supporting publication evidence.
- Incident-level membership is recorded only where evidence supports that specific checkpoint.
- Checkpoint-specific incremental contributions and cumulative incident-level membership are distinct. Cumulative membership is never summed as new additions.
- Aggregate, unallocated or unreconciled components remain separate where incident membership is unknown; no attribution is invented to complete a composition.
- Withdrawals and public corrections are explicitly typed and evidenced, not silently netted into additions or used to rewrite the original checkpoint.
- The published checkpoint total remains intact even when its composition is only partially reconciled.
- P membership is never inferred from D, A, event dates, arithmetic residuals or current incident status.

**Scope boundary:** Principles only. Exact fields, transition semantics and validators remain field-level specification work. This decision does not change or certify historical checkpoint values or memberships and authorizes no canonical data change, schema implementation, migration, validator change, merge or publication.


## Decision 16 — P checkpoint transitions, withdrawals and corrections

**Status:** APPROVED (21 December 2026).

**Decision:** Preserve publication history immutably and represent later changes through explicit, evidenced records.

- A published checkpoint is immutable; each later publication creates a new checkpoint.
- Additions and withdrawals are explicit, separately typed and evidenced transitions between identified checkpoints.
- A correction to a previously published P figure is a distinct linked correction record. The original checkpoint and original published figure remain preserved; the correction and corrected publication are recorded separately.
- Every transition identifies its source checkpoint, resulting checkpoint and supporting evidence.
- Internal incident reassessment does not automatically change P. A public correction requires an explicit publication decision and its own evidence trail.
- If a transition or bridge cannot be reconciled, preserve actual published figures and flag the unresolved bridge; do not force arithmetic agreement or invent missing components.

**Scope boundary:** Principles only. Exact event types, fields, links, ordering, arithmetic and validators remain field-level specification work. No historical P checkpoint, transition, figure or membership is changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 17 — publication evidence, provenance and checkpoint reproducibility

**Status:** APPROVED (21 December 2026).

**Decision:** Preserve the source publication as evidence for each historical P checkpoint and make reproducibility limitations explicit.

- Every P checkpoint links to the exact publication or archived evidence supporting its published figure.
- Preserve original URL, publisher, publication timestamp and retrieval/archive details where available.
- Preserve the publication's actual wording and figure, not only a normalized ledger number.
- Missing or inaccessible evidence/metadata remain explicit limitations; never fabricate archive, timestamp, publisher or source details.
- Reproduce a checkpoint from preserved evidence and recorded composition to the extent supported.
- Incomplete reproduction or composition is explicitly labelled. Reconstructed composition does not silently become authoritative or replace the actual published checkpoint fact.

**Scope boundary:** Principles only. Exact evidence fields, archive identifiers, snapshot/hash requirements, retrieval metadata and reproducibility tests remain field-level specification work. No historical P checkpoint or evidence record is changed or certified. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 18 — timing and chronology semantics

**Status:** APPROVED (21 December 2026).

**Decision:** Keep distinct temporal facts distinct and preserve the precision and uncertainty of their sources.

- Event time, source-publication time, retrieval time, ledger-recording time and P publication-checkpoint time are separate facts.
- Preserve source precision: date-only remains date-only; do not manufacture a time or greater precision.
- Preserve explicit timezone offsets where supported; never presume a missing timezone is local time or UTC.
- Date/time corrections are auditable revisions preserving the original value and provenance.
- Conflicting timestamps remain separately attributable until explicitly and reasonably reconciled; no averaging, silent selection or manufactured consensus.
- Chronological order alone never establishes fatality identity, incident attribution, scope acceptance or P checkpoint membership.

**Scope boundary:** Principles only. Exact fields, precision/offset representation, interval conventions, correction links and validators remain field-level specification work. No existing date/time, attribution, adjudication or P membership is changed. No canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 19 — revision, correction and supersession taxonomy

**Status:** APPROVED (21 December 2026).

**Decision:** Keep distinct revision causes and preserve every prior state with its evidence.

- Distinguish source corrections, event-date corrections, documented count increases, documented count decreases, scope reassessments and public-minimum publication corrections.
- Supersession is an explicit relationship between immutable records, not a revision type that erases an earlier record.
- Preserve original and revised values/states, reason, supporting evidence and ledger-recording time at available precision. Retain legacy revision objects and provenance alongside any v2 annotation.
- Use `unclassified` when evidence does not support a specific normalized kind.
- Never infer revision type from numerical direction or size alone; the evidence must establish what changed.
- Do not map the 69 non-initial implicit revision rows or the nine separately typed event-date corrections until each is cross-referenced to source records and evidence. The nine typed corrections remain separate from the 69 rows.

**Scope boundary:** Principles only. Exact annotation fields, final enum vocabulary, row-level mapping and validation remain open; candidate vocabulary remains provisional pending the source crosswalk. No legacy row is reclassified, and no source re-review, canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 20 — A calculation and certification state machine

**Status:** APPROVED (21 December 2026).

**Decision:** Keep the numeric accepted total distinct from its finite certification state.

- `not_calculated`: no current A total has been calculated.
- `provisional`: a numeric A exists from explicitly accepted quantities in valid current adjudications, but certification gates remain incomplete.
- `blocked`: a numeric A exists, but identified unresolved issues prevent certification; blockers must be listed.
- `certified`: all certification gates have passed for a precisely identified, source-pinned dataset.
- Certification requires complete current adjudication of the defined in-scope incident universe; no unresolved scope, identity or incident-attribution issue capable of changing A; completion of required source reviews and documented dispositions of material conflicts; passing allocation arithmetic and cross-record integrity checks; independent D/A reconciliation; and a certification record identifying the dataset/source commit, review evidence, validation results, date and approving authority.
- A numeric A may exist without certification. A green structural validator alone is insufficient.
- Any subsequent material change requires a new certification assessment; certification is not silently inherited.

**Scope boundary:** Policy only. Exact certification record fields, universe definition and validation mechanics remain field-level specification work. No A recalculation or certification, canonical data change, schema implementation, migration, validator change, merge or publication is authorized.


## Decision 21 — scope-decision and allocation record contract

**Status:** APPROVED (21 December 2026).

The maintainer approved this proposed field-level contract:

- The authoritative history is append-only `fatality-ledger/scope_decisions.jsonl`.
- A scope-decision record requires `schema_version` (explicit v2), `record_type=scope_decision`, stable opaque `decision_id` (`sdec_` UUID), existing `incident_id`, `status` (`pending` or `adjudicated`), `allocation_coverage` (`complete` or `incomplete`), `documented_deaths_at_decision` (D snapshot with evidence-ledger provenance), `decided_at`, required `rationale`, claim-relevant `evidence_refs`, and an `allocations` array. `supersedes_decision_id` is optional. `not_assessed` is represented by no decision record.
- Each allocation requires stable opaque `allocation_id` (`alloc_` UUID), `disposition` (`accepted`, `excluded`, `pending`), positive integer `quantity`, explanatory `basis` and supporting `evidence_refs`. Identity links use evidence-supported fatality-unit IDs or a count-cohort ID; no synthetic identities or overlapping individual/cohort representation.
- Complete allocations sum exactly to D. Incomplete allocations cannot exceed D; `unallocated_quantity` is derived, never independently entered.
- A sums accepted quantities in valid current decisions only. The incident's current pointer and readable projection must match the authoritative record. Supersession chains must be unique, acyclic and unbranched.
- The D snapshot must be traceable to its corresponding evidence-ledger state/revision. If provenance is unavailable, it remains unknown; it is never reconstructed by guesswork.

**Scope boundary:** Contract approval only. JSON Schema syntax, serialization details and remaining edge-case validation belong in the complete specification. No production record/ID/sidecar, canonical data change, validator implementation, migration, merge or publication is authorized.


## Decision 22 — fatality-unit and count-cohort record contract

**Status:** APPROVED (21 December 2026).

The maintainer approved:

- An individual `fatality_unit` represents one death only when evidence independently supports that individual fatality. It has the v2 record envelope, stable opaque type-prefixed UUID ID (`funit_`), existing incident reference and claim-relevant evidence references. A public name or other identifying personal detail is not required.
- A `count_cohort` represents a supported group quantity where individual identities are not independently established. It has the v2 record envelope, stable opaque `coh_` UUID ID, existing incident reference, positive integer quantity, supporting evidence and documented source/count basis.
- No death may overlap between an individual unit and a cohort.
- Partial identification is represented as separate evidence-supported individual units plus a cohort for the supported unidentified remainder, without overlap.
- Cohort splitting, merging or redistribution requires new evidence and an explicit append-only reassessment preserving prior records and lineage.

**Scope boundary:** Principles approved; exact JSON fields, identity threshold, cohort basis vocabulary, allocation-reference cardinality, lineage representation and validation remain specification work. No production records or IDs, canonical data changes, implementation, migration, validator changes, merge or publication are authorized.


## Decision 23 — claim-level evidence model

**Status:** APPROVED (21 December 2026).

The maintainer approved:

- A source may support multiple distinct claims; it is not one undifferentiated evidence assertion.
- Each claim identifies the specific proposition supported, such as a death, quantity, identity, event date, incident attribution or another material fact.
- Claim-to-source links identify the relevant passage, statement or source location where available. Missing precision remains unknown rather than fabricated.
- Conflicting claims remain separately visible and attributable. No silent selection, averaging or manufactured consensus.
- A source record or source count alone does not establish claim truth, sufficiency or acceptance.
- Scope decisions, fatality units, count cohorts and other adjudication records link to the claim-level evidence relevant to their conclusions.
- Evidence references resolve to preserved source records; unresolved references remain explicit and are not replaced by invented evidence.

**Scope boundary:** Principles approved; exact claim fields, IDs, source-location representation, claim status vocabulary, link structure, conflict-resolution workflow and validation remain specification work. No production claim records, source changes, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## Decision 24 — source preservation and version history

**Status:** APPROVED (21 December 2026).

The maintainer approved:

- Preserve original source records, URLs and available publisher, publication, retrieval and archive metadata.
- Once referenced, a source record is not silently overwritten or erased. Corrections create auditable new versions linked to the prior version.
- Preserve archived copies/snapshots where available; record hashes and retrieval details only where actually obtained and technically supported. Never fabricate them.
- Distinguish inaccessibility, removal or later modification from withdrawal, retraction or disproof.
- Historical claims and decisions remain resolvable to the exact source version used at the time.
- Later corrections or retractions are new source/version facts that may prompt reassessment; they do not silently rewrite prior evidence or automatically alter adjudications or P checkpoints.

**Scope boundary:** Principles approved; exact version fields and IDs, hash/content-addressing rules, snapshot storage, source-state vocabulary, correction/retraction links and validation remain specification work. No source re-review or source-record changes, production versions/snapshots, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## Decision 25 — explicit source and claim status

**Status:** APPROVED (21 December 2026).

The maintainer approved separate source and claim status semantics.

**Source conditions:** distinguish `available`, `inaccessible`, `removed`, `corrected`, `retracted` and `archived`. These conditions are not interchangeable. More than one may apply: for example, an archived copy may exist while the publisher's source is inaccessible. Archival preservation does not itself establish reliability.

**Claim assessments:** distinguish `supported`, `disputed`, `superseded` and `unresolved`. Supersession explicitly links a later claim and preserves the earlier claim historically.

A source's status does not mechanically determine the status of every claim linked to it. Correction, inaccessibility, removal or retraction may prompt reassessment but does not automatically accept or invalidate claims. Accessibility and repetition alone do not establish support.

Claim/source status changes must be explicit, evidence-based, reasoned and auditable, preserving prior states. No silent changes or automatic claim acceptance/rejection based only on source status.

**Scope boundary:** Status semantics approved; exact enums, transitions, timestamps, actor/rationale fields, multi-condition representation, reassessment links and validation remain specification work. No existing records reclassified, production records/adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


## Decision 26 — evidence assessment and adjudication boundaries

**Status:** APPROVED (21 December 2026).

The maintainer approved:

- Evidence claims and assessments describe what sources support, dispute or leave unresolved; they do not allocate deaths to accepted, excluded or pending scope.
- A supported claim does not automatically change A or P.
- Acceptance into A requires an explicit current scope decision under the approved allocation rules, linked to relevant claim-level evidence.
- Disputed and unresolved claims remain visible and cannot silently become accepted evidence or allocations.
- Every accepted allocation traces through its scope decision to supporting claims and preserved source versions.
- Claim reassessment may prompt a separate adjudication but does not itself alter allocations, A or historical P. Public correction remains a distinct explicit operation.
- Evidence assessment cannot bypass incomplete coverage, unresolved attribution, identity/cohort constraints or other adjudication requirements.

**Scope boundary:** Separation and traceability principles approved; exact linkage fields, evidence sufficiency criteria, reassessment triggers/workflow and validation remain specification work. No claims reassessed, allocations/A/P changed, production records, canonical data, implementation, migration, validators, merge or publication are authorized.


## Decision 27 — unresolved-case and migration-blocker register

**Status:** APPROVED (21 December 2026).

The maintainer approved:

- Explicit unresolved-case records identify the affected incident, claim, source, fatality unit, count cohort, allocation, P checkpoint, migration mapping or other relevant record.
- Each issue records what is unknown or conflicting, why it matters, available evidence, and what evidence or action could resolve it. Unknowns are not filled by inference.
- Certification impact is explicit: blocking, potentially material pending assessment, or not blocking, with rationale and reference to the relevant gate. The record distinguishes A-certification blockers from issues that do not affect certification; not every open issue blocks A, and non-blocking status requires justification.
- An issue remains visible until explicit, reasoned, evidence-linked resolution. Resolution preserves the original issue and links the resolution, evidence and any resulting reassessment or correction; no silent closure or deletion.
- Migration stops and flags cases where a required mapping or conclusion would depend on guesswork or a prohibited inference, including identity, attribution, allocation, revision classification or historical P membership.
- A blocker record is not an adjudication and does not itself change D, A, P, scope decisions or publication history.

**Scope boundary:** Principles approved; exact fields/IDs, status and impact vocabularies, resolution links, gate mapping, ownership/review workflow, closure criteria and validation remain specification work. No existing issue is reclassified/resolved; no production records, adjudications, canonical data, implementation, migration, validators, merge or publication are authorized.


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

Approved distinct timing assertions for event time, source-publication time, retrieval/observation time, ledger-recording time and public P-checkpoint time. Assertions link to the applicable incident, fatality unit, cohort, source/source version or decision. Preserve the precision actually supported; date-only evidence remains date-only, and timezone offsets are stored only when supported. Keep conflicting assertions separately attributable until explicit reconciliation. Corrections append a new assertion and preserve earlier values and provenance.

Exact fields/types, identifiers, point/interval semantics, interval boundaries, temporal-role vocabulary, source locator requirements, unknown representation, conflict resolution, correction lineage and validation remain open. No retrospective inference, production timing records, chronology or D/A/P changes, canonical-data changes, implementation, migration, validator changes, merge or publication are authorized.


## Decision 38 — P checkpoint transition records

**Status:** APPROVED (21 December 2026).

Approved explicit records for transitions between a preceding and succeeding published P checkpoint. Additions, withdrawals and public corrections are distinct transition types; each carries its own quantity, evidence and publication provenance. Original published totals and transition history remain preserved; no silent rewriting or netting is allowed. Transitions may remain partly or wholly unexplained where evidence is insufficient, and incident contributions must not be invented to balance arithmetic.

Exact record types/fields, IDs, ordering, direction/quantity semantics, aggregate-component handling, contribution/publication links, unknown representation and validation remain open. No historical P reconstruction/certification, published-total changes, production records, canonical-data changes, implementation, migration, validator changes, merge or publication are authorized.


## Decision 39 — unresolved issue and blocker records

**Status:** APPROVED (21 December 2026).

Approved a dedicated auditable issue register for unresolved cases and migration blockers. Each issue has a stable ID, affected-record references, a precise statement of the unknown, materiality and gate impact (including whether it blocks A, migration, validation or release), evidence and next action where known, and a preserved resolution history identifying who resolved it, when and on what evidence. Issues are not erased because later reports omit them.

Exact fields/types, ID rules, category/status vocabulary and transitions, actor/authority/time, reference cardinality, evidence/action links, resolution/supersession semantics, current projection and validation remain open. This does not resolve existing issues or change adjudications, A/D/P, canonical data, migration, implementation, validators, merge or publication.


## Decision 40 — legacy mapping and exception records

**Status:** APPROVED (21 December 2026).

Approved separate legacy-mapping/exception records. Preserve each original legacy value exactly; store any proposed v2 mapping separately and link it to the exact source snapshot, file, field and original value. Record supporting evidence and rationale. Use explicit statuses `confirmed`, `provisional`, `blocked` and `unmapped`. Preserve mapping changes and reviewer decisions as auditable history; unresolved mappings remain visible exceptions and are never silently forced into a v2 category.

Exact fields/types, IDs, source-pin granularity, evidence/rationale, status transitions, reviewer requirements, history/supersession, reporting and validation remain open. No existing legacy row is mapped, no legacy value or revision crosswalk is changed, and no migration, implementation, canonical-data/validator change, merge or publication is authorized.


## Decision 41 — migration reconciliation records

**Status:** APPROVED (21 December 2026).

Approved a durable, independently reviewable migration-reconciliation record containing exact source/target snapshot pins, record-level identity links, record-count and documented-death reconciliation, separately evidenced D/A/P results, an explicit mismatch register, validation and dry-run report links, and reviewer findings/approval evidence distinct from release authorization. Mismatches remain visible; no arithmetic balancing or silent correction is permitted.

Exact report schemas, matching rules, acceptance thresholds, mismatch taxonomy/treatment, reviewer qualification/fields, approval structure and validation remain open. This decision performs or certifies no migration, resolves no mismatch, certifies no A, reconstructs no P, and authorizes no implementation, canonical-data/validator change, merge, publication or release.


## Decision 42 — independent review and sign-off records

**Status:** APPROVED (21 December 2026).

Approved a distinct review/sign-off record capturing reviewer identity, qualification and independence from preparation/execution; exact reviewed artifacts and source/target pins; findings, severity, evidence and required disposition; explicit acceptance, rejection or conditional acceptance; authority and approval timestamp; material-change invalidation of prior sign-off; and release authorization separately from review sign-off.

Exact fields/schema, reviewer criteria, finding taxonomy/severity, disposition and approval transitions, authority, timestamp precision, invalidation rules, sign-off history and validation remain open. No review is conducted and no artifact, migration, implementation, A, P, canonical data, validator, merge, publication or release is approved by this decision.


## 11. Decision 129 — typed-reference rule approved

Decision 129 was approved by the maintainer on 21 December 2026. Fixed-target references use simple ID strings with strict namespace and record-family validation. Multi-target references and arrays spanning multiple families use typed objects containing exactly `record_type` and `record_id`. No mixed string/object representations or prefix-based type inference are allowed for multi-family fields. Publication-time source and claim-source-link references are fixed-target strings. This is approval for specification, reference-graph and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 133 — incident identity, matching, merging and splitting

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Incident identity is stable and independent of mutable descriptions or assessments. Similar dates, locations or descriptions do not automatically establish that reports concern the same incident. Identity matches, merges and splits require explicit evidence-linked decisions, rationale and qualitative confidence; unresolved alternatives remain visible. A proposed append-only `incident_identity_decision` record preserves predecessor and successor IDs, operation type, evidence, rationale, decision status and claim/evidence allocation. Merge and split lineage never deletes or overwrites predecessor records. Unallocated claims/evidence remain explicitly unallocated. No identity operation automatically changes D, A or P; any count effect requires separate explicit adjudication. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 133 — incident identity, matching, merging and splitting

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Incident identity is stable and independent of mutable descriptions or assessments. Similar dates, locations or descriptions do not automatically establish that reports concern the same incident. Identity matches, merges and splits require explicit evidence-linked decisions, rationale and qualitative confidence; unresolved alternatives remain visible. A proposed append-only `incident_identity_decision` record preserves predecessor and successor IDs, operation type, evidence, rationale, decision status and claim/evidence allocation. Merge and split lineage never deletes or overwrites predecessor records. Unallocated claims/evidence remain explicitly unallocated. No identity operation automatically changes D, A or P; any count effect requires separate explicit adjudication. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 134 — incident facts represented as atomic claims

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Use the existing `claim`, `claim_source_link` and `claim_assessment` families for incident facts; do not introduce a second mutable incident-fact model. Each independently assessable proposition is a separate claim linked to its incident and, where applicable, subject. Source-reported statements remain attributed evidence, not accepted facts by default. Contradictions remain visible as separate claims and assessments; no silent selection, averaging or narrative overwrite. Assessment history is append-only. Incident summaries are reproducible projections, never independent evidence. Correcting one proposition does not overwrite unrelated propositions. No claim or summary automatically changes D, A or P; scope and publication effects require separate explicit decisions. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 135 — event time and location precision

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Event occurrence time and location are atomic claims whose precision must not exceed the evidence. Event time is distinct from publication time, capture/retrieval time and assessment time. Date-only, approximate, interval-bounded and exact-time statements retain their original precision; no unsupported hour, minute, timezone, sequence or conversion is inferred. Where both a local expression and an evidenced timezone/offset exist, preserve the original expression and its explicit offset; any UTC projection is derived and traceable. Location claims retain evidenced granularity and source wording (for example, settlement, district, street, facility or coordinates). Do not infer a precise point from a broad place name or discard material precision through silent generalization. Conflicting claims remain separate and assessed. Derived time/location summaries are not independent evidence and do not automatically change incident identity, D, A or P. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 136 — incident attribution as a distinct claim

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Attribution is an atomic `incident_attribution` claim, separate from the source's wording, underlying evidence and project assessment. Preserve the attributed target and role exactly as stated. A stable target reference may be used only when an existing verified identity record resolves it; otherwise preserve the exact source label and unresolved reference. Record the basis/stance of the attribution (direct observation, official statement, eyewitness statement, analytical assessment, unverified allegation, denial or other) as descriptive provenance, never as proof. Competing attributions and denials remain separate claims, source links and assessments. Do not infer an actor from weapon type, direction, location, political context or circumstantial detail alone. Unknown remains unknown. Attribution does not automatically establish civilian/combatant status, scope eligibility, incident identity or D/A/P. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 137 — status evidence and project scope are separate

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Keep evidence about civilian/non-combatant status separate from project scope adjudication and D/A/P allocation. Status is an atomic, event-relevant claim with source links and explicit assessment. Source labels remain attributed statements, not accepted classifications. Preserve `civilian`, `combatant`, `other_non_combatant`, `unknown` and `disputed` only as descriptive conclusions supported by the evidence; unknown/disputed must not be forced into a binary outcome. Military affiliation, employment, reserve status, leave status, uniform, location or occupation alone does not mechanically determine status at the relevant event. Status at another time is not a substitute for status at the event. Scope eligibility is a separate explicit and reasoned scope decision; status claims and assessments do not automatically include or exclude a death. No status claim automatically changes D, A or P. Specification and fixture work only; no production, migration, validator deployment, merge or release is authorized.


## Decision 138 — scope adjudication and allocation integrity

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Scope adjudication and quantitative allocation are explicit, evidence-linked decisions, separate from source claims and status assessments. Each scope decision identifies its subject, applicable scope rule/version, disposition, evidence and rationale. Accepted, excluded, pending and indeterminate remain distinct. Every quantity allocation identifies its documented-death unit or aggregate unit, carries a positive integer quantity and an evidence-backed basis, and preserves its history. Complete allocation partitions reconcile exactly to D; incomplete partitions retain an explicit non-negative unallocated remainder. No forced balancing or invented identity is permitted. Reassessment, reversal and correction are append-only. A changes only through the accepted-allocation process and cannot silently rewrite D or historical/public P. Specification/fixture work only; no canonical data, production, migration, validator deployment, merge or release change is authorized.


## Decision 139 — D=0 requires a bounded evidence snapshot

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

D=0 is a substantive, scoped and time-bounded finding. It must never be inferred from an empty register, missing file, failed import or absence of recorded rows. A zero snapshot identifies scope, cutoff/as-of time, governing definition/version, sources and source versions reviewed, search/review coverage, inclusion/exclusion rules, unresolved limitations and assessment provenance; it records completion of the defined review and no qualifying documented-death units found within that boundary. Incomplete source coverage, unavailable sources, unresolved candidate deaths, unknown scope or incomplete review prevent definitive D=0; preserve incomplete/unknown/provisional state. The snapshot is reproducible and supersedable and makes no claim beyond its boundary. D=0 does not imply A=0 or P=0; each requires its own valid evidence and checkpoint. Specification/fixture work only; no canonical data or production changes are authorized.


## Decision 140 — P is an immutable dated public checkpoint

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

P is a dated public reporting checkpoint, not a value derived from D or A. Each checkpoint preserves the exact published minimum, as-of and publication times, publication reference, definition/scope, evidence basis and composition/attribution only to the degree known at that time. Unknown composition stays unknown; later evidence is not retroactively inserted into earlier checkpoints. Additions, withdrawals, corrections and reattributions are explicit append-only transitions linked to the preceding checkpoint, with reason, evidence, quantities and component-level effects. A zero-net reattribution still records both component changes. No transition overwrites history or manufactures P from D/A arithmetic. Injury counts are outside scope. Specification/fixture work only; no public output or production checkpoint is changed.


## Decision 141 — signed transition quantities and checkpoint arithmetic

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Use one signed-integer convention: positive adds to P; negative withdraws from P. Each transition records predecessor P, signed total delta and successor P, satisfying `successor_P = predecessor_P + total_delta` and `successor_P >= 0`. Where component composition is complete and known, component signed deltas sum exactly to the total delta. Where composition is partial/unknown, preserve known movements and an explicit unknown/unallocated component effect; do not claim full reconciliation. Reattribution records offsetting component movements and zero total delta where applicable. Quantities are integers; reject fractional, malformed, contradictory or overflowed arithmetic. No inference from D/A or silent historical rewrite. Specification/fixture work only; no public output or production checkpoint is changed.


## Decision 142 — transition identity, ordering and idempotency

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Every P transition has a globally unique immutable transition ID and an idempotency key scoped to its publication series and predecessor checkpoint. Replaying identical canonical content with the same key returns the original result without double application; reuse of a key with different content is a conflict. Each transition identifies one predecessor and one successor in one checkpoint series. Stale/missing predecessors, out-of-order application, duplicate application and concurrent competing successors are rejected or held for explicit reconciliation, never last-write-wins. Corrections are new transitions with explicit lineage, not mutation/reuse. Separate publication series may branch only with explicit series identity/scope and may not be silently combined into one history.


## Decision 143 — checkpoint publication and release controls

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Internal checkpoint validity is distinct from public-release authorization and publication. A valid checkpoint may remain internal. Public release requires explicit, attributable authorization bound to the exact checkpoint/version and release action. The release record identifies the publication series, exact checkpoint/version, artifact identity and release time. Draft, preview, test and staging artifacts cannot be labelled or represented as public releases. Failed or interrupted publication leaves the previous public release unchanged and cannot expose a partial successor. Corrections and retractions are explicit, authorized, append-only events linked to the affected release and any successor/corrective state; historical releases remain auditable. Publication is blocked when required evidence, validation, authorization or ledger-integrity gates fail. No current release is authorized by this decision.


## Decision 144 — atomic publication transaction and recovery

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Publication is a controlled transaction with a distinct prepared state and one externally visible commit point. Preparation, validation, authorization verification and staging do not alter the current public release. The successor becomes current only after the complete artifact and release record are durably committed and every required gate passes. A pre-commit failure leaves the prior release current. A post-commit failure is resolved by reading durable state, never by blind retry or guessed rollback. Retries are idempotent and bound to the same attempt, checkpoint, artifact identity and authorization. Recovery distinguishes not-started, prepared, committed and failed/aborted attempts; ambiguous outcomes are quarantined for explicit reconciliation. Corrections/retractions after commit are new authorized append-only events. No particular storage, hosting or transaction technology is mandated.


## Decision 145 — authorization validity, revocation and audit

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Authorization is evaluated for the exact release action, publication series, checkpoint/version and artifact identity under the policy in force at the commit point. An auditable verification record identifies the actor/authority, policy version, grant or authorization reference, verification time and outcome, without exposing secrets. Missing, expired, revoked, out-of-scope or unverifiable authorization before commit blocks publication. Later revocation or policy change does not rewrite the historical authorization state at commit; any response is a separate authorized review, correction or retraction. No permission is inferred from role names, prior approvals, operational access or authorization for another artifact/action. Identity provider, role hierarchy, quorum and separation-of-duties rules remain open.


## Decision 146 — canonical P-transition quantity and identity contract

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

The P-transition contract is consolidated as follows. The immutable transition identifier is `transition_id` with the `ptrans_` UUID namespace used in the tranche-2 field specification; the conflicting `ptr_` shorthand in the coverage matrix is corrected. Each transition identifies exactly one publication series, one predecessor checkpoint and one successor checkpoint. It carries an immutable globally unique transition ID and an idempotency key scoped to the publication series and predecessor checkpoint. Reuse of the same key with identical canonical content is an idempotent replay; reuse with different content is a conflict. A predecessor may have only one accepted successor in a series.

The transition's quantity is represented by `signed_total_delta` (integer), not the ambiguous non-negative `quantity` field in the earlier tranche-2 draft. Positive adds to P; negative withdraws; zero records no net total change and may represent reattribution only when offsetting component movements are explicitly evidenced. The successor checkpoint total must equal predecessor total plus the signed delta and remain non-negative. Component deltas sum exactly to the total only when composition is declared complete; otherwise preserve known component movements and an explicit unknown/unallocated residual without inventing a balancing amount. Transition kind is descriptive (`addition`, `withdrawal`, `reattribution`, `correction`) and must be consistent with signed total and component movements. Corrections use a new transition ID and idempotency key with explicit lineage; prior records are not mutated.

This transition record describes P history and does not itself authorize or publish a release. Decisions 143–145 govern release authorization, atomic commit, recovery and audit. The distinct append-only publication-attempt/authorization record contract must identify the exact transition/checkpoint/artifact, attempt state, authorization verification and durable commit outcome; it will be specified separately. The earlier `quantity` field and three-value transition enum are superseded by this decision. No P value or public release is changed.


## Decision 147 — append-only publication-attempt and authorization-verification record

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Publication execution is represented by a distinct append-only `publication_attempt` event record; a `p_transition` is not a publication attempt and cannot imply release. Each event has a unique `pubatt_` ID and references one stable attempt ID, publication series, exact checkpoint, optional P transition, exact artifact identity and SHA-256 digest. Events record the attempt state (`prepared`, `committed`, `failed`, `aborted`, `ambiguous`) and sequence/previous-event linkage; `not_started` is represented by the absence of a prepared event, not a fabricated record. State changes append a new event and never mutate prior events. An ambiguous outcome is quarantined for explicit reconciliation, never guessed.

Authorization verification is bound to the exact action, series, checkpoint/version and artifact identity/digest. The immutable verification object records actor/authority reference, policy version, authorization/grant reference, verification time and outcome (`authorized`, `denied`, `expired`, `revoked`, `out_of_scope`, `unverifiable`). It contains no credential, token, secret or private key. Missing, invalid or non-authorizing verification blocks commit. A committed event records the durable release identity and commit time; a failed/pre-commit event cannot change the current public pointer. Recovery reads durable state before any retry; retries use the same attempt identity and idempotency context. Corrections and retractions are separate authorized append-only events.

This record defines audit evidence and state transitions, not the identity provider, role hierarchy, quorum, separation-of-duties policy, storage transaction protocol or deployment mechanism. Those remain implementation/security design requirements. No publication is authorized or performed by this decision.


## Decision 148 — count partition and allocation component cardinality

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Approve tranche-2 §§10.1–10.4 as the normative count-partition and allocation model, with the D=0 rules in §12 controlling where applicable. `count_partition` is a first-class append-only record with `part_` UUID, incident and D-snapshot identity, unique unit/cohort component references, coverage, status, evidence, basis and supersession lineage. A unit contributes exactly one; a cohort contributes its evidenced positive quantity. Distinct IDs do not prove distinct deaths: pairwise disjointness must be evidence-supported; unresolved overlap blocks confirmation and downstream adjudication. A component belongs to at most one current non-superseded partition per incident. Historical partitions are not summed. Complete partition quantity equals known D; incomplete partition quantity is a supported subset not exceeding D, and the unrepresented remainder is derived only and is never materialized as a unit, cohort or allocation.

Fatality-unit and cohort records carry the partition in which they are introduced. A scope decision references exactly one count partition and its D snapshot must match that partition. Allocation uses one non-empty `component_refs` array of typed `{component_type, component_id}` references, not two independently populated unit/cohort arrays. Every referenced component belongs to the decision's partition and is assigned at most once. A unit contributes one; a cohort is indivisible and contributes its full quantity. Allocation quantity equals referenced component quantity. Complete allocation coverage requires a confirmed complete partition, every component assigned once and allocated total equal to D. Incomplete coverage may leave whole components and/or the derived remainder unallocated; neither receives a disposition or contributes to A. A is the sum of accepted allocation quantities only.

A D=0 partition is valid only with the evidence-backed zero-D snapshot, empty component arrays, confirmed status and complete coverage. Its scope decision has complete coverage and an empty allocation list; A=0 follows only as the empty sum of accepted allocations in that adjudicated decision. No zero-quantity allocation is created. Cohort splits/merges and changed quantities require new evidenced cohorts and a successor partition; no record is mutated. This decision approves specification and fixture work only; it authorizes no canonical data, adjudication, A certification, migration or release.


## Decision 149 — external artifact references in tranche-three records

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Every field in tranche three that identifies an external publication, retained file, report output, validator output, fixture result, rollback proof or reviewer sign-off MUST use the `evidence_locator` object defined by Decision 130, not a bare URL/path/commit string and not a ledger `record_type`/`record_id` reference. Internal references to v2 records remain fixed-target IDs or typed ledger references as appropriate. The following fields are therefore arrays or single instances of `evidence_locator`: public-correction publication evidence; migration report, fixture, validator, D/A/P reconciliation and mismatch-register artifacts; independent reviewer sign-off artifact; dry-run fixture, expected/actual output, report, validator and rollback-test artifacts. Where a target is a v2 ledger record (for example `review_signoff_ref` from A certification or `exception_issue_id`), it remains a fixed-target record ID, not an external locator.

An evidence locator preserves exact locator value, locator kind, optional SHA-256 digest of retained bytes, capture time and optional source-version ID. It proves byte identity only, not authenticity, correctness or acceptance. This decision applies the existing Decision 130 contract; it does not introduce new locator kinds or authorize artifact creation, review, migration or release.


## Decision 151 — freeze semantic validation error-code catalogue v1.0

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Approve the 70 error-code identifiers, conditions, validation stages and severity assignments in `P1-V2-VALIDATION-CONTRACT-AND-ERROR-CATALOGUE-PROPOSED-2026-12-21.md` as catalogue version `1.0.0`. A code's meaning and severity are stable and MUST NOT be repurposed. New conditions require new codes and a versioned catalogue update; retired codes remain reserved and are never reused. Fixtures and validation outputs must identify the exact catalogue version and use the assigned code, not free-text substitutes. A `PASS` result requires every check required for the declared gate to have executed and passed; `BLOCKED`, `NOT_RUN`, `FAIL` and `PASS` remain distinct. This approval freezes the design catalogue only. It does not implement a validator, run fixtures, authorize a migration, or make any schema/production release.


## Decision 152 — explicit legacy raw-value presence and preservation

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

Every migrated legacy field value is represented with an explicit presence state: `present`, `explicit_null` or `absent`. A present value preserves its parsed JSON value and type, including empty strings, arrays and objects; `explicit_null` carries a JSON null value; `absent` has no value payload. These states are never collapsed into one another and never inferred from a null default. The wrapper records the exact source commit/snapshot, file path, source record ID and field path/JSON Pointer. The immutable source snapshot remains the authority for exact original token bytes and lexical spelling; any stored parsed value is a typed convenience representation, not a replacement for source bytes. Where a raw-token digest is available it is SHA-256 over the exact token bytes; it is not computed from a normalized or reserialized value.

Revision annotations and legacy mappings use this wrapper for every captured old/new/effective/source/proposed raw value. A missing legacy field is explicitly `absent`, not null. A mapping that proposes no value uses `absent`; a proposed JSON null uses `explicit_null`. Source pins and field locators must resolve before a raw capture can be considered preserved. No normalization or mapping may overwrite the original capture.


## Decision 153 — apply approved one-to-many and mapping-collision safeguards

**Status:** APPROVED as field-level implementation of the user's previously approved migration Decision 50; this is not a request to re-approve Decision 50.

Every legacy mapping retains exact source pin, file, record and source-field path, and binds proposed destinations to an explicit pinned target-schema version. A source field may map one-to-one or one-to-many. One-to-many is permitted only when every destination has its own validated target-schema path, justification, explicit transformation specification, evidence references and approval reference. Transformations are separate, deterministic, testable units; their fixture/test artifacts are pinned. A mapping may not change incident identity, D, A, P or scope. Unmapped/blocked values remain preserved as legacy exceptions with linked issue records.

Many-to-one mappings are represented as a collision group across source mappings, not silently collapsed into one source row. Ambiguous many-to-one relationships and unapproved target collisions are rejected. A many-to-one group is acceptable only with an explicit independently reviewed reconciliation reference, exact source/target traceability and documented disposition for every source value. A transformation cannot silently discard or manufacture information. Exact path-string grammar and transformation DSL remain open; paths must resolve against the pinned source/target schemas, and no path syntax is inferred in this decision.


## Decision 154 — apply approved reassessment and A-certification safeguards

**Status:** APPROVED as field-level implementation of the user's previously approved migration Decisions 51 and 52; this is not a request to re-approve them.

Reassessment uses exactly the approved dispositions `affirmed`, `revised`, `withdrawn`, `unresolved` and `superseded`. It explicitly references the prior assessment and, where applicable, the resulting assessment; records reason, evidence, actor and lineage; preserves the prior assessment; and does not alter source status, scope, D, A or P. Invalid transitions, missing references and broken lineage fail validation. A reassessment is not itself a scope decision or public correction.

A certification pins the exact dataset/source snapshot, versioned scope universe, every current scope decision and its count partition, and the relevant allocation/component records by stable ID and content digest. Only valid, current, approved scope decisions bound to confirmed partitions are eligible. A is the sum of accepted allocation quantities only; excluded and pending allocations remain visible in the certification input register but do not contribute. Duplicate components/allocations are rejected. The certification records all included IDs and quantities, excluded/pending items, unresolved blockers, calculation version, input-set digest and reproducible result. An independent reviewer must reproduce the result from the same pinned inputs and match the calculation result. A change to any basis input invalidates the certification and requires a new certification record. A certification is separate from P and cannot alter publication history.


## Decision 155 — explicit scope-decision approval state for A certification

**Status:** APPROVED under the maintainer's standing instruction to proceed with decisions consistent with previously approved safeguards (21 December 2026).

An adjudicated scope decision is not automatically approved for A certification. Each scope-decision record carries explicit `approval_status` (`approved` or `not_approved`), `approved_at`, `approved_by` and an approval reference. An approved decision must be adjudicated, have a confirmed bound count partition, and preserve the approval evidence. Pending decisions cannot be approved for A certification. A later change to the decision or partition requires a new immutable decision/certification input and invalidates any prior A certification based on the changed basis. The authority/policy for who may approve a scope decision remains separately governed; approval is never inferred from role, authorship or status alone.


## Decision 156 — JSON Pointer grammar for legacy source and target field paths

**Status:** APPROVED under the maintainer's standing instruction to proceed with previously approved mapping safeguards (21 December 2026).

Use the RFC 6901 JSON Pointer string representation for `source_field_path` and each `target_field_path`. A field path is a non-empty pointer beginning with `/`; each token is separated by `/`; `~` is escaped only as `~0` or `~1`. The empty string/root pointer is not a field path. URI-fragment encoding, dotted paths, wildcards, implicit array traversal and the `-` append token are not accepted. Array elements, where a mapping targets a particular element, use an exact non-negative decimal index without leading zeroes except `0`; transformations handle any deliberate collection traversal explicitly and deterministically.

The source pointer must resolve to the exact field in the pinned source record/schema; each target pointer must resolve to the intended field in the pinned target schema/record type. Resolution is checked against the exact schema version and record shape, not inferred from a similar field name. A path that is syntactically valid but does not resolve is rejected. This decision freezes path syntax only; transformation DSL, target schema path resolution mechanics and any future non-JSON data path syntax remain separate.


## Decision 157 — issue-event and vocabulary registry contracts

**Status:** APPROVED under the maintainer's standing instruction to continue specification work within the already approved governance boundaries (21 December 2026).

Freeze the shared `issue_event` and `vocabulary_entry` contracts, together with the `vocabulary_release_manifest` artifact, at the field/structural level.

**Issue events.** The controlled event-kind vocabulary is `opened`, `triaged`, `evidence_added`, `resolved` and `reopened`. Each kind has one strict payload shape: `opened` establishes `status=open`, materiality, affected gates and the unresolved question/conflict; `triaged` records `status=under_review` and a next action; `evidence_added` carries one or more typed evidence references; `resolved` carries `status=resolved`, one or more resolution references and a rationale; `reopened` carries `status=open`, a reason and the exact prior resolution event. A generic free-form `change` object is not accepted.

Events are append-only. For each issue, sequence starts at 1 and increments by exactly one; the first event has no predecessor and every later event links to the immediately preceding event for the same issue. Event ID, issue ID, sequence, event kind and exact vocabulary release are immutable. State transitions must be legal and the current issue projection must equal replay of the event chain. Resolution requires evidence/decision references; reopening preserves the prior resolution and links it explicitly. Event kinds must resolve to active entries in the exact pinned vocabulary release. Persisted events require a verified event digest; a null digest is allowed only in pre-persistence synthetic/draft fixtures and cannot pass a persisted-ledger integrity gate.

**Vocabulary entries.** Each entry is immutable once referenced or released. A correction creates a new entry with a new ID and explicit `supersedes_entry_id`; it never edits the prior definition. Codes are unique within a vocabulary name and release, including deprecated codes; deprecated codes remain reserved and cannot be reused. Every entry records its vocabulary name/code, definition, scope, inclusion and exclusion notes, status, introduction release, optional predecessor, approval reference and recording provenance. Entry IDs and release membership are stable.

**Vocabulary release manifest.** The manifest pins exact entry IDs grouped by vocabulary name. A vocabulary name appears at most once; entry IDs are unique and each referenced entry must exist and belong to the stated vocabulary. A manifest with null `content_hash` is an unfrozen draft only. A frozen/released manifest must carry a verified SHA-256 digest under the project's separately specified canonicalization rule; a draft manifest cannot satisfy a production release pin. Released manifests and their membership are immutable. The schema does not itself calculate or prove a digest.

**Boundary.** These are specification/schema contracts only. The 14 issue/vocabulary fixtures are aligned. The bounded Decision 157 checker evaluated all 14 and matched all 14 expected outcomes in CI workflow 2177; the fixture pack's declared execution status remains `NOT_RUN`, preserving the distinction between fixture authoring metadata and the separately reported bounded checker run. Event-chain replay, legal transition enforcement, code uniqueness/resolution, append-only storage, manifest membership, digest computation and release immutability still require semantic/runtime validation. No production registry, canonical data, validator, migration, merge or release is authorized.


## Decision 158 — canonical JSON digest profile

**Status:** APPROVED under the maintainer's standing instruction to close previously identified specification gaps without weakening evidence or integrity safeguards (21 December 2026).

Adopt the versioned structured-JSON digest profile `RFC8785-JCS-SHA256-v1`: RFC 8785 canonical JSON, UTF-8 encoding and SHA-256. The digest is domain-separated by `P1V2:<record_type>:RFC8785-JCS-SHA256-v1:\n`. A record's own digest property (`event_hash`, `content_hash` or `result_digest`) is excluded from its preimage; all other present properties, including explicit nulls, remain included, while absent properties remain absent. Strict parsing rejects duplicate object member names. Integer-semantic values outside the interoperable safe-integer range are rejected rather than rounded. No implicit Unicode normalization is performed.

This profile applies only to structured JSON records, manifests and reports. Exact source-file/token hashes remain hashes of original bytes and are a distinct evidence operation. A digest establishes identity under the declared profile, not authenticity, authority, authorization or factual correctness. Signatures and key management remain separate.


## Decision 159 — bind digest-profile identity in schemas and reports

**Status:** APPROVED under the maintainer's standing instruction to carry Decision 158 into the executable structural contracts (21 December 2026).

The `issue_event.event_hash_profile`, `vocabulary_release_manifest.content_hash_profile` and `validation_run_report.result_digest_profile` fields identify `RFC8785-JCS-SHA256-v1`. The profile identifier is required even when a draft/fixture digest is null. A non-null digest without the exact profile identifier is invalid. Source-file/token hashes remain separate exact-byte digests and retain their own byte-scope/algorithm metadata.
