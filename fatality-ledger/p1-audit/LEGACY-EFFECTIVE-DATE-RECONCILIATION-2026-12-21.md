# Legacy effective-date reconciliation — 21 December 2026

**Source pin:** `abdymok/40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.

## Scope

This first-pass audit isolates the 42 ordinary numeric increases (after nine delayed-death revisions / ten deaths were separated) that have non-null legacy `ledger_effective_at`. It does **not** equate the legacy date with a certified P quantity or assume that the revision delta was separately added to the public minimum.

## Findings

- 39 rows have a legacy effective date and reason text that supports further checkpoint reconciliation, but the exact historical P checkpoint and quantity still need to be matched.
- Three rows require explicit special treatment:
  1. **Kramatorsk bus strike, 12→30:** the ledger's legacy effective date is Oct. 11, but the published ≈80 snapshot labels 33 deaths as the bus strike. Later City Council and police evidence establish 30 bus deaths. The three-death difference remains unresolved; no reassignment to Bilenke or the evening car strike is justified.
  2. **Komyshuvakha 18→24:** although the legacy effective date is Nov. 3, the source history says this was an interim toll and the Nov. 3 dashboard replaced the 18-death subtotal with 26 rather than separately publishing 24. Do not assign a separate P addition to this +6 revision.
  3. **Komyshuvakha 24→26:** the next update raised the toll to 26. The Nov. 3 public subtotal rose from 192 to 200, replacing the 18-death subtotal with 26. The P increment is therefore +8 relative to the prior P baseline, not merely the revision's +2 delta. Quantity-level attribution must reflect the eight deaths added to P as a group, without double counting the preceding interim 24.
- The remaining 39 are not certified by this report. Their legacy effective dates are preserved, and the CSV carries each original reason and source IDs so the exact checkpoint bridge can be checked row by row.

## Why this matters

A cumulative incident toll revision (for example, 18→24→26) is not the same thing as a new public-minimum addition. The public minimum records what was actually published and when; the incident ledger records the evolving documented toll. The v2 migration must represent both without treating each intermediate count as a new death batch.

## Next work

1. For each of the 39 ordinary rows, match the legacy date and source evidence to the specific P checkpoint and exact quantity.
2. For the two Komyshuvakha rows, record the replacement operation as a single +8 P addition at the Nov. 3 checkpoint, with the 24 intermediate update retained as source history but no separate P addition.
3. Reconcile the Kramatorsk bus 33/30 discrepancy against the full Oct. 11 snapshot and any incident-level sidecar evidence; do not resolve it arithmetically.
4. Keep D (documented deaths), A (accepted contribution) and P (published minimum) separate throughout.

## Safety

Read-only audit only. No canonical incident, revision, effective date, public-minimum checkpoint, schema, export, dashboard, Ladder or Black Square data changed.
