# P1 v2 migration contract — proposed decision and implementation boundary

**Status:** MIGRATION CONTRACT APPROVED BY MAINTAINER ON 21 DECEMBER 2026. This approves the preservation, D/A/P separation, evidence constraints, prohibited-inference rules, required reports/fixtures and separate approval gates below. It does not freeze the exact v2 schema, approve the P1 decision record/addendum, authorize production migration, canonical edits, PR merge or release.  
**Prepared:** 21 December 2026  
**Scope:** Contract for preserving the fatality register's evidence, current scope adjudication and historical public-minimum record during a future v2 migration.  
**Related work:** P1 decision record; proposed decision-record addendum; P1 schema-v2 design; partial-inclusion audit and 421→609 carry-forward; event-date correction audit; initial-record source-review closeout.

## 1. Purpose

This contract defines what a future migration must preserve, how the three measures must remain distinct, and what migration is prohibited from inferring. It is a reviewable bridge between the read-only P1 evidence audit and any later schema, migration or validator implementation.

The governing rule is:

> Migration may normalize the representation of evidence and decisions; it must not manufacture evidence, adjudication or historical publication membership.

The contract's preservation and migration-boundary requirements were approved by the maintainer on 21 December 2026 as recorded in §12. That approval does not approve the underlying P1 decision record or its proposed addendum, freeze the exact v2 schema, adjudicate any individual scope decision, or authorize production migration.

## 2. Three independent measures

The model and every report must keep these measures separate:

- **D — documented deaths:** deaths recorded in the evidence ledger, using the documented incident tolls and their source history.
- **A — accepted contribution:** deaths currently accepted under the register's civilian/non-combatant scope rules, based only on explicit current adjudication.
- **P — public minimum:** deaths actually included in a published public-minimum checkpoint, preserved as a historical publication fact.

They answer different questions. None is a substitute for another.

### Required rules

1. Every displayed number must identify its measure and, where applicable, its as-of date or publication checkpoint.
2. D is evidence-ledger content; it is not an automatic statement of civilian status.
3. A is calculated only from explicit, current scope allocations. It is not copied from a legacy export aggregate.
4. P is reconstructed from contemporaneous publication evidence and checkpoint attribution. It is not recalculated from today's A or incident dates.
5. Differences such as D−A, A−P or D−P are diagnostic arithmetic only. They are not case lists and must never be used to allocate people or deaths.
6. No balancing adjustment is permitted to force D, A and P to agree.

### Legacy A=53 safeguard

The value **A=53** appearing in the legacy export for the nine partial-inclusion candidates is a legacy export label reproduced for provenance. It is not a certified v2 accepted-contribution result and is not approved by this P audit. Migration must retain its provenance if the source field is retained, but must not map it to a v2 adjudicated A value, use it as an allocation, or describe it as certified.

The exact v2 A remains uncomputed until the scope rules and all required allocations have been explicitly adjudicated.

## 3. What v2 must preserve

The migration must preserve, without silent loss:

### 3.1 Identity and evidence

- Every existing immutable incident ID.
- Every source ID, source URL/reference, source description and relevant source metadata.
- Original incident/event date and all documented date corrections.
- Documented-death totals and their source-supported revision history.
- Original revision IDs, ordering/sequence, recorded timestamps, old/new values, reasons and source references.
- Existing legacy fields and values where needed for provenance and compatibility, including their original meaning and limitations.
- Explicit uncertainty, disagreement, retraction, attribution limits and evidence gaps.

### 3.2 Current scope adjudication

For each incident, preserve the current adjudication state and its history, including:
- accepted quantities;
- excluded quantities;
- pending or unresolved quantities;
- the basis and evidence for each allocation;
- whether an allocation is person-level or count/cohort-level;
- adjudication date, rationale, author/reviewer where recorded, and supersession links.

Where the source material does not support a complete partition, the record must remain explicitly incomplete or pending. Migration must not invent a residual allocation merely to make quantities sum.

### 3.3 Historical public-minimum membership

Preserve the public record as it was published:
- every recoverable checkpoint and its actual displayed total;
- exact publication timestamp/date and as-of date where known;
- the contemporaneous method and publication references;
- incident-level contributions only where evidence supports them;
- opening carry-forward and aggregate-only components where documented;
- reconciliation status and known limits;
- later corrections/reassessments as separate, linked events.

