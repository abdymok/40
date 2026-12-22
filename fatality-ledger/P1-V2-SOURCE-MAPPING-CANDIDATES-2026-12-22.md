# P1 v2 source mapping candidates — 22 December 2026

**Status:** READ-ONLY CANDIDATE ANALYSIS. This document does not approve source IDs, field mappings, cardinality, transformations, schema freeze or migration.

**Source pin:** `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, `fatality-ledger/incidents.json`.

**Target schema pin:** the five exact proposed schema-file blob pins in `config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json`.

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

- `/sources/*/source_id`: legacy values are descriptive identifiers (for example, `KRAMATORSK-05-UKRINFORM-2026-10-06`), while the proposed v2 `source_id` requires `src_<UUID>`. A deterministic, collision-resistant ID derivation and legacy-ID crosswalk are required. Blind copying is invalid.
- `/sources/*/published_at`: the proposed `source` record has no `published_at` property. This is a distinct source-publication time and may require a `timing_assertion`; it must not be copied into retrieval time, source-version recording time or ledger-recording time.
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
