# P1 v2 P-family transformation specification — 0.1.0 proposed

**Date:** 22 December 2026  
**Status:** PROPOSED / REVIEW REQUIRED — no identity allocation, candidate records or production writes  
**Frozen contract:** `P1-V2-FREEZE-2026-12-22-01`  
**Input commit:** `1d9de8354e8727baa1bef452c99014edcbe3779c`  
**Primary input:** `fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv`  
**Input blob:** `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`  
**Related crosswalk:** `fatality-ledger/p1-audit/P-609-616-CROSSWALK-2026-12-22.csv`  
**Crosswalk blob:** `b169e4ff3077fd411ce8324791512fb5eed7f7f1`

## 1. Purpose and non-authorizations

This specification defines a bounded candidate-construction approach for the frozen `p_checkpoint` and `p_transition` record families. It does not amend the frozen schema or the approved 29-writer catalog.

It does not authorize:
- allocation or regeneration of any target IDs;
- generation of candidate records;
- creation of `p_contribution` records;
- canonical ledger mutation or production persistence;
- changes to D, A or P, public exports, consumer feeds or production sites;
- PR merge, certification or release.

All source rows must first receive an explicit disposition. Candidate records may be generated only after the identity policies and allocation manifests are separately approved.

## 2. Pinned inventory and structural findings

The 22 December inventory contains 227 data rows:
- 23 `checkpoint_anchor` rows;
- 203 `transition` rows;
- one separate `correction` row.

The 203 numeric transition rows satisfy `to_total - from_total = increment`. This is arithmetic validation only; it does not establish semantic correctness or record identity.

Anchor disposition facts:
- 23 anchors include two explicitly withdrawn historical checkpoints (500 and 502);
- one anchor is approximate (`≈80`) and cannot be represented faithfully by the frozen integer-only `displayed_total` field;
- the remaining 20 anchors have exact integer values, although many remain partially reconciled.

Transition disposition facts:
- one row, 525→557 (+32), is explicitly an aggregate checkpoint summary and must not be added on top of its component transitions;
- one row, 495→499 (+4), is explicitly withdrawn and is not a valid accepted transition;
- one 517→518 (+1) unmatched public addition is explicitly documented and can be represented only as an aggregate/unallocated increment, not as an incident contribution;
- one separate correction row records the Stage 336 correction from 502 to 498;
- two transitions have no exact predecessor among earlier transition endpoints or exact anchor totals: 80→81 and 192→192. They remain blocked until their opening checkpoint identity and semantics are resolved.

Source-row order is useful evidence but not a universal identity rule:
- 190/203 transition rows match the immediately preceding transition's destination total;
- 198/203 match at least one earlier transition destination total;
- repeated totals create competing predecessor candidates.
A matching total alone never proves two rows describe the same checkpoint.


**Critical ordering rule:** the inventory is not globally chronological. Retrospective historical blocks are appended after later current-main rows (for example, the 148→161 transition at row 217 follows the 517→518 row at 216). Source-row ordinal is an immutable source identity key, not a temporal ordering key. Resolve graph edges using date, as-of date, publication evidence, stage lineage and correction/withdrawal status. Do not use nearest preceding row or matching numeric total as an automatic predecessor. Ambiguous endpoints remain blocked.

## 3. Proposed publication series

Proposed `publication_series_id`: `ukraine_civilian_public_minimum`.

This is a proposal, not an existing registry value or an approved ID. The series denotes the project's published civilian public-minimum history (P), not D, A, a reconstructed exact population total, or an incident database total.

Do not merge other reporting series into this series. If the project later maintains a distinct geography, scope or methodology series, it receives a distinct series identity and its own checkpoint graph.

## 4. Identity and allocation policy proposal

Use separate, all-or-nothing UUIDv4 allocation manifests for each target family:
- `pchk_<UUIDv4>` for `p_checkpoint`;
- `ptrans_<UUIDv4>` for `p_transition`;
- reserve `pcon_<UUIDv4>` for a later, separately authorized `p_contribution` tranche.

This follows the existing incident-ID allocation pattern: immutable source skeleton, explicit authorization reference, one allocation transaction, exact source-row preservation, unique IDs, and replay by reusing the committed manifest. Never regenerate an allocated ID or silently repair a partial allocation.

### 4.1 Stable source-row keys

