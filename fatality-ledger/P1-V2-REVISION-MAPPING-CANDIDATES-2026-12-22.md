# P1 v2 revision mapping candidates — 22 December 2026

**Status:** READ-ONLY CANDIDATE ANALYSIS. No target mapping, cardinality, transformation, schema freeze or migration is approved by this document.

**Source pin:** `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, `fatality-ledger/incidents.json`.

**Target schema pin:** proposed schema files recorded in `config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json` under `target_schema_file_pins`. The relevant current schema is `schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json`, blob `be331e6f5cb1bd8bd98cc6973345ff3d8c39f0cc`.

## 1. Direct preservation candidates

The proposed `revision_annotation` contract now has distinct presence-aware raw capture fields. The following source-to-target paths are direct semantic preservation candidates, not approvals:

| Legacy source pointer template | Candidate target pointer | Important distinction |
|---|---|---|
| `/revision_history/*/old_value` | `/legacy_old_value_raw` | Raw legacy value; preserve present/null/absent and token digest. |
| `/revision_history/*/new_value` | `/legacy_new_value_raw` | Raw legacy value; do not infer a normalized value. |
| `/revision_history/*/ledger_effective_at` | `/legacy_effective_at_raw` | Preserve as legacy effective-date field; do not reinterpret as event, death, report or P-checkpoint time. |
| `/revision_history/*/recorded_at` | `/legacy_recorded_at_raw` | Preserve source timestamp separately from v2 annotation `recorded_at`. |
| `/revision_history/*/reason` | `/legacy_reason_raw` | Preserve legacy reason; do not convert it into v2 rationale. |
| `/revision_history/*/revision_type` | `/legacy_revision_type_raw` | Preserve legacy type; do not infer `proposed_revision_kind`. |
| `/revision_history/*/source_ids` | `/legacy_source_ids_raw` | Preserve the original array; do not reinterpret it as v2 source-version evidence references. |
| `/revision_history/*/revision_id` | `/legacy_revision_id` | Preserve the legacy revision identifier as a distinct identity field. |

The raw capture contract requires a presence state, source commit, source file path, source record ID, source field path and raw-token SHA-256. `parsed_value` is supplementary; it does not replace the original token digest or presence state.

## 2. Collection cardinality

The source `revision_history` is a collection nested within an incident. The natural record-expansion candidate is:

- one incident may contain zero or more legacy revision objects;
- each legacy revision object is a candidate for one `revision_annotation`;
- each listed field is captured within that corresponding annotation.

The maintainer approved the proposal-level cardinality rule in the conversation on 22 December: `one_to_many_variable`, one annotation candidate per source array element in original source order; empty arrays produce zero candidates. The exact registered mapping-plan token is `expand_revision_history_elements_in_source_order`. No sorting, merging or semantic classification is implied. This closes the collection-cardinality question only; it does not allocate annotation IDs or approve inclusion/exclusion semantics.

## 3. Fields deliberately not inferred

- `incident_id`: protected identity. Preserve and link only under the separately approved identity policy; do not regenerate or merge incident identities here.
- `legacy_revision_index`: proposed as the zero-based ordinal of the original source array element. It is provenance, not identity; do not sort the array. The zero-based convention remains a proposal pending approval.
- `proposed_revision_kind`: leave null unless a separately evidenced classification is approved. Legacy `revision_type` remains raw provenance.
- `evidence_refs`: do not manufacture evidence links from legacy `source_ids`; preserve those IDs in `legacy_source_ids_raw` pending a separately reviewed source-identity resolution.
- v2 `recorded_at` and `recorded_by`: migration annotation provenance, not copied from the legacy revision's `recorded_at` or inferred author.

## 4. Remaining decisions and proposed identity policy

The source snapshot contains 375 non-empty `revision_id` values, all unique in this pinned population. The proposed stable v2 annotation-ID policy is:

- Use `rann_` plus a canonical lowercase UUIDv5.
- Proposed namespace candidate (NOT APPROVED): `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`, a one-time UUIDv4 constant for governance review.
- Use the exact legacy `incident_id` and exact legacy `revision_id` as a composite name, serialized as a two-element UTF-8 JSON array with fixed compact separators and no Unicode normalization. This avoids collisions if revision IDs are only locally unique.
- Do not include array index or moving source commit in the identity key. Preserve the original zero-based array ordinal separately as `legacy_revision_index`.
- Fail closed on missing IDs, duplicate composite keys, malformed values, or the same composite key appearing with different raw content in a later source snapshot. A changed row must not silently overwrite an existing annotation; any supersession requires a separately approved correction and identity decision.
- No target annotation IDs are generated by this proposal.

Remaining decisions:
1. Approve or replace the proposed namespace UUID and exact UUIDv5 name encoding.
2. Approve the proposed inclusion boundary: one raw-preservation annotation candidate for every one of the 375 legacy `revision_history` elements, including initial rows and the nine separately crosswalked event-date-correction rows. Those nine remain separately classified in RPT-03 and are not counted as later non-initial revisions.
3. Approve the zero-based source-array ordinal convention for `legacy_revision_index`.
4. Define migration-time `recorded_at`/`recorded_by` provenance separately from the legacy raw `recorded_at`; do not copy the legacy time into the v2 field.
5. Independently review these post-Credis-PASS changes before any mapping is confirmed.

The raw-token capture implementation and full 375-row source-pin-verified execution are complete; they are evidence for preservation, not authorization to map.

No transformation is defined, no mapping is executed, no v2 target record is generated, and no production data is changed.

## 5. Exact raw-token capture implementation — bounded synthetic evidence

A read-only helper now exists at `scripts/p1_v2_raw_token_capture.py`. It resolves an RFC 6901 pointer against exact supplied UTF-8 bytes and records the distinct `present`, `explicit_null` and `absent` states. For present values it hashes the exact lexical JSON token bytes, not a reserialized parsed value. This preserves differences such as an escaped source string token `"\\u0061"` versus the normalized serialization `"a"`.

Twelve synthetic tests cover empty strings, explicit null, absent values, escaped strings, empty arrays, array traversal, pointer escaping, duplicate object keys, malformed pointers, invalid UTF-8, trailing content and non-JSON numeric constants. GitHub Actions PR run #3066 passed 85/85; GitLab backup #8272 passed. The evidence and limits are recorded in `p1-audit/RAW-LEGACY-TOKEN-CAPTURE-REPORT-2026-12-22.md`.

This closes a bounded implementation/test gap only. Source commit/blob/whole-file pin verification remains separate; the helper is not wired into a production mapping engine; no target annotation has been generated; mapping approval, ID generation and cardinality decisions remain open.

## 6. Pinned-source revision field-presence census

A read-only parse of the exact source pin (`e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, `fatality-ledger/incidents.json`) confirms 291 incident records and 375 revision-history rows. Field presence across those 375 rows is:

