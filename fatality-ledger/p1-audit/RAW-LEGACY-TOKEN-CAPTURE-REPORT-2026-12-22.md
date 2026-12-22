# Exact raw legacy JSON token capture — 22 December 2026

## Result

Added `scripts/p1_v2_raw_token_capture.py`, a read-only helper that resolves an RFC 6901 JSON Pointer against exact supplied UTF-8 source bytes and captures:

- `presence_state=present`, with parsed value and SHA-256 of the exact lexical JSON token;
- `presence_state=explicit_null`, with `parsed_value=null` and SHA-256 of the exact `null` token;
- `presence_state=absent`, with no `parsed_value` and no token digest.

The helper preserves lexical distinctions. For example, a source token encoded as `"\\u0061"` parses to the string `a`, but its digest is computed over the original escaped token bytes, not a reserialized `"a"`.

## Validation evidence

The dedicated test file `tests/test_p1_v2_raw_token_capture.py` covers 12 cases:

1. present empty string;
2. explicit JSON null;
3. absent field;
4. escaped string with exact-token hashing;
5. present empty source-ID array;
6. array-index traversal and RFC 6901 escaping;
7. duplicate object member rejection;
8. invalid JSON Pointer escape rejection;
9. invalid UTF-8 and trailing-content rejection;
10. non-JSON numeric constants (`NaN`, `Infinity`) rejection;
11. non-canonical array-index rejection;
12. required source metadata.

GitHub Actions PR run #3066 (run ID `51010034544`) passed 85/85 steps. GitLab backup #8272 (run ID `51010024745`) passed.

## Limits

- The helper hashes exact value-token bytes from the supplied snapshot. It does not itself retrieve or verify the source repository commit, Git blob SHA or whole-file SHA-256; those remain separate source-pin checks.
- It does not generate revision annotations, choose revision kinds, assign annotation IDs, decide array cardinality or execute a mapping.
- It is not yet wired into a production mapping engine.
- The tests are synthetic; no production revision row was transformed and no canonical source data was changed.

**Status:** bounded exact-token capture implementation and synthetic tests PASS; production source-pin verification NOT_RUN; mapping execution NOT_RUN; target v2 generation unauthorized.

## Pinned source field-presence census

A read-only parse of the pinned `incidents.json` source at commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` counted 291 incident records and 375 revision rows. Across the 375 rows: `recorded_at`, `reason`, `source_ids`, `new_value` and `revision_id` are present in all rows; `revision_type` is present in 57 and absent in 318; `old_value` is present in 85 and explicitly null in 290; `ledger_effective_at` is present in 314 and explicitly null in 61. No absent state was conflated with explicit null.

This census establishes parsed presence distribution only. Exact lexical token hashes have not yet been generated across all 375 source rows; the helper's 12 passing tests are synthetic.

## Full pinned-source execution — 22 December

The helper is now wired into the proposal-branch validation workflow after the exact source commit is fetched. The runner retrieves the file with `git show <commit>:<path>`, verifies both the Git blob SHA-1 and exact byte SHA-256 against the mapping-plan source pin, then extracts all revision-field tokens in one parse.

GitHub Actions full push #3097 (run ID `51011135188`) passed **91/91** steps. GitLab backup #8290 (run ID `51011135149`) passed. The retained artifact is `p1-v2-revision-raw-token-capture`, ID `17525014724`.

Verified source:
- Commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`
- Path: `fatality-ledger/incidents.json`
- Git blob SHA-1: `d3d14459599ef778f5c869629a47695444918567`
- Exact byte SHA-256: `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`

Execution totals:
- 291 incident records and 375 revision rows.
- Eight raw fields captured per revision: 3,000 captures.
- 2,682 exact token digests (the remaining 318 are genuinely absent `revision_type` fields and correctly have no token digest).
- Presence counts exactly match the pinned-source census in §6: 318 absent revision types, 290 explicit-null old values and 61 explicit-null effective dates.

The JSON artifact is 1,693,615 bytes with SHA-256 `77b39e11c49a092226773125fd1f69320e9a65d6e0a7dc603b3dbe5880d8f9ef`.

**Interpretation:** exact raw-token provenance is now captured and source-pin-verified for all 375 legacy revision rows. This does not approve any revision kind, target mapping, annotation ID or cardinality; mapping execution remains `NOT_RUN`, no v2 target records were generated, and production data was not mutated.