A checkpoint is an immutable historical statement of what was published, not a current re-evaluation of what should have been counted.

### 3.4 Dates and timing

Do not collapse:
- event/incident date;
- death date;
- first-reported date/time;
- ledger-recorded date/time;
- current A-effective date;
- historical P-effective date.

Unknown dates remain unknown with an explicit reason where available. The legacy `ledger_effective_at` field must not be silently reinterpreted as any of these distinct v2 concepts.

## 4. Representation contract

The proposed architecture has three logical layers. Physical filenames and exact JSON shapes remain subject to separate schema approval.

| Layer | Owns | Must not be used as |
|---|---|---|
| Evidence ledger | Incident identity, sources, D, event facts and revision provenance | Historical P membership or automatic A adjudication |
| Current adjudication | Explicit accepted/excluded/pending quantities and current A calculation | A reconstruction of what was published in the past |
| Publication history | Immutable P checkpoints, contributions, carry-forward, corrections and reconciliation status | A current D or A source |

### 4.1 Scope allocation

A v2 scope decision must be explicit and versioned. It must distinguish:
- `accepted`;
- `excluded`;
- `pending`.

Each allocation has a positive integer quantity, a basis/rationale and evidence references. A stable fatality-unit reference may be used when supported by evidence; otherwise a count-based cohort is permitted and must be identified as such. No names, identities or victim-level distinctions may be manufactured.

For a fully allocated incident, allocation quantities must partition D exactly. If the evidence does not support a complete partition, the incident must remain explicitly incomplete/pending and the unallocated quantity must not be treated as accepted or silently invented.

A reassessment creates a new decision version with a stable ID and a link to the superseded decision. Prior decisions remain available.

### 4.2 Public-minimum checkpoint

A checkpoint must preserve at least:
- stable checkpoint ID;
- publication timestamp and as-of date, with timezone policy;
- actual displayed total;
- explicit opening carry-forward and provenance where applicable;
- incident contribution entries and their decision status;
- source/evidence and publication references;
- methodology version/reference;
- reconciliation status and rationale.

A checkpoint's composition may be marked `reconciled`, `partially_reconciled` or `legacy_unallocated` (or an approved equivalent). If the surviving evidence does not support a complete incident-level allocation, preserve the published total and the unresolved composition. Do not invent membership to force arithmetic equality.

A later reassessment is a new append-only event. If a public correction is issued, preserve the original checkpoint and add a linked correction record with its own publication evidence. Do not overwrite the original displayed total.

## 5. Known P1 evidence constraints that migration must carry forward

These are constraints established by the current read-only audit. They are not permission to alter canonical data.

### 5.1 Nine partial-inclusion candidates

The reviewed P1 crosswalk establishes:
- nine original export candidates, with D=53 across those incidents;
- eight genuinely partial incidents and one fully included incident (Nova Vodolaha);
- P-included portions total 39 across their respective incident-specific evidence boundaries;
- 14 deaths remain outside P through the P=609 checkpoint;
- none of the nine candidate incident IDs appears in an additive 421→609 transition.

The 39/14 allocation is an incident-level sum across different last-defensible boundaries (P=421 for eight cases and P=427 for the Oct. 22 Zaporizhia missile strike), not a single checkpoint subtotal.

The migration input must use the reviewed row-level crosswalk and its source audit trail. It must not revert to the export's earlier 34/19 split, its unreconciled labels, or the original provisional nine/19 wording as if those were the final P findings. Preserve those earlier labels only as provenance.

The P allocation does not certify A for these incidents. In particular, the legacy export's A=53 label is not a v2 adjudication.

### 5.2 Historical P indeterminacies and attribution exception

Two historical P-membership cases remain indeterminate:
- Kyiv morning fatality, 8 October: death and separation from the Solomiansky shop victims are established; membership in the rounded 11 October selected-incident subtotal is not.
- Bilenke fatality, 12 November: death is established; victim-level contribution to the 288→292 public increment cannot be established.

Neither is a confirmed inclusion or exclusion. Preserve both as indeterminate, with their null legacy effective dates and evidence limits.