| Legacy field | Present | Explicit null | Absent |
|---|---:|---:|---:|
| `recorded_at` | 375 | 0 | 0 |
| `reason` | 375 | 0 | 0 |
| `revision_type` | 57 | 0 | 318 |
| `source_ids` | 375 | 0 | 0 |
| `old_value` | 85 | 290 | 0 |
| `new_value` | 375 | 0 | 0 |
| `ledger_effective_at` | 314 | 61 | 0 |
| `revision_id` | 375 | 0 | 0 |

The 318 absent `revision_type` values, 290 explicit-null `old_value` values and 61 explicit-null `ledger_effective_at` values must remain distinct. These are parsed presence counts from the pinned source. Exact lexical token hashes are a separate capture operation; the helper is tested synthetically but has not yet been run across all 375 source rows.

## 7. Full exact-token capture against the pinned 375-row source — PASS

The workflow now executes `scripts/capture_p1_v2_revision_raw_values.py` against the exact pinned source using `git show <commit>:<path>`. The runner verifies the Git blob SHA-1 and exact file-byte SHA-256 before capturing all eight raw revision fields.

GitHub Actions #3097 passed 91/91 steps; GitLab backup #8290 passed. The retained artifact is `p1-v2-revision-raw-token-capture`, ID `17525014724`.

- Source: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, path `fatality-ledger/incidents.json`.
- Git blob SHA-1 verified: `d3d14459599ef778f5c869629a47695444918567`.
- Exact source-byte SHA-256 verified: `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`.
- 291 incidents, 375 revisions, eight fields per revision, 3,000 presence-aware captures.
- 2,682 exact token digests; 318 absent `revision_type` values correctly have no token digest.
- Field presence exactly matches §6; the capture artifact SHA-256 is `77b39e11c49a092226773125fd1f69320e9a65d6e0a7dc603b3dbe5880d8f9ef`.

This closes the source-token capture and pin-verification task for the legacy revision history. It does not approve mapping, revision kinds, target IDs, cardinality or transformations. No v2 target records were generated; mapping execution remains NOT_RUN.


## 8. Approved cardinality and proposed ID/inclusion policy — 22 December

The maintainer-approved mapping plan expands each `revision_history` array element to one annotation candidate in original source order using `one_to_many_variable`. This is proposal-level cardinality, not execution.

Pinned-source identity census: 375 revision rows, 375 non-empty unique `revision_id` values and 375 unique `(incident_id, revision_id)` pairs. The candidate UUIDv5 annotation-ID policy and candidate namespace are specified in §4 but remain NOT APPROVED. No target annotation IDs have been generated.

The proposed inclusion boundary is all 375 raw history elements, one candidate annotation each. Initial rows, later non-initial revisions and the nine separately crosswalked event-date corrections remain distinct in reporting; raw annotation preservation does not turn initial rows into semantic count revisions or fold date corrections into the 75 non-initial non-date rows. All unreviewed semantic kinds remain null.



## 9. V2 annotation recording-time boundary — proposal only

For any future authorized annotation creation, set `revision_annotation.recorded_at` to the actual UTC v2 migration transaction commit time and `recorded_by` to the authenticated migration service principal in the run manifest. Preserve legacy `revision_history.recorded_at` only in `legacy_recorded_at_raw`; do not copy or reinterpret it as the v2 annotation creation time. If the actor cannot be identified, keep `recorded_by` null rather than inventing an identity.

This is a proposal for v2 record provenance, not a migration authorization. No annotation records have been created.


## 10. Approved revision annotation identity and preservation boundary — 22 December 2026

The maintainer approved the following design defaults (Decisions 8–9):

- Namespace: `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`.
- Identifier: `rann_` + lowercase canonical UUIDv5(namespace, name), where name is the exact two-element JSON array `[legacy_incident_id, legacy_revision_id]`, serialized in that order using compact separators, UTF-8, no whitespace and no Unicode normalization.
- Missing, empty, malformed or duplicate composite identities fail closed. The array index is not part of the ID.
- Preserve one raw annotation candidate for every one of the 375 source revision-history elements, including initial rows and the nine separately crosswalked date corrections.
- Preserve the original source-array ordinal as zero-based `legacy_revision_index`.
- Keep the nine date corrections separately identified in reporting. Raw preservation does not classify a revision, make an initial row a count revision, alter P, or change any source-register review status.

Decision 10 also approves v2 annotation creation provenance: actual UTC migration-transaction commit time and authenticated migration principal. The legacy `recorded_at` remains raw capture only and must never populate the v2 creation timestamp.

These are design approvals only. No annotation IDs have been allocated, no annotation records generated and no migration executed.
