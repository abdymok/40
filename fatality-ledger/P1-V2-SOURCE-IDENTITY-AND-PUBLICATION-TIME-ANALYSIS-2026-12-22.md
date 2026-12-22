# P1 v2 Source Identity and Publication-Time Mapping Analysis — 2026-12-22

Status: READ-ONLY ANALYSIS / SOURCE-VERSION POLICY APPROVED 22 DECEMBER 2026  
Legacy source snapshot commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`  
Legacy file: `fatality-ledger/incidents.json`  
Legacy file blob: `d3d14459599ef778f5c869629a47695444918567`  
Target source schema blob: `e06eca291299826020f91d08c18163f8bdd34d83`  
Target timing schema: `fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json`  
Target schema pins remain PROPOSED, not approved.

## 1. Exact-snapshot census

The pinned legacy file contains 291 incident records and 866 embedded source objects. The 866 source objects have 866 distinct non-empty legacy `source_id` values in this snapshot.

The URL census finds 57 URL values used by more than one source object. Therefore URL is not a safe source identity key and URL-based deduplication would collapse distinct legacy source records. Preserve one candidate v2 source identity per legacy source object; do not merge on URL, publisher, or wording.

This is an exact-snapshot observation, not proof that legacy IDs are globally unique across every historical or future dataset version.

## 2. Candidate deterministic v2 source-ID policy

The v2 source schema requires `source_id` in the form `src_<UUID>`; legacy IDs are descriptive strings and cannot be copied into that field.

Candidate policy for review:

- Derive a UUIDv5 from one fixed namespace UUID and the exact legacy `source_id` UTF-8 string.
- Proposed namespace candidate (NOT APPROVED): `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`. This is a one-time UUIDv4 constant proposed for governance review, not derived from a source ID, URL, branch, commit or run timestamp. If approved, freeze it as the immutable namespace for source-ID policy version 1; never rotate it for later snapshots.
- Prefix the canonical lowercase UUIDv5 result with `src_`.
- Do not normalize, case-fold, trim, transliterate, or otherwise rewrite the legacy ID before derivation. The exact original string is the UUIDv5 name input.
- Retain the exact legacy ID in the separately governed `legacy_mapping` crosswalk; do not overload the v2 source ID.
- Fail closed on missing/empty IDs, duplicate legacy IDs within one pinned snapshot, malformed values, crosswalk collisions, or an existing v2 ID that conflicts with the deterministic result. The same exact legacy ID in a later snapshot must resolve to the same v2 ID; a changed content record under that same ID requires review rather than minting a second identity.
- Before approval, test determinism, UUID format, case sensitivity, Unicode handling, duplicate detection, repeat-run stability, and compatibility with already-issued v2 IDs. Keep URL-based deduplication prohibited.

This is a concrete proposal, not an approved algorithm. The namespace candidate and transformation remain unapproved; no target IDs have been generated. The exact-snapshot uniqueness finding supports one candidate v2 source identity per legacy source object, but does not establish global identity policy.

## 2A. Legacy-ID crosswalk record shape available in the proposed schema

The tranche-three `legacy_mapping` record family provides a candidate place to preserve the exact legacy source ID without adding a non-schema field to the v2 `source` record.

Candidate one-to-one mapping record:

- `source_record_type = source`
- `source_record_id = <exact legacy source_id>`
- `source_field_path = /source_id`
- `legacy_value_raw` captures the original string and its pinned source location/presence state
- `proposed_targets` contains one target: `target_record_type = source`, `target_field_path = /source_id`
- the target transformation is the proposed deterministic UUIDv5 derivation described above
- `mapping_cardinality = one_to_one`

This is a schema-supported crosswalk shape, not an approved or populated mapping. The transformation specification, test references, evidence reference, approval reference, mapping-record ID policy, and approved namespace UUID remain prerequisites. The mapping must stay provisional/blocked until those prerequisites are met.

During this review, the `legacy_mapping` schema was found to require three undeclared legacy properties, which made conforming records impossible. Those stale requirements were removed; a regression test now checks that required properties are declared. The mapping plan's tranche-three schema pin was updated to the corrected schema blob `8f1d1bb01ecfbe75129be21e99dbec75996b7714`, introduced at commit `2e71230f85c11c6d7e0416500647e81af063c227`.

## 3. Legacy publication-time census

Across the 866 source objects, `published_at` is:

| Legacy value shape | Count |
| --- | ---: |
| ISO date-time strings | 668 |
| ISO date-only strings | 190 |
| Explicit null | 8 |
| Absent | 0 |

The date-only values must remain dates. Do not invent a midnight time, timezone, or time precision. The eight explicit nulls must remain distinguishable from dates and from absent values in the preservation crosswalk.

## 4. Publication-time preservation under Decision 128

The v2 `source` record has no semantic `published_at` property. The current proposal therefore preserves the legacy value in `source.legacy_field_captures` using `field_path = /published_at` and the common presence-aware capture structure.

- The exact lexical value is retained in `parsed_value` and its raw-token digest/source locator are retained with the capture.
- Date-only strings remain date-shaped strings; offset-aware datetime strings remain datetime-shaped strings. The exact lexical shape is not converted, rounded, timezone-normalized or upgraded.
- The eight explicit null values remain explicit-null captures. An absent field remains absent and is not converted into null.
- This mapping does not create a `timing_assertion`.

Under approved Decision 128, a normalized publication-time assertion is claim-only: it requires a `publication_time` claim, a linked `timing_assertion`, and exact source-version evidence links/locators. A legacy timestamp and its URL alone cannot manufacture that evidence chain. The proposed raw capture preserves the source fact without asserting that the claim/evidence chain exists.

Do not map `published_at` to `source.created_at`, `source_version.recorded_at`, `source_observation.observed_at`, or `timing_assertion.recorded_at`. Those fields describe different events. The source schema's `created_at` is a v2 record-creation timestamp and requires a separate explicit migration-time policy; it is not recoverable from the legacy publication date.

## 5. Incident dates are a separate temporal subject

The pinned snapshot has an `incident_date` string on all 291 incident records. This is a candidate `timing_assertion` with `subject_type = incident` and `temporal_role = event_time`, using `value_kind = date` and `date_value`, subject to source-level review of the date's meaning and any existing incident-date corrections.

Do not use `last_verified_date` as event time. It is a verification/update date and must remain distinct. Any original wording, correction lineage, evidence references, and supersession rules require a separate mapping decision.

## 6. Explicit non-decisions and safety boundary

- No URL-based source merging or deduplication.
- No legacy source ID copied into the v2 UUID field.
- No namespace UUID selected; no v2 IDs generated.
- No publication timestamps converted to dates or midnight datetimes.
- No null/absent state collapsed.
- No publication date treated as retrieval, observation, record-creation, or ledger-recording time.
- No evidence references inferred from URLs or legacy `supports` labels.
- No source or timing records generated, no transformation executed, and no production data mutated.

Open decisions for a later approval package: namespace UUID ownership/versioning; handling of IDs introduced in later snapshots; evidence-linking semantics; record-creation timestamp policy; and incident-date correction/supersession mapping.


## 5. Source identity crosswalk skeleton — 22 December 2026

A proposal-only source identity crosswalk skeleton now enumerates all 866 embedded source objects in exact source order. It contains 866 unique legacy source IDs, one row per source object, with every `target_source_id` null and allocation status `PENDING_SEPARATE_AUTHORIZATION`. The skeleton preserves both the global source-object ordinal and the original per-incident source-array ordinal.

The pinned source contains 57 URL values reused by multiple source objects. URL-based deduplication is explicitly unauthorized; these source objects remain distinct by their exact legacy source IDs. The candidate UUIDv5 namespace described in §2 remains NOT APPROVED. No target source IDs have been generated.

The skeleton is at `fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json`; the new validator `scripts/check_p1_v2_source_identity_crosswalk.py` verifies all 866 rows against the exact pinned Git blob and byte SHA-256, source-array order, exact IDs, and the zero-target-allocation boundary. Synthetic tests cover duplicate IDs, attempted target allocation, ordinal gaps, URL deduplication, bad pins and pointer/ordinal mismatch. The validator is read-only and creates no v2 records.



## 7. Approved source-version and claim-link evidence gate — 22 December 2026

The maintainer approved the conservative rule:

- A legacy URL, publisher, title, source type or `published_at` value is metadata, not proof that the external content was captured.
- Metadata-only source records retain `current_version_id = null`.
- Do not create a `source_version` until an exact archived source copy or verified content snapshot exists and is recorded with a verifiable locator, content digest and capture timestamp.
- A URL by itself is not a qualifying copy. A URL locator is acceptable only when the associated captured content digest and capture timestamp independently identify the preserved copy.
- A `claim_source_link` must reference an actual `source_version_id`; do not infer claim links from legacy URLs or `supports` labels.
- Legacy `published_at` remains presence-aware raw metadata in `source.legacy_field_captures`. It does not populate `current_version_id`, create a source version, or create a publication-time claim/timing assertion.
- A source observation may record metadata-only or inaccessible outcomes with a null `source_version_id`; it must not pretend a content snapshot exists.

The proposed core schema now requires a non-null preserved-copy reference for every `source_version`, including a non-empty content digest, capture timestamp and version identifier. The read-only policy validator `scripts/check_p1_v2_source_version_evidence_policy.py` checks this contract, the required claim-link version reference, and the raw-only publication-time mapping. Focused regression tests reject null copy references, missing digests/capture times, metadata-to-version mapping and claim links without a version reference.

This is a policy/schema gate only. No source versions, claim links, source observations, or target records were generated. Existing source identity crosswalk remains unallocated; all 50 legacy mappings remain PROVISIONAL.
