# Whole-dataset cross-record resolver — 22 December 2026

## Result

A proposal-branch whole-dataset resolver has been added to `scripts/check_p1_v2_cross_record_references.py` as `resolve_dataset`. The previous fixture-level resolver remains available and unchanged in purpose. The new entry point indexes one supplied dataset's complete record array before resolving references, so references can resolve across source partitions rather than being treated as dangling merely because their target appeared in another fixture/scenario partition.

GitHub Actions PR run #3045 (run ID `51008866554`) passed 85/85 steps. Full push run #3044 (run ID `51008858245`) passed 87/87. GitLab backup #8259 (run ID `51008858054`) passed.

## Behaviors covered by synthetic tests

1. A typed reference resolves when its target record is present elsewhere in the same whole-dataset record array, even when the two records carry different partition labels.
2. A missing target with no external declaration remains `V2-REF-003` and blocks.
3. A missing target declared in an explicit external-reference manifest, with a separately declared exact-format external source pin and reason, becomes `V2-REF-005` and remains blocked until the target content is loaded into the graph.
4. An external-reference declaration without a matching declared pin is rejected.
5. The resolver validates the dataset-pin field shape and digest syntax. It does not claim that the commit/blob/byte pins were independently retrieved or verified.

## Fail-closed boundaries

- The external manifest does not make an external target count as resolved. It documents the boundary and preserves a blocker; only loading the actual target record into the graph can resolve it.
- No UUID-looking free text is inferred to be a reference. Existing schema-derived fixed-target fields and explicit typed-reference objects remain the only reference sources.
- No fixture pack's authoring `execution_status` is changed.
- The output explicitly reports `dataset_pin_verification=NOT_RUN`, `production_dataset_pin_verification=NOT_RUN`, and full history/domain/release/migration validation `NOT_RUN`.
- The tests use synthetic records. The pinned production v2 dataset does not yet exist as a complete generated record set; no whole-production-dataset PASS is claimed.
- No target v2 records, canonical source data, public output, D, A or P values were created or changed.

## Next required evidence

1. Produce or identify the complete v2 record-set artifact without changing canonical source data.
2. Verify its exact repository, commit, path, Git blob SHA and byte SHA-256 against the actual captured bytes.
3. Supply separately pinned external record sets where references legitimately cross dataset boundaries; load those records into the graph before treating the references as resolved.
4. Run the resolver against the complete pinned dataset and retain all findings, including duplicate/ambiguous identity and unresolved-reference evidence under the approved validator contract.
5. Independently review full-dataset lineage and preserve the migration gate as BLOCKED until all remaining domain, persistence, authorization, D/A/P non-mutation, rollback and certification gates pass.

**Status:** synthetic whole-dataset resolver tests PASS; production dataset pin verification NOT_RUN; whole-production graph validation NOT_RUN; migration BLOCKED; certification NOT_RUN.
