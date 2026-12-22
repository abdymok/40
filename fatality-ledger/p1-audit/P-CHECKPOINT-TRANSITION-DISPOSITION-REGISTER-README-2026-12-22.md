# P checkpoint and transition source-row disposition register — proposed

**Date:** 22 December 2026  
**Status:** READ-ONLY PROPOSED DISPOSITIONS — NO ID ALLOCATION OR TARGET RECORD GENERATION  
**Source inventory blob:** `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`  
**Endpoint matrix:** `P-CHECKPOINT-TRANSITION-ENDPOINT-CANDIDATES-2026-12-22.csv`

## Coverage

Every one of the 227 source rows is represented exactly once, keyed by its 1-based data-row ordinal in the pinned inventory. The register preserves the source fields and records a proposed disposition, semantic hint, endpoint-review status and rationale.

| Proposed disposition | Rows |
|---|---:|
| `BLOCKED_APPROXIMATE_VALUE` | 2 |
| `BLOCKED_ENDPOINT_IDENTITY` | 1 |
| `BLOCKED_SEMANTIC_CLASSIFICATION` | 1 |
| `CHECKPOINT_CANDIDATE` | 20 |
| `NON_ADDITIVE_SUMMARY` | 1 |
| `PENDING_GRAPH_REVIEW` | 198 |
| `UNALLOCATED_AGGREGATE_TRANSITION` | 1 |
| `WITHDRAWN_SOURCE_ROW` | 3 |

## Important limits

- These are first-pass read-only dispositions, not accepted mappings or migration records.
- `CHECKPOINT_CANDIDATE` means only that an exact, non-withdrawn anchor is eligible for further identity review. It does not assign a checkpoint ID.
- `PENDING_GRAPH_REVIEW` rows have not been accepted as transitions. Numeric total matches are candidates only; no graph edges are selected.
- The approximate `≈80` anchor and 80→81 transition are blocked under the frozen integer field.
- The two withdrawn anchors and withdrawn 495→499 row are excluded from candidate record creation.
- 525→557 is a non-additive summary, not an additional transition.
- 517→518 is retained as aggregate/unallocated; it is not converted into an incident contribution.
- The Stage 336 correction 502→498 is blocked because its predecessor is the withdrawn P=502 checkpoint and the frozen schema has no withdrawn checkpoint status.
- 192→192 is blocked; zero delta alone does not prove reattribution.
- No IDs, claims, source versions, claim-source links or candidate target records are created.

The register is subject to the proposed P-family specification and requires maintainer approval before any identity allocation or candidate construction.