A separate Kyiv Sviatoshynsky 2 December case has confirmed death but unresolved incident attribution. This is not a third historical P-membership indeterminacy. Preserve the distinction and existing disposition; do not transfer, subtract or reassign the death during migration.

### 5.3 Historical checkpoint composition

The P=421→609 bridge contains 91 transition rows. The valid additive transitions total +188; withdrawn and overlapping summary rows are not additive. The sole unmatched additive +1 at 517→518 is separately described as a Sloviansk death and is not one of the nine candidates.

This closes the question of whether the 14 remainder deaths entered P by 609. It does not make every earlier aggregate checkpoint fully incident-mapped. Preserve aggregate-only and partially reconciled components as such.

The pinned export snapshot was D=658/P=608; current main later advanced to D=659/P=609 through the separate Berislav addition. Do not mix these snapshots. Every migration report must identify its exact source commit, blob and checkpoint baseline.

### 5.4 Nine event-date corrections

All nine legacy `revision_type=event_date` revisions are source-supported date corrections, not death-count changes. Eight appear in the 61-row null-effective-date inventory; the ninth is the Kamianske correction, whose existing 15 December effective date remains unchanged.

Preserve old date, corrected date, source evidence and original revision identity. These corrections do not change D, A or P by themselves. In particular, event date must not be substituted for the date a contribution entered P.

### 5.5 Other unresolved and bounded findings

The migration report must retain, not resolve by assumption:
- the one unresolved incident-attribution flag among the 249 initial-record source reviews;
- the two historical P-membership indeterminacies above;
- the Izium 5 December pending-scope case (D=1; no accepted contribution while unresolved; P=0 under the current decision record);
- the historical checkpoint composition limits and known aggregate-only transitions;
- the post-P1 editorial correction candidate for the Zaporizhia 2 December description, without changing canonical prose as part of migration.

## 6. Revision-history migration

Revision classification is additive metadata, not a rewrite of historical facts.

1. Preserve each legacy revision object, ID, order, timestamps, old/new values, reason, source references and legacy type.
2. Map the **69 non-initial implicit revision rows** row by row before assigning normalized kinds. The broader 318-row P1 status register comprises 249 initial-record rows plus these 69 non-initial revision rows; it is not 318 implicit revisions.
3. Do not infer a revision kind from numeric old/new values alone.
4. Keep the nine manually reviewed event-date corrections distinct from the 318-row status register and its 69 non-initial revision rows.
5. Keep the 61 null-effective-date review separate from revision-kind classification.
6. Never populate a null effective date merely because a migration needs a value.

The current addendum classifies the 61 null-effective-date rows as 36 established historical exclusions, 12 interim/superseded toll revisions, two downward corrections, two historical-membership indeterminacies, one zero-count placeholder and eight event-date corrections. The ninth event-date correction is Kamianske and retains its 15 December effective date. These are audit classifications, not automatic field updates. The exact row-level inventory and its pinned source must be included in the migration report.

## 7. Prohibited migration inferences

Migration code and manual migration decisions must never:

1. Treat a legacy A field or aggregate as a certified v2 A result.
2. Convert D into A without explicit scope adjudication.
3. Convert A into P or P into A.
4. Infer civilian/non-combatant status from silence, age, occupation, location or incident category unless the approved scope rules and evidence support it.
5. Treat a partial incident as wholly included or wholly excluded.
6. Turn unknown, pending, indeterminate, unreconciled or missing into zero.
7. Treat a null effective date as proof of exclusion, or fill it from event date, report date, revision date or a neighbouring checkpoint.
8. Infer historical P membership from event date, report date, chronology appearance, current A, later aggregate totals or D−P arithmetic.
9. Allocate aggregate checkpoint increments to incidents without incident-specific evidence.
10. Manufacture fatality-unit identities or split count-based cohorts into named individuals.
11. Create a new incident for a delayed death that belongs to an existing incident.
12. Treat an event-date correction as a new incident, new death or P addition.
13. Rewrite historical checkpoints to reflect current adjudication.
14. Delete, collapse or reorder source/revision history to simplify the new model.
15. Change canonical totals or public outputs as a side effect of schema conversion.

Any migration result that would require one of these inferences must be flagged for human review and left unmigrated or explicitly unresolved.

## 8. Required migration reports and dry-run tests

