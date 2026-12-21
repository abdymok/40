# Ordinary count-increase audit — 21 December 2026

**Source pin:** `abdymok/40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`. 285 incidents / D=658 / 369 revisions.

## Scope

This review isolates the 56 implicit numeric count increases remaining after the nine delayed-death candidates (ten deaths) were separated. The complete row-level inventory is in the CSV.

## Results

- 42 revisions have a non-null legacy `ledger_effective_at`. This is preserved as historical metadata, **not** treated as a certified P allocation or proof that the increment was independently added to a public subtotal.
- 14 revisions have null legacy `ledger_effective_at`:
  - 7 interim or superseded reports for which no separate P addition is established;
  - 7 established historical-subtotal exclusions.
- No null-effective-date row in this 56-row subset fell into an unclassified/manual bucket under the reason review.

| Preliminary bucket | Rows |
|---|---:|
| Legacy effective date present; P allocation still needs checkpoint reconciliation | 42 |
| Interim/superseded; no separate P addition established | 7 |
| Established historical exclusion | 7 |
| **Total** | **56** |

## Important examples

- **Pryluky:** four same-day interim toll revisions (14→16→18→19→20) are not four separate P additions. The final 22-death toll is the one represented in the Oct. 11 ≈80 snapshot.
- **Kramatorsk bus strike:** 30→33 is a superseded conflicting report. The Oct. 11 snapshot nevertheless displays 33. The City Council and later police response establish 30 for the bus strike, while the Council separately lists Bilenke and the evening car attack. The historical 33 allocation remains unresolved; do not reassign the three deaths without evidence.
- **Sloviansk high-rise:** 1→6 is an interim toll; 6→9 is the final nine-death figure explicitly added in the Oct. 21 bridge.
- **Nova Vodolaha:** the preliminary 3→6 report was corrected to five; the later fifth-to-sixth death is separately classified as delayed death (REV-004), not an ordinary count increase.
- **Komyshuvakha:** successive reports are cumulative toll updates, not independent batches. In particular, the 18→24 update was superseded by the later 26 figure before the Nov. 3 dashboard replacement; do not add 24 and 26 together.
- **Dymer:** body-recovery increases through 11 are ordinary toll updates; the 11→12 revision is a separate delayed hospital death and is classified separately.
- **Izium public-health institution:** the fifth employee death is an established exclusion from the historical 421 subtotal, despite its presence in the documented ledger.

## Required next reconciliation

1. Match all 42 non-null legacy effective dates to the contemporaneous P checkpoint and the precise increment or replacement operation. A date alone does not prove a death quantity was independently added.
2. Preserve all seven interim/superseded tolls as source history; only the later final toll or separately evidenced increments can contribute to P.
3. Preserve all seven established exclusions with source and checkpoint evidence; do not turn a D correction into a retroactive P subtraction.
4. Reconcile the Kramatorsk 33-versus-30 bus figure against the full Oct. 11 snapshot and any incident-level sidecar evidence. Do not allocate the difference by arithmetic.

## Safety

This is a read-only inventory and triage. All 56 rows are marked for separate checkpoint-membership reconciliation. No canonical incident/revision, effective date, schema, public minimum, dashboard, Ladder or Black Square data changed.