For this pinned inventory, assign a source-row key using:
`P-CHECKPOINT-INVENTORY-2026-12-22.csv#row=<1-based data-row ordinal>`.

The manifest must also pin:
- repository `abdymok/40`;
- input commit `1d9de8354e8727baa1bef452c99014edcbe3779c`;
- path and Git blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`;
- row type, row ordinal and exact raw row values.

The row ordinal is immutable within this pinned snapshot. Future inventory revisions must append or explicitly supersede source rows; they must not reorder or rewrite the pinned source snapshot. A revised source row receives a new disposition/version and must not silently inherit the old row's identity.

### 4.2 Checkpoint identity

A checkpoint identity represents one distinct published state in the P series, not a numeric total.

Allocate a checkpoint ID from the first accepted source row that establishes that state. Resolve subsequent references to that checkpoint only when publication evidence, as-of date, publication date and source-row lineage establish that they refer to the same state. Do not deduplicate checkpoints by total, date alone, or arithmetic.

For each valid transition, the destination checkpoint must be a distinct successor state unless evidence proves it is the same already-published checkpoint. The predecessor reference must resolve to one specific checkpoint identity. If multiple prior checkpoints share the same displayed total, resolve using source lineage and publication evidence or leave the row blocked.

### 4.3 Transition identity and idempotency

Allocate a unique `ptrans_` ID per accepted source transition row. Proposed idempotency key:
`ptrans:v1:ukraine_civilian_public_minimum:inventory-row:<1-based-data-row-ordinal>`.

The idempotency key is stable across retries of the same pinned source row. Reuse with different canonical content is a hard conflict. A correction or later source revision is a new transition with a new ID and key; it never overwrites the original transition.

The source row key and idempotency key do not themselves establish that a transition is additive or valid. The row-disposition register is the authority for whether a candidate transition is permitted.

## 5. Source-row disposition and transition semantics

Every one of the 227 rows must be assigned exactly one disposition before record construction. Allowed disposition vocabulary for the proposed register:

- `CHECKPOINT_CANDIDATE`: exact, non-withdrawn checkpoint state eligible for a `p_checkpoint`.
- `TRANSITION_CANDIDATE`: supported state change with uniquely resolved predecessor and successor.
- `CORRECTION_CANDIDATE`: explicit correction to a prior published state, preserving the prior state and correction lineage.
- `NON_ADDITIVE_SUMMARY`: aggregate summary that duplicates separately represented component transitions; preserve as source evidence, do not create an additive `p_transition`.
- `WITHDRAWN_SOURCE_ROW`: explicitly withdrawn claim/checkpoint; preserve in audit disposition, do not create a valid checkpoint or transition from it.
- `BLOCKED_APPROXIMATE_VALUE`: source value cannot be represented without loss in the frozen integer field.
- `BLOCKED_ENDPOINT_IDENTITY`: predecessor/successor checkpoint cannot be uniquely resolved.
- `BLOCKED_SEMANTIC_CLASSIFICATION`: transition type or net effect is not supported by the source evidence, including an undated net-summary row.
- `UNALLOCATED_AGGREGATE_TRANSITION`: accepted total change is known but incident-level composition is not; candidate only with aggregate/unallocated component and explicit rationale.
- `HISTORICAL_CONTEXT_ONLY`: source row documents a historical state or note but is not a separate transition.
- `PENDING_GRAPH_REVIEW`: source row is retained for review, but no unique predecessor/successor identity or accepted transition semantics have been established.

### 5.1 Mapping to frozen `transition_type`

- `addition`: a supported increase in the published minimum. A positive signed delta is necessary but not sufficient.
- `withdrawal`: removal of a previously included component or quantity, supported by explicit evidence and rationale.
- `reattribution`: zero net total change with evidenced offsetting component changes. A zero delta without evidenced reattribution is not enough.
- `correction`: explicit correction of a prior published state or transition. Preserve the original checkpoint and transition; use `supersedes_transition_id` only when a prior accepted transition actually exists and is being superseded.

Never infer transition type from the sign of `increment` alone. Interim toll revisions that replace an earlier toll must not be counted as a second addition.

### 5.2 Known special dispositions

- 525→557 (+32): `NON_ADDITIVE_SUMMARY`. Its component transitions carry the underlying changes; this summary must not create a second +32 transition.
- 495→499 (+4): `WITHDRAWN_SOURCE_ROW`. It is not a valid checkpoint or accepted transition.
- 103→100 (-3): candidate `withdrawal`, subject to exact endpoint identity and evidence validation.
- Stage 336 correction 502→498 (-4): candidate `correction` only if the source row is linked to the withdrawn 502 state and the exact predecessor/successor checkpoint identities are resolved. Do not invent a superseded transition ID where the +4 row was never accepted.
- 517→518 (+1): `UNALLOCATED_AGGREGATE_TRANSITION`; it is a published public-minimum addition with no matched incident ID. Preserve it as aggregate/unallocated, not as a fabricated incident contribution.
- 80→81: `BLOCKED_APPROXIMATE_VALUE` until the approximate opening checkpoint can be represented without silently converting `≈80` to exact 80.
- 192→192: `BLOCKED_ENDPOINT_IDENTITY` and `BLOCKED_SEMANTIC_CLASSIFICATION` until the source establishes whether this is a true zero-net reattribution, a repeated snapshot or another historical note.
- Any row with `partially_reconciled` status may be represented only with an explicit partial/unknown composition; it must not be promoted to fully reconciled by arithmetic.

### 5.3 Numeric endpoint candidate matrix

A read-only matrix is maintained at `fatality-ledger/p1-audit/P-CHECKPOINT-TRANSITION-ENDPOINT-CANDIDATES-2026-12-22.csv`, with interpretation notes in its companion README. It enumerates all exact numeric matches for each transition's from/to totals. It does not select predecessor/successor identities. The source inventory is not globally chronological, and future-row numeric matches are not predecessor evidence. The matrix is a review aid only; final edges still require publication/as-of dates, source locators, stage lineage and correction/withdrawal semantics.

## 6. Frozen-schema field rules

### `p_checkpoint`

- `displayed_total` stores the exact integer printed in the source. Where the source presents a lower-bound minimum (for example, `≥610`), preserve the lower-bound qualifier verbatim in `reconciliation_note`; do not describe the number as an exact total.
- The approximate `≈80` anchor is blocked. Do not round, truncate or silently convert it to 80. A schema extension would require a separate versioned schema decision; the current freeze is not changed.
- `published_at` is populated only from an explicit source timestamp. A date-only publication must not be converted to midnight.
- `published_date` and `as_of_date` are separate and are populated only where the source establishes each value.
- `reconciliation_status` maps only to the frozen enum: `reconciled`, `partially_reconciled` or `legacy_unallocated`. A withdrawn row is not forced into one of these states; it is excluded from candidate checkpoint creation and retained in the disposition register.
- `publication_evidence_refs` must point to pinned Git evidence and/or actual source locators. A Git blob ID is a locator/pin, not a fabricated source-version record. Keep `content_digest`, `captured_at` and `source_version_id` null unless independently established under the source-preservation policy.
- `opening_carry_forward_quantity` and evidence refs remain null/empty unless a specific prior claim/claim_source_link exists. Do not create typed references to records that do not exist.

### `p_transition`

- `from_checkpoint_id` and `to_checkpoint_id` must resolve to distinct checkpoint records unless a genuine zero-net reattribution is established; for reattribution, both IDs still identify distinct published states even if totals are equal.
- `signed_total_delta` must equal the destination displayed total minus the predecessor displayed total, while preserving any lower-bound/partial qualifier in the rationale. This arithmetic check does not establish validity.
- Component deltas must sum to the signed total delta only when composition is complete. For partial or unknown composition, use an explicit aggregate/unallocated/unknown component and do not fabricate incident allocations.
- Use `incident_contribution` components only when the referenced `p_contribution` exists and is evidence-backed. No such records are currently authorized.
- `composition_status` is `complete` only when every component is evidenced and reconciled; `partial` when some components are evidenced but a remainder is unresolved; `unknown` when no defensible component decomposition exists.
- `publication_evidence_refs` must preserve the source row and its actual publication locators. URL-only references remain URL-only; do not mint `source_version_id` values.

### `p_contribution`

No `p_contribution` records are in scope for this tranche. The frozen schema requires at least one typed `claim` or `claim_source_link` evidence reference. The current 866 legacy source records are URL-only metadata; source versions and claim-source links remain zero. A public crosswalk incident ID is not a claim record and cannot satisfy this requirement. Keep this family blocked until the evidence graph contains the required records.

## 7. Construction phases and gates

1. **Disposition register (read-only):** assign one disposition to all 227 source rows; pin exact row text, source status, predecessor candidates and rationale. No target IDs.
2. **Checkpoint resolution (read-only):** resolve exact anchors and each candidate transition endpoint into a directed graph. Record ambiguity explicitly; no total-only joins.
3. **Semantic classification (read-only):** classify candidate transitions using evidence and the rules above; validate duplicate, withdrawn, summary, retrospective and correction handling.
4. **Identity skeletons:** after approval, produce separate unallocated skeletons for checkpoint and transition IDs, with source ordinals preserved and zero target IDs.
5. **Separate authorization:** obtain explicit approval for each family allocation. Allocation is all-or-nothing and committed once.
6. **Candidate construction:** only after authorization, generate schema-valid candidate records in staging; do not write to canonical production storage.
7. **Acceptance:** run dedicated graph, chronology, idempotency, duplicate-summary, correction, lower-bound, partial-composition and no-D/A/P-mutation checks. Synthetic fixture expected outcomes are not test results; execute and report them separately.
8. **Contribution tranche:** remain blocked pending verified claims and claim-source lineage.

## 8. Read-only disposition register

### Temporal endpoint review

The temporal endpoint candidate matrix is committed at `fatality-ledger/p1-audit/P-CHECKPOINT-TRANSITION-TEMPORAL-ENDPOINT-CANDIDATES-2026-12-22.csv`, with a companion README. It adds candidate row dates, as-of dates, source order and withdrawn/summary status to the numeric matches, without selecting any identity edge. Three transitions have only later-as-of numeric candidates (530→532, 559→562 and 509→510). The 98→105 row has invalid `net` date fields and summary-like net semantics; it is blocked. These cases remain read-only review items.


The first-pass source-row disposition register is committed at `fatality-ledger/p1-audit/P-CHECKPOINT-TRANSITION-DISPOSITION-REGISTER-2026-12-22.csv`, with a companion README. It covers all 227 pinned source rows exactly once. The register proposes 20 exact checkpoint anchors as candidates; 198 transition rows remain pending graph review; and the explicitly withdrawn, approximate, non-additive, unmatched, zero-delta and correction rows receive conservative special dispositions. These are proposed read-only dispositions only. They do not assign IDs, accept graph edges or create candidate target records.

## 9. Required acceptance invariants

- Every candidate checkpoint has one immutable identity and a pinned source row.
- Every candidate transition has exactly one predecessor and one successor checkpoint identity.
- No checkpoint is deduplicated by total alone.
- No withdrawn checkpoint or withdrawn transition becomes a valid candidate.
- The 525→557 aggregate summary is never applied in addition to its component rows.
- Every accepted transition's signed total delta is arithmetically consistent with its endpoints.
- Corrections preserve prior history and do not mutate prior records.
- Zero-net reattribution requires explicit, offsetting, evidenced component changes.
- Partial or unknown composition remains explicit; no incident-level quantities are inferred.
- The 517→518 unmatched addition remains aggregate/unallocated.
- No injuries, military deaths or out-of-scope quantities enter P.
- No D, A or P value is recomputed or mutated by candidate construction.
- No source version, claim, claim-source link or digest is fabricated.
- Identical retries are idempotent; same key with different content fails closed.

## 10. Approval requested before execution

The following decisions require explicit maintainer approval before the next phase:

1. Approve the proposed series ID `ukraine_civilian_public_minimum`, or provide the canonical series ID.
2. Approve separate UUIDv4 allocation manifests for `p_checkpoint` and `p_transition`, with all-or-nothing allocation and immutable replay.
3. Approve the source-row identity rule based on the pinned inventory's 1-based row ordinal, with append-only future revisions and explicit supersession rather than row rewrites.
4. Approve the disposition and semantic rules in this specification, including exclusion of the approximate anchor, withdrawn rows and non-additive aggregate summary; keep the two unresolved transition starts blocked.

Until these approvals are recorded, this specification remains proposed. The frozen schema, existing 29 mappings, four completed candidate families, canonical ledger and all D/A/P values remain unchanged.