No canonical migration may begin until the following read-only reports are complete and reviewed:

1. **Source pin report:** exact source commit, blob IDs, source export and D/A/P checkpoint baseline.
2. **Incident preservation report:** every legacy incident ID accounted for; no silent omissions or duplicates.
3. **Revision map:** all 69 non-initial implicit revision rows classified with evidence/rationale, with the 249 initial-record rows accounted for separately in the 318-row status register; nine event-date corrections separately cross-referenced.
4. **Null effective-date report:** all 61 rows individually mapped to an evidence-backed disposition; no blanket date filling.
5. **Partial-inclusion report:** all nine candidate IDs, D=53, eight partial/one full, P=39/14 remainder, checkpoint boundaries and source lineage.
6. **Historical P inventory:** every recoverable checkpoint, actual published total, contribution evidence, carry-forward, reconciliation status and unresolved composition.
7. **Indeterminacy/exception report:** both P-membership indeterminacies, the Kyiv Sviatoshynsky attribution exception, Izium pending scope and any other unresolved items.
8. **Delayed-death timing report:** event/death/report/ledger/A/P timing kept distinct, including the Zimin example.
9. **Before/after arithmetic report:** D, A and P computed independently, with every difference explained without balancing adjustments.
10. **Compatibility report:** existing public paths, v1 consumers, CSV/JSON exports, Ladder inputs and validators remain compatible until a separately approved release.

### Minimum dry-run fixtures

The dry-run must include at least:
- one partial incident and the Nova Vodolaha fully included case;
- the legacy A=53 label;
- the two historical P-membership indeterminacies;
- the Kyiv Sviatoshynsky incident-attribution exception;
- the Izium pending-scope death;
- the nine event-date corrections, including Kamianske;
- a delayed death (Zimin);
- a null effective date that is an established exclusion;
- a null effective date that remains indeterminate;
- an aggregate-only or partially reconciled P checkpoint;
- a public correction represented without overwriting its original checkpoint.

Each fixture must assert both the expected preserved state and the prohibited inference it is designed to catch.

## 9. Validation and release gates

Validators must be divided into distinct classes:

### Structural
- Versioned schemas validate all v2 records and sidecars.
- IDs are unique and references resolve.
- Date/time formats and timezone requirements are enforced.
- Legacy provenance is retained where required.

### Semantic
- D agrees with documented incident tolls.
- Fully allocated scope decisions partition D; incomplete decisions remain explicitly incomplete.
- A is calculated only from accepted allocations.
- Pending and excluded quantities contribute zero to A.
- Partial allocations cannot be represented by an incident-wide Boolean.
- Revisions retain provenance and have evidence-backed normalized kinds.
- Delayed-death cohorts remain attached to the original incident.

### Historical publication
- Every checkpoint preserves its actual published total.
- Reconciled compositions sum exactly, including documented carry-forward.
- Partially reconciled/legacy-unallocated checkpoints remain visibly qualified.
- Reassessments do not mutate original checkpoints.
- Public corrections are separate, linked publication events.
- P=609 through 20 December remains the current-main checkpoint unless a separately evidenced and approved public correction is made; the pinned P=608 export remains a distinct historical snapshot.

### Compatibility and deployment
- Existing v1 records and consumers continue to work during transition.
- No public export, dashboard, Ladder or Black Square regeneration occurs until migration and release gates are separately approved.
- A schema pass alone is not evidence of migration correctness or permission to publish.

## 10. Approval sequence and change boundaries

The work must proceed through separate approvals:

1. **Approve the P1 decision record and proposed addendum** (or record explicit amendments). This is not implied by approval of this contract.
2. **Approved 21 December 2026:** this migration contract's preservation, representation and prohibited-inference rules.
3. **Approve the exact v2 schema and sidecar design**, including identifiers, nullability, versioning and compatibility.
4. **Complete and review read-only migration reports and dry-run fixtures.**
5. **Approve a migration plan** with a reversible snapshot and exact source pin.
6. Implement schema, migration and validators in separate, reviewable PRs.
7. Reconcile D, A and every P checkpoint independently.
8. Obtain explicit release approval before regenerating exports or public-facing outputs.

### Explicit non-actions while this contract is under review

