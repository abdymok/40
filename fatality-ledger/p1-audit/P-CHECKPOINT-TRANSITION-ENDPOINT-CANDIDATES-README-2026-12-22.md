# P checkpoint transition endpoint candidates — read-only matrix

**Date:** 22 December 2026  
**Status:** NUMERIC MATCH CANDIDATES ONLY — NO IDENTITY RESOLUTION OR EDGE SELECTION  
**Input:** `P-CHECKPOINT-INVENTORY-2026-12-22.csv`  
**Input Git blob:** `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`

## Purpose

This matrix enumerates every numeric-total match that could be relevant to the `from_checkpoint_id` and `to_checkpoint_id` fields for the 203 transition rows. It is a lookup aid only. It does not assert that equal totals are the same checkpoint, does not choose a predecessor or successor, and does not authorize record generation.

## Results

- Transition rows represented: 203.
- Rows with no exact numeric `from_total` match among any other transition destination or anchor: 1.
- Rows with exactly one numeric `from_total` candidate: 181.
- Rows with multiple numeric `from_total` candidates: 21.
- Rows with at least one anchor match: 18.
- Rows with at least one transition-destination match: 201.
- Rows with both anchor and transition-destination matches: 17.

Two rows have no earlier predecessor in source-row order, but their numeric-match profiles differ. The 80→81 row has no exact numeric `from_total` match anywhere in the inventory because the only relevant anchor is approximate `≈80`. The 192→192 row has no earlier anchor or transition destination; the matrix does show a matching destination at later source row 222. That later row cannot be treated as its predecessor. Both remain blocked pending source-evidence resolution.

## Interpretation limits

- Candidate row numbers are 1-based data-row ordinals in the pinned CSV, matching the proposed source-row key convention. `source_csv_line` includes the header line.
- The matrix lists all numeric matches, including withdrawn and non-additive rows; the status and notes columns must be consulted.
- It intentionally does not filter by chronology. The source inventory is not globally chronological: retrospective blocks appear after later current-main rows.
- A candidate list of one is not proof of identity. Resolve using date, as-of date, publication evidence, stage lineage and correction/withdrawal status.
- In particular, 557 has a non-additive aggregate summary and a component transition; 500 has withdrawn and corrected historical checkpoint anchors. Equal totals must not collapse these records.

No checkpoint IDs, transition IDs or P contribution IDs are assigned by this artifact. No source row is mutated.
