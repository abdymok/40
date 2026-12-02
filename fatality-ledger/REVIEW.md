# Weekly second-review spot check

A second reviewer should spot-check 10 incidents each ISO week.

## Select the sample

Run:

```bash
python scripts/sample_for_review.py
```

The script reads `fatality-ledger/incidents.json`, derives its random seed from the current ISO year and week, and prints 10 incident IDs with their date, location, documented death count and source URLs. The same ledger and ISO week produce the same sample, so the selection is reproducible. To review a different week, pass an ISO week in `YYYY-Www` form:

```bash
python scripts/sample_for_review.py 2026-W49
```

## Review each incident

A reviewer who did not make the original entry should independently reopen every listed source and confirm:

1. The reported incident date matches the ledger's `incident_date`.
2. The reported place matches the ledger's settlement and district, where specified.
3. The source supports the recorded final `documented_deaths` figure, rather than an interim toll or a regional aggregate.
4. The source refers to the same incident and does not create a duplicate or overlap with another ledger record.

If a source is unavailable or does not support a field, record that explicitly. Do not silently change the ledger during the review. Corrections should be proposed in a separate pull request with source evidence and revision history.

## Record the results

Create `fatality-ledger/reviews/YYYY-Www.md` for the reviewed ISO week. Record the reviewer, review date, sample seed/week, all 10 incident IDs, source URLs checked, and the result for date, place, death count and overlap. Note any inaccessible sources, discrepancies, follow-up actions and the pull request that resolves each issue. Do not describe the sample as a statistical audit or as proof that unreviewed records are correct.