- Do not edit canonical `incidents.json` or revision objects.
- Do not edit the current schema or create production sidecars.
- Do not populate or reinterpret `ledger_effective_at`.
- Do not calculate or publish a certified v2 A.
- Do not rewrite historical P checkpoints or change D/A/P totals.
- Do not regenerate the dashboard, chronology, Ladder or Black Square.
- Do not merge PR #382, PR #383 or PR #384. Approval of this contract does not approve the P1 decision-record addendum or either implementation PR.
- Do not move or delete existing public export paths.

## 11. Maintainer decision status

The six contract decisions below were approved by the maintainer on 21 December 2026. Their approval closes the contract questions only; it does not approve the P1 decision-record addendum, exact v2 schema freeze, production migration, canonical edits, PR merges or publication.

1. **APPROVED:** preservation requirements in sections 2–3, including lossless evidence/provenance and immutable historical publication membership.
2. **APPROVED:** the three-layer D/A/P separation and explicit accepted/excluded/pending allocation model in section 4.
3. **APPROVED:** P1 evidence constraints in section 5, including nine candidates (D=53), eight partial and one fully included (Nova Vodolaha), P=39/14 split, two historical P-membership indeterminacies, and the separate Kyiv attribution exception.
4. **APPROVED:** all prohibited-inference rules in section 7 as hard migration constraints; unknowns remain unresolved and migration must stop for human review rather than guess.
5. **APPROVED:** all ten reports and minimum dry-run fixtures in section 8 are mandatory before any canonical migration.
6. **APPROVED:** audit, schema, migration, validator, reconciliation and release remain separate approval gates.

The P1 decision record/addendum and exact v2 schema remain subject to their own approval processes. No production migration, canonical record edit, D/A/P change, merge of PR #383/#384 or release is authorized.


## 12. Maintainer approval record — 21 December 2026

The maintainer explicitly approved the six contract decisions listed in §11 in the project conversation on 21 December 2026:

- lossless preservation of incident identity, evidence, source/revision provenance and historical publication facts;
- strict separation of documented deaths (D), currently accepted contribution (A) and historical public minimum (P), with append-only P checkpoints;
- explicit accepted/excluded/pending scope allocation, without manufacturing victim identities or forcing incomplete partitions;
- the reviewed P1 inputs: nine export candidates with D=53, eight partial and one fully included (Nova Vodolaha), P-included portions totaling 39 and 14 remaining outside P through the P=609 checkpoint; two P-membership indeterminacies remain indeterminate, and the Kyiv Sviatoshynsky attribution exception remains distinct;
- all prohibited-inference rules as hard constraints, with unknown/pending/indeterminate values preserved and human review required rather than guessing;
- all ten migration reports and the specified minimum dry-run fixtures as mandatory; audit, schema, migration, validator, reconciliation and release are separate gates.

This approval does not approve the P1 decision record/addendum, freeze the exact v2 schema, authorize implementation against production, authorize any canonical record or D/A/P change, authorize merge of PR #383 or #384, or authorize public release. Both PRs remain open and draft. The production register, historical checkpoints and public outputs must remain unchanged until the relevant separate approvals and release gates are satisfied.


## 13. Source pin report status — 22 December 2026

Report 1 in §8 has been prepared as `p1-audit/MIGRATION-SOURCE-PIN-REPORT-2026-12-22.md`. It pins the historical D=658/P=608 export, the migration-contract D=659/P=609-through-Dec.20 snapshot, and the later current-main D=666 snapshot, with exact commit and Git blob IDs for JSON/CSV exports and the P/revision/date crosswalk evidence.

Status: PREPARED — INDEPENDENT REVIEW PENDING. This report is read-only. A remains NOT_COMPUTED; P after 20 December is not inferred from the later D total. The source pin must be refreshed again before any future migration dry-run. The report does not close the other nine reports or authorize migration.


## 14. Incident-preservation report status — 22 December 2026

Report 2 in §8 has been prepared as `p1-audit/MIGRATION-INCIDENT-PRESERVATION-REPORT-2026-12-22.md`. It compares the 286-incident migration-contract snapshot (D=659) with current main (291 incidents, D=666): all 286 baseline IDs are preserved, no baseline JSON/CSV row changed, five new incident IDs are additive, and source/revision lineage has zero duplicate or dangling references. D is independently reconciled between JSON and CSV. P remains separately pinned at 609 through 20 December; no P inclusion is inferred for the later additions. A remains NOT_COMPUTED.

