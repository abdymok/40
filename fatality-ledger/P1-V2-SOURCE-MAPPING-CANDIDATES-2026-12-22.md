# P1 v2 source mapping candidates — 22 December 2026

**Status:** READ-ONLY CANDIDATE ANALYSIS. This document does not approve source IDs, field mappings, cardinality, transformations, schema freeze or migration.

**Source pin:** `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, `fatality-ledger/incidents.json`.

**Target schema pin:** the six exact proposed schema-file blob pins in `config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json`.

## 1. Pinned source census

The pinned legacy snapshot contains:
- 291 incident records;
- 866 embedded source objects across incident `sources` arrays;
- 866 distinct legacy `source_id` values in that snapshot;
- no repeated legacy source IDs in the 866 embedded objects.

This supports a candidate one-source-object-to-one-v2-source-record expansion for this exact snapshot. It does not establish a reusable global identity policy, nor does it prove that two distinct legacy IDs can never refer to the same underlying publication.

## 2. Direct field candidates

The proposed v2 `source` schema has `original_url`, `publisher` and `source_type`. The following are direct field-name/meaning candidates:

| Legacy source pointer template | Candidate v2 record | Candidate target pointer | Boundary |
|---|---|---|---|
| `/sources/*/url` | `source` | `/original_url` | Preserve exact URL; normalization/canonicalization is not authorized. |
| `/sources/*/publisher` | `source` | `/publisher` | Preserve source attribution wording; do not rewrite publisher identity. |
| `/sources/*/source_type` | `source` | `/source_type` | Requires exact vocabulary compatibility check; no silent vocabulary substitution. |

These are candidates only. The source schema's required fields, record IDs and source-version relationship still need to be satisfied under an approved deterministic policy.

## 3. Fields that must not be copied by resemblance

- `/sources/*/source_id`: legacy values are descriptive identifiers (for example, `KRAMATORSK-05-UKRINFORM-2026-10-06`), while the proposed v2 `source_id` requires `src_<UUID>`. A deterministic UUIDv5 derivation and exact legacy-ID crosswalk are proposed. Candidate namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc` is NOT APPROVED; no IDs have been generated. Blind copying is invalid.
- `/sources/*/published_at`: preserve the exact value and presence state in `source.legacy_field_captures`, retaining date-versus-datetime lexical kind. Under Decision 128, do not create a `timing_assertion` without a `publication_time` claim and exact source-version evidence lineage. Do not copy it into retrieval time, source-version recording time or ledger-recording time.
- `/sources/*/supports`: the legacy support labels are not v2 source IDs or source-version evidence references. They require a separately specified vocabulary/claim-link interpretation; preserve raw values and leave semantic mapping blocked.
- `/sources/*/notes`: the proposed `source` schema has no equivalent notes field. Do not force notes into `title`, preserved wording or an assessment rationale without a separately approved semantic rule.

## 4. Identity and cardinality boundary

The pinned snapshot has one unique legacy source ID per embedded source object, so one-to-one expansion is a plausible candidate for this snapshot. Before confirmation, specify:
1. a deterministic v2 `src_<UUID>` derivation from the exact source pin and legacy source ID;
2. collision detection and uniqueness validation;
3. whether URL-equivalent but differently identified source objects remain separate source records;
4. a durable legacy-ID-to-v2-ID crosswalk;
5. source-version creation and linkage rules, including how the original publication timestamp is represented.

Do not merge records solely because URLs appear similar. Do not generate source IDs or target records during this read-only analysis.

No mapping is executed, no v2 source record is generated, and no production data is changed.


## Publication-time reconciliation — Decision 128 (22 Dec 2026)

The maintainer-approved date-versus-datetime preservation rule is implemented at the legacy-capture layer, not as direct creation of a `timing_assertion`. The legacy `published_at` values are preserved with exact presence state and raw token provenance in `source.legacy_field_captures`, with date-versus-datetime kind retained from the exact source value. This is required by the earlier approved Decision 128: normalized publication time is claim-only and requires a `publication_time` claim, a linked `timing_assertion`, and exact source-version evidence links/locators. A legacy timestamp alone cannot manufacture that evidence chain. No midnight, timezone or precision is inferred; no timing assertion is created by this mapping row.


## 6. V2 record-creation time and source-version boundary — proposal only

The required v2 `source.created_at` is not recoverable from legacy `published_at`. The following conservative operational rule is proposed:

- Set `source.created_at` to the actual UTC commit timestamp of the authorized v2 migration transaction that creates the source record. Record that timestamp in the migration-run manifest. Do not backdate it from publication, retrieval or ledger timestamps.
- Set `source.created_by` to the authenticated migration service principal recorded in that run manifest. If the runtime cannot identify the actor, preserve null rather than inventing an identity.
- Set `source.current_version_id = null` for metadata-only legacy source objects. The legacy object contains a URL and attribution metadata, not a verified archived copy or content snapshot.
- Do not create a `source_version` or `source_observation` solely because a legacy source object exists. Create a source version only after exact content/copy evidence is captured and its locator/digest and capture event are verified; then `source_version.recorded_at` is the actual v2 transaction time, not legacy `published_at`.
- Do not create a source observation without a separately evidenced observation/retrieval time. Publication time remains raw capture and claim-only under Decision 128.

This proposal preserves the distinction between source publication, source retrieval/observation, source-version recording and v2 source-record creation. It is NOT APPROVED; no source records or source versions have been generated.



## 7. Approved source identity policy — 22 December 2026

The maintainer approved the following deterministic identity rule (Decision 7):

- Namespace: `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`.
- Identifier: `src_` + lowercase canonical UUIDv5(namespace, exact legacy `source_id` string).
- Input is the exact legacy string encoded as UTF-8. No trimming, Unicode normalization, case-folding, URL canonicalization or URL-based deduplication is permitted.
- Repeated URL values do not collapse distinct legacy source identities; all 866 legacy source IDs remain separate identity inputs.

This is an approved design rule only. No source IDs have been allocated or generated, and the mapping remains unexecuted.
