# P1 v2 mapping target-write collision audit — 22 December 2026

Status: READ-ONLY SEMANTIC AUDIT. No mapping is confirmed, executed or approved.
Plan: `fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json`
Pinned source: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6:fatality-ledger/incidents.json`
Latest exact source capture: artifact `17538832295`, JSON SHA-256 `923835fe51624e53ad2f78fc186cf16bf81b9df6a6546d860568884a23108638`.

## 1. Finding

The 50-row plan covers three logical source record families—`incident`, `revision` and `source`—but all three are derived from the same pinned `incidents.json` file. The preflight inventory records 291 incident objects, 375 revision-history objects and 866 embedded source objects. The `revision` and `source` families are flattened record-relative views of the nested `incident.revision_history` and `incident.sources` arrays; they are not separate source files.

The plan currently gives both the nested incident view and the flattened child-family view independent candidate mappings to the same v2 target fields. That creates a risk of writing the same underlying source token twice. The 50 target pointers resolving structurally does not resolve this semantic collision.

## 2. Exact projection pairs

### Revision-history projection pairs

| Nested incident row | Flattened revision row | Same source value | Candidate target |
|---|---|---|---|
| LMAP-014 | LMAP-034 | `ledger_effective_at` | `revision_annotation.legacy_effective_at_raw` |
| LMAP-015 | LMAP-035 | `new_value` | `revision_annotation.legacy_new_value_raw` |
| LMAP-016 | LMAP-036 | `old_value` | `revision_annotation.legacy_old_value_raw` |
| LMAP-017 | LMAP-037 | `reason` | `revision_annotation.legacy_reason_raw` |
| LMAP-018 | LMAP-038 | `recorded_at` | `revision_annotation.legacy_recorded_at_raw` |
| LMAP-019 | LMAP-039 | `revision_id` | `revision_annotation.legacy_revision_id` |
| LMAP-020 | LMAP-040 | `revision_type` | `revision_annotation.legacy_revision_type_raw` |
| LMAP-021 | LMAP-041 | `source_ids` parent array | `revision_annotation.legacy_source_ids_raw` |
| LMAP-022 | LMAP-042 | `source_ids/*` child values | `revision_annotation.legacy_source_ids_raw` grouping assertion |

### Embedded-source projection pairs

| Nested incident row | Flattened source row | Same source value | Candidate target |
|---|---|---|---|
| LMAP-026 | LMAP-043 | `notes` | `legacy_mapping.legacy_value_raw` |
| LMAP-027 | LMAP-044 | `published_at` | `source.legacy_field_captures` |
| LMAP-028 | LMAP-045 | `publisher` | `source.publisher` |
| LMAP-029 | LMAP-046 | `source_id` | `legacy_mapping.legacy_value_raw` |
| LMAP-030 | LMAP-047 | `source_type` | `source.source_type` |
| LMAP-031 | LMAP-048 | `supports` parent array | incident capture vs source capture |
| LMAP-032 | LMAP-049 | `supports/*` child values | incident capture vs source capture |
| LMAP-033 | LMAP-050 | `url` | `source.original_url` |

There are 17 explicit same-value projection pairs. Fifteen pairs propose the same target field; the two support-label pairs propose different capture collections (incident vs source). The exact-token capture artifact preserves the original JSON pointer and source identity, so one token digest can be linked to both logical views without executing two target writes.

## 3. Identity anchors that must not become duplicate writes

- Revision annotations: LMAP-012 expands the parent `revision_history` array; LMAP-013 is the expanded-record identity capture; LMAP-019 and LMAP-039 both refer to the same legacy `revision_id` value. The target `legacy_revision_id` must be populated once per annotation. The annotation's v2 ID remains the separately approved UUIDv5 of the ordered incident/revision legacy IDs.
- Source records: LMAP-024 expands the parent `sources` array; LMAP-025 is the expanded-record source-ID capture. The target `source_id` must be populated once per source object, using the separately approved UUIDv5 rule over the exact legacy `source_id`. URLs are not identity keys.
- Parent/child source_ids: LMAP-021/041 preserve the parent array; LMAP-022/042 are ordinal reconciliation assertions. Child assertions must not emit separate evidence links or target records.

## 4. Recommended canonical write policy — decision required

Recommended approach: treat the flattened `revision` and `source` record families as the canonical child-record mapping views, while the original incident nested arrays remain the canonical expansion and byte-provenance source.

1. Keep LMAP-012 and LMAP-024 as parent collection expansions.
2. Keep LMAP-013 and LMAP-025 as the single expanded-record identity capture operations; do not generate a second record from the child-family projection.
3. Use LMAP-034–042 as the only revision child-field target writers. Convert LMAP-014–022 into no-write provenance/projection assertions linked to their canonical revision mapping rows.
4. Use LMAP-043–050 as the only source child-field target writers. Convert LMAP-026–033 into no-write provenance/projection assertions linked to their canonical source mapping rows.
5. Preserve support labels only on the expanded source record through LMAP-048/049. Treat LMAP-031/032 as original-path provenance assertions, not a second incident-level capture write.
6. Keep incident-level fields (including documented deaths, descriptions, locations and classifications) in the incident raw-capture collection. They are not part of these child-family projection pairs.
7. Use one canonical target writer per scalar target field per target record. Projection assertions verify exact value, source ID, original pointer, ordinal and token digest; they never write a target field.

This policy is a recommendation, not maintainer approval. The alternative is to choose the nested incident rows as canonical writers and treat the flattened child-family rows as assertions. Either policy must be applied consistently across all 17 pairs; executing both views as writers is not acceptable without an explicit duplicate-write/reconciliation rule.

## 5. Required schema/plan support

The current mapping-plan role set has no explicit no-write projection role. The current `legacy_mapping` schema requires at least one proposed target for one-to-one records, so it cannot represent a projection assertion without pretending it writes a target.

Before approving the recommended policy, add a proposal-only `source_projection_assertion` role with:
- a required reference to its canonical mapping row;
- exact source pin, source record identity, source pointer and raw-token evidence;
- at least one pinned test reference;
- zero proposed target writes;
- explicit `write_policy: ASSERT_ONLY` (or equivalent closed enum);
- a validator that rejects any target path/write on an assertion row and rejects any canonical target field with more than one writer.

This should be tested against all 17 pairs and the two identity-anchor groups. It must not change D/A/P, create target records, allocate IDs or classify supports/source_ids as evidence links.

## 6. Current state and non-actions

- All 50 mapping rows remain PROVISIONAL; zero CONFIRMED and zero EXECUTED.
- The 50 candidate pointers resolve structurally, and the 50-row provisional record-shape test passes. Neither proves collision-free semantic execution.
- Exact incident/source capture is complete: 291 incidents, 866 source objects, 16,357 token digests. Revision capture is complete for all 375 rows.
- No mapping records, target v2 records, source versions, timing assertions or target IDs have been generated.
- No schema freeze, canonical mutation, D/A/P change, PR merge, migration or release occurred.

## 7. Next bounded action

Obtain one maintainer decision on the canonical writer policy in §4. Then implement the no-write projection role, its cross-row collision validator and 17-pair tests as a proposal-only change. Do not reopen source extraction, pointer resolution, identity derivation or the 70 synthetic acceptance suite unless inputs or contracts change.