Status: PREPARED — INDEPENDENT REVIEW PENDING. This report is read-only and does not complete the other eight reports or authorize migration.


## 15. Revision-map report status — 22 December 2026

Report 3 in §8 has been prepared as `p1-audit/MIGRATION-REVISION-MAP-REPORT-2026-12-22.md`. It reconciles 318 unique revision IDs across the candidate map, status register and proposed semantic map; partitions 249 initial rows and 69 non-initial rows; records the 55/10/3/1 proposed-kind distribution; and preserves all row-level P/source-review statuses. A consistency check found 24 stale source-review cells and one stale P-review cell in the proposed kind map; those 25 fields have been synchronized from the authoritative status register. All 318 proposed kinds remain PROPOSED_NOT_APPROVED.

The 61-row null-effective-date classification is separately reconciled (53 numeric rows plus eight event_date rows); the nine-row event-date crosswalk also contains the Kamianske REV-002 correction with a non-null effective date. No null effective date was backfilled, no P disposition changed and no canonical revision type was assigned.

Status: PREPARED — INDEPENDENT REVIEW PENDING. This report does not approve the semantic kind map, resolve the two P indeterminacies, authorize migration or close the remaining reports.


## 16. Null-effective-date report status — 22 December 2026

Report 4 in §8 has been prepared as `p1-audit/MIGRATION-NULL-EFFECTIVE-DATE-REPORT-2026-12-22.md`. It reconciles all 61 null-effective-date rows: 53 numeric/no-explicit-type revisions (36 established exclusions, 12 interim/superseded tolls, two downward corrections, two historical P-membership indeterminacies and one zero placeholder) plus eight event_date corrections. The separate nine-row event-date crosswalk includes one Kamianske REV-002 correction with a non-null effective date. All nine are source-reviewed with no count or P rewrite.

No null effective date was backfilled. The 8 October Kyiv morning death and 12 November Bilenke death remain indeterminate. Status: PREPARED — INDEPENDENT REVIEW PENDING. No canonical record, D/A/P value or public checkpoint was changed.


## 17. Partial-inclusion report status — 22 December 2026

Report 5 in §8 has been prepared as `p1-audit/MIGRATION-PARTIAL-INCLUSION-REPORT-2026-12-22.md`. It reconciles nine candidate incidents with D=53: eight partial inclusions and one full inclusion (Nova Vodolaha), P=39 included and 14 remaining outside P through P=609. The 421→609 bridge contains 88 additive transitions summing exactly +188; no candidate ID appears in any additive transition. The older Nova Vodolaha export allocation (one included, five indeterminate) is corrected by checkpoint evidence to six included.

Status: PREPARED — INDEPENDENT REVIEW PENDING. The 14 remain documented in D and outside P; A is not inferred; no P checkpoint or canonical record was changed.


## 18. Historical P inventory report status — 22 December 2026

Report 6 in §8 has been prepared as `p1-audit/MIGRATION-HISTORICAL-P-INVENTORY-REPORT-2026-12-22.md`. It inventories 21 checkpoint anchors, 201 transition rows and one correction row, including the P=609 through-Dec.20 endpoint. A data-quality correction reclassifies the 525→537 (+12) component subtotal and 525→557 (+32) aggregate summary as `itemized_increment`, not additive `reconciled_increment`. The 421→609 bridge then reconciles 91 transition rows into 88 additive rows summing exactly +188, plus the three non-additive/invalid rows (withdrawn 495→499, and the two itemized summaries).

A new unit test pins the 421→609 arithmetic, non-additive row treatment, unmatched 517→518 entry, and exclusion of all nine partial-inclusion candidate IDs. Status: PREPARED — INDEPENDENT REVIEW PENDING. The two P-membership indeterminacies and other partially reconciled historical composition remain open.


## 19. Exception and indeterminacy report status — 22 December 2026

