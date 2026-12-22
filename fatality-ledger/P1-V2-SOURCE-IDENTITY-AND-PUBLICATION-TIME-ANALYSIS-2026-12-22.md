# P1 v2 Source Identity and Publication-Time Mapping Analysis — 2026-12-22

Status: READ-ONLY ANALYSIS / PROPOSED POLICY OPTIONS ONLY  
Legacy source snapshot commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`  
Legacy file: `fatality-ledger/incidents.json`  
Legacy file blob: `d3d14459599ef778f5c869629a47695444918567`  
Target source schema blob: `a5c95cc494c17bb01fbb28fd1baedce0deb62350`  
Target timing schema: `fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json`  
Target schema pins remain PROPOSED, not approved.

## 1. Exact-snapshot census

The pinned legacy file contains 291 incident records and 866 embedded source objects. The 866 source objects have 866 distinct non-empty legacy `source_id` values in this snapshot.

The URL census finds 57 URL values used by more than one source object. Therefore URL is not a safe source identity key and URL-based deduplication would collapse distinct legacy source records. Preserve one candidate v2 source identity per legacy source object; do not merge on URL, publisher, or wording.

This is an exact-snapshot observation, not proof that legacy IDs are globally unique across every historical or future dataset version.

## 2. Candidate deterministic v2 source-ID policy

The v2 source schema requires `source_id` in the form `src_<UUID>`; legacy IDs are descriptive strings and cannot be copied into that field.

Candidate policy for review:

- Derive a UUIDv5 from a fixed, governance-approved namespace UUID and the exact legacy `source_id` string encoded as UTF-8.
- Prefix the canonical lowercase UUID with `src_`.
- Do not normalize, case-fold, trim, transliterate, or otherwise rewrite the legacy ID before derivation.
- Retain the exact legacy ID in a separately governed crosswalk/legacy-identifier field or migration record; do not overload the v2 source ID.
- Make the namespace UUID a versioned, immutable migration policy constant. Do not derive the namespace from a moving branch name, current commit, run timestamp, or URL.
- Fail closed on missing/empty legacy IDs, malformed IDs, duplicate legacy IDs in a pinned input snapshot, or a crosswalk collision.
- Before approval, test determinism, UUID format, case sensitivity, Unicode handling, duplicate detection, repeat-run stability, and compatibility with already-issued v2 IDs.

This is a policy proposal, not an approved algorithm. No namespace UUID is selected here and no target IDs have been generated. A stable namespace must be approved before implementation. The exact-snapshot uniqueness finding supports the candidate one-object-to-one-source expansion, but does not itself establish global identity policy.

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

## 4. Candidate mapping to v2 timing assertions

The v2 `source` record has no `published_at` field. The tranche-two `timing_assertion` schema provides:

- `subject_type = source`
- `subject_id = <the corresponding v2 source_id>`
- `temporal_role = source_publication_time`
- `value_kind = datetime` with `datetime_value` for the 668 date-time strings
- `value_kind = date` with `date_value` for the 190 date-only strings

All other value slots should be null, not inferred. Preserve the original lexical value in `original_wording` if the migration policy requires exact source-string preservation. `evidence_refs` must not be fabricated: the legacy source object's own URL is not, by itself, a v2 source-version, claim, or claim-source-link record. A separate approved evidence-linking policy is required.

For the eight explicit null values, do not create a timing assertion with an invented date. Preserve the explicit-null state in the legacy crosswalk/raw preservation record. This distinction must survive migration reporting.

Do not map `published_at` to `source.created_at`, `source_version.recorded_at`, `source_observation.observed_at`, or `timing_assertion.recorded_at`. Those fields describe different events. The source schema's `created_at` is a v2 record-creation timestamp and requires an explicit migration-time policy; it is not recoverable from the legacy publication date.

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
