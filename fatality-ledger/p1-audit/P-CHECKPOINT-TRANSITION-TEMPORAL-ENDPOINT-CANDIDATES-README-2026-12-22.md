# P transition temporal endpoint candidates — read-only review matrix

**Date:** 22 December 2026  
**Status:** READ-ONLY DATE COMPARISON — NO CHECKPOINT IDENTITY OR GRAPH EDGE SELECTED  
**Input inventory blob:** `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`

## Purpose

The numeric endpoint matrix lists exact total matches. This companion matrix adds source-row dates, as-of dates, row order and candidate status so reviewers can see whether a numeric match is earlier, contemporaneous, later, withdrawn, a non-additive summary or otherwise unresolved.

The matrix does not choose a predecessor. A date relation is a review clue, not proof of checkpoint identity.

## Results

- 203 transition rows examined.
- 229 candidate rows (including one explicit no-match row).
- Transition-level temporal profiles:
  - NO_NUMERIC_CANDIDATE: 1
  - ONLY_EARLIER_AS_OF: 61
  - ONLY_SAME_AS_OF: 136
  - ONLY_LATER_AS_OF: 3
  - MIXED_AS_OF_RELATIONS: 1
  - UNKNOWN_DATE_ONLY: 1
- 2 transitions have at least one candidate with an invalid or unavailable date.

Three transitions have only later-as-of numeric predecessor candidates: row 22 (530→532), row 27 (559→562), row 209 (509→510). They remain blocked.
One transition, 80→81, has no exact numeric predecessor candidate because the source anchor is approximate ≈80.
The 192→192 row has a matching total only at a later source-row ordinal (row 222), not an earlier source row; zero delta does not establish reattribution.
The 98→105 row at source row 67 has literal `net` in both date fields. Those are invalid date values; its note describes a net summary combining several changes. It is blocked from transition construction pending classification.

## Temporal comparison rules

- Candidate and transition as-of dates are compared only when they are valid ISO calendar dates (`YYYY-MM-DD`).
- Invalid values such as `net` are not coerced, parsed or treated as dates; the relation is `UNKNOWN_DATE`.
- `EARLIER_AS_OF`, `SAME_AS_OF` and `LATER_AS_OF` describe only date ordering. They do not establish identity or publication sequence.
- `source_order_relation` is also descriptive only. The inventory is not globally chronological.
- Withdrawn and aggregate-summary candidates are retained in the matrix but explicitly marked as excluded from ordinary predecessor selection.

No target IDs or candidate records are created.
