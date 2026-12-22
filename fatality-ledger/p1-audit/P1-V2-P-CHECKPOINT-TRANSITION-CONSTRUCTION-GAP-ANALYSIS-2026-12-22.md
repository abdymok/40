# P1 v2 P-checkpoint and transition construction — gap analysis

**Date:** 22 December 2026  
**Status:** READ-ONLY ANALYSIS / PROPOSAL — NO MAPPING APPROVAL, ID ALLOCATION OR TARGET RECORD GENERATION  
**Frozen contract:** `P1-V2-FREEZE-2026-12-22-01`  
**Branch evidence head:** `9b1e0bda577af69dcd862daa9e9d681c5034f8b0`

## Executive finding

The next target-construction tranche is the P publication-history graph: `p_checkpoint`, `p_transition`, and, only where evidence permits, `p_contribution`.

The source inventory is substantial and arithmetic-clean at the row level, but it is not yet a resolvable v2 graph. The frozen schemas define the record shapes; they do not supply the missing identity policy, checkpoint endpoint graph, row-specific transition classification or claim-linked component evidence. Do not create P records by treating a numeric total as a checkpoint identity or a positive/negative delta as a complete semantic classification.

## Pinned source inventory

Input: `fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv`  
Git blob: `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`  
Related incident-level bridge: `fatality-ledger/p1-audit/P-609-616-CROSSWALK-2026-12-22.csv` (blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1`).

Read-only inventory results:

- 227 rows total.
- 23 `checkpoint_anchor` rows.
- 203 `transition` rows.
- One separate `correction` row.
- Every one of the 203 transition rows with numeric from/to/increment values satisfies `to_total - from_total = increment`.
- The 23 anchor rows contain 22 distinct numeric totals; one anchor is approximate (`≈80`).
- The 203 transitions contain 200 distinct numeric endpoint totals. 181 endpoint totals do not appear among the 23 anchor totals. This is a numeric comparison only; equal totals do not prove identical checkpoint identity.

The 609→610 and 610→616 extensions are separately itemized in the six-row crosswalk. The +7 bridge is explicit; the cumulative historical P composition remains PARTIAL. D=666, P=616 through 21 Dec, A=NOT_COMPUTED.


## Row-order predecessor audit

A second read-only check compared each transition's `from_total` against earlier transition `to_total` values and the 23 anchor totals, preserving source row order:

- 190/203 transitions match the immediately preceding transition's `to_total`.
- 198/203 have at least one earlier transition with a matching `to_total`.
- 18/203 also match one or more anchor totals.
- Two rows have no exact predecessor among earlier transition endpoints or anchor totals: `80→81` and `192→192`. The former may relate to the approximate `≈80` anchor, but that is not an exact identity match; the latter has no matching anchor.
- Repeated totals create multiple possible predecessor records in some cases (including 557, 105 and 500).

This supports using source-row order as one input to a graph resolver, not as an implicit identity rule. The resolver must preserve row ordinals and publication/as-of dates, distinguish repeated totals, and explicitly block the two unresolved starts until evidence identifies their opening checkpoints.


### Important row-order limitation — not a chronological sort

The CSV is an audit compilation, not a globally chronological event stream. Later rows include retrospective historical blocks: for example, row 217 contains 148→161 even though row 216 immediately before it contains 517→518. Therefore the predecessor counts above are diagnostics only. Neither the immediately preceding CSV row nor the nearest earlier matching total can be treated as a temporal predecessor. Endpoint resolution must use the source row's date, as-of date, publication evidence, stage lineage and correction/withdrawal status. When these do not establish one unique checkpoint, leave the edge blocked.

The full read-only numeric endpoint matrix is committed at `fatality-ledger/p1-audit/P-CHECKPOINT-TRANSITION-ENDPOINT-CANDIDATES-2026-12-22.csv` with an explanatory README. It lists all numeric matches for all 203 transitions, without selecting identity edges. Across all rows, one transition has no numeric from-total match anywhere; 21 have multiple numeric from-total candidates; 18 have at least one anchor match; and 17 have both anchor and transition-destination matches. The matrix's 192→192 row has a matching destination only at later source row 222, not before it.

A temporal companion matrix is also committed at `fatality-ledger/p1-audit/P-CHECKPOINT-TRANSITION-TEMPORAL-ENDPOINT-CANDIDATES-2026-12-22.csv`. It compares candidate as-of dates without selecting identities. Three transitions have only later-as-of candidates (530→532, 559→562, 509→510). Source row 67 (98→105) has literal `net` in both date fields and notes describing a net summary; this is blocked from transition construction pending classification.

The predecessor candidate audit also found overlapping totals that require explicit disambiguation. Examples include 557 (the non-additive 525→557 summary and the component 537→557 transition), 105 (two prior transition rows), 421/435/446/453/484/493/500 (historical anchor and transition references), and 148 (a prior transition and a historical anchor). The corrected P=500 anchor is distinct from the withdrawn P=500 anchor; the same displayed total does not collapse them.

## Frozen-schema constraints

### `p_checkpoint`

The frozen schema requires a UUID-style `checkpoint_id`, publication series, publication/as-of dates, integer `displayed_total`, publication evidence locators, opening carry-forward fields, reconciliation status/note and creation provenance.

- The schema has no structured qualifier field for an approximate published total. One source anchor is `≈80`; storing integer 80 alone would lose the qualifier. The current frozen schema can retain the raw marker in `reconciliation_note`, but that is not a structured qualifier. Do not silently normalize it.
- `published_at` may be null; a date-only publication must not be upgraded to midnight or a timestamp.
- Publication evidence locators can point to pinned Git objects/artifacts without inventing a source_version. They must retain null digest/capture/version fields when those facts are not established.
- Opening carry-forward evidence references are typed claim/claim_source_link references. Leave the quantity null and the reference array empty where no such claim evidence exists.

### `p_transition`

The frozen schema requires both endpoint checkpoint IDs, a controlled `transition_type`, an idempotency key, signed total delta, component deltas, composition status, publication evidence and rationale.

- The inventory has no explicit `transition_type` column. Each row requires a rule-backed classification; delta sign alone is insufficient.
- The endpoint graph cannot be resolved by total alone. Repeated totals, corrections, withdrawals, aggregate summaries and different as-of/publication dates must remain distinguishable.
- Component-level evidence references are typed to `claim` or `claim_source_link`, not arbitrary URLs. Without those records, do not fabricate incident-level contribution links.
- Where composition is genuinely unknown, an aggregate/unallocated component may preserve the signed total without assigning incident quantities. Preserve the original itemized inventory and crosswalk as external publication evidence.

### `p_contribution`

The schema requires at least one typed claim or claim-source-link evidence reference. Current source lineage has 866 URL-only metadata references, zero source_version records and zero claim_source_link records. Therefore no `p_contribution` record can currently be generated under the frozen contract without inventing evidence lineage.

## Missing prerequisites

1. **Identity policy and manifests:** no approved deterministic identity namespace/key policy or immutable allocation manifest exists for `p_checkpoint`, `p_transition` or `p_contribution`. The four existing identity manifests cover incident, source, revision-annotation and legacy-mapping IDs only. Do not reuse those namespaces or regenerate those manifests.
2. **Checkpoint graph:** resolve every transition's from/to endpoint to a distinct checkpoint identity using source row identity, date/as-of date, publication evidence and sequence—not total equality alone.
3. **Transition classification:** classify each transition row as addition, withdrawal, reattribution or correction from its pinned evidence and explicit source status. Retain unknown/ambiguous cases as blocked rather than inferring from arithmetic.
4. **Composition boundary:** preserve exact incident components only where row-specific evidence supports them. Otherwise use aggregate/unallocated composition; do not allocate an aggregate delta across listed incident IDs by arithmetic.
5. **Approximate anchor:** decide whether the `≈80` marker may be preserved verbatim in the frozen schema's reconciliation note, or whether a separately versioned schema extension is required. Do not alter the frozen schema in place.
6. **Evidence lineage:** keep URL-only source records versionless. Create no P contribution until a real claim and verified source-version lineage exist.

## Recommended bounded next tranche

Prepare a separate, versioned P-family transformation specification without changing the frozen 29-writer catalog:

1. Define independent deterministic identity policies for checkpoint and transition records, including stable source-row keys and immutable manifests.
2. Build a read-only endpoint-resolution table for all 203 transitions plus the separate correction; report ambiguous or missing endpoints explicitly.
3. Produce a row-by-row transition-type disposition register with evidence references and a fail-closed rule for unresolved rows.
4. Define the aggregate/unallocated component policy and preserve incident-level contributions only where claim evidence exists.
5. Resolve the approximate-anchor representation without modifying the frozen schema.
6. Only after maintainer approval, allocate new IDs and generate candidate-only `p_checkpoint`/`p_transition` records. Keep `p_contribution` blocked until claims and source versions exist.

This tranche does not change D, A or P, the canonical ledger, public exports, consumer releases or production storage. It does not authorize production writes, migration, merge or release.

## Decision boundary

This document is a read-only gap analysis. The existing schema/DSL freeze and the 29 approved field writers remain unchanged. A supplemental P-family transformation specification and new ID-allocation policies require a separate explicit maintainer decision before execution.