Report 7 in §8 has been prepared as `p1-audit/MIGRATION-EXCEPTION-AND-INDETERMINACY-REPORT-2026-12-22.md`. It distinguishes the two P-membership indeterminacies (Oct. 8 Kyiv morning death and Nov. 12 Bilenke death), the separate Dec. 2 Sviatoshynsky incident-attribution exception, the unmatched 517→518 Sloviansk public addition, the Krasnopillia zero-count placeholder, and the Oct. 14/16 historical P subtotal anomalies and withdrawn checkpoints. All remain separately classified; no D/A/P balancing or forced attribution is applied.

A new unit test pins the exact two P indeterminacies, one attribution exception, one zero placeholder, one unmatched public addition and the withdrawn checkpoint set. Status: PREPARED — INDEPENDENT REVIEW PENDING.


## 20. Delayed-death timing report status — 22 December 2026

Report 8 in §8 has been prepared as `p1-audit/MIGRATION-DELAYED-DEATH-TIMING-REPORT-2026-12-22.md`. The crosswalk contains ten delayed-death revisions across seven incidents, representing eleven deaths. The audit has been corrected to include Kherson Korabelny REV-002, with injury date 17 October, death date 18 October and no P contribution through P=609. Only two actual death dates are populated; eight remain blank. The first-report time is not substituted for death/injury time. Legacy ledger_effective_at values remain separate from any future v2 accepted_effective_at.

A new unit test pins the ten revision rows, eleven-death cohort total, seven incidents, two known death dates, one known injury date, four legacy effective dates and Korabelny's P exclusion. Status: PREPARED — INDEPENDENT REVIEW PENDING. Timestamp-source exceptions remain open; no canonical timing fields were changed.


## 21. Legacy-consumer compatibility report status — 22 December 2026

Report 10 in §8 has been prepared as `p1-audit/MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md`. It pins the six public-site/export blobs unchanged on the proposal branch, records the Method page's CSV link, and inventories the downstream consumers: The Ladder (Dec. 20 source snapshot, D=658/P=608), The Black Square (Dec. 10 snapshot, D=575/P=525; the branch named repin-r3 still carries the Dec. 10 r2 data), and Kyiv, Interrupted (separate alert-duration feed, not a fatality-ledger consumer). The legacy `accepted_incident_contribution` field in The Ladder and Black Square requires an explicit mapping to v2 A; it is not assumed equivalent.

A regression test pins the six public Git blob IDs and checks the Method CSV link and static chronology/archive pages. Status: PREPARED AS PREFLIGHT — FULL COMPATIBILITY CERTIFICATION NOT_RUN. External consumer feeds remain untouched and must be refreshed/tested only after a separately approved migration release.


## 22. Before/after arithmetic and non-mutation report status — 22 December 2026

Report 9 in §8 is prepared as `p1-audit/MIGRATION-BEFORE-AFTER-ARITHMETIC-AND-NONMUTATION-REPORT-2026-12-22.md`, with status BLOCKED — AFTER MIGRATION NOT_RUN. It pins current main at 291 incidents/D=666 and P=609 through 20 December; A remains NOT_COMPUTED. No migration has been executed, so no after-state or before/after D/A/P comparison exists. Synthetic fixture checks and unchanged proposal-branch export hashes are recorded only as bounded evidence, not production proof.

## 23. Ten-report status matrix — 22 December 2026

| Report | Current disposition |
|---|---|
| 1. Source pin | PREPARED — independent review pending |
| 2. Incident preservation | PREPARED — independent review pending |
| 3. Revision map | PREPARED — proposed kinds remain PROPOSED_NOT_APPROVED |
| 4. Null effective dates | PREPARED — independent review pending |
| 5. Partial inclusion/P allocation | PREPARED — independent review pending |
| 6. Historical P inventory | PREPARED — arithmetic regression test added; independent review pending |
| 7. Exceptions/indeterminacies | PREPARED — two P indeterminacies and separate exceptions remain open |
| 8. Delayed-death timing | PREPARED — 10 revisions/11 deaths; timestamp exceptions remain open |
| 9. Before/after arithmetic/non-mutation | BLOCKED — no migration after-state; NOT_RUN |
| 10. Legacy consumer compatibility | PREPARED AS PREFLIGHT — full compatibility certification NOT_RUN |

Preparing ten reports does not equal completing migration. Reports 1–8 and 10 still require independent review; report 9 cannot be completed until the schema, source pin, production safeguards and migration authorization are approved. The two draft PRs remain unmerged.
