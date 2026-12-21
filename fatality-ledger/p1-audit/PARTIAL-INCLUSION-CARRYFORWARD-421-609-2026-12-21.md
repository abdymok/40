# Partial-inclusion carry-forward review: P=421 through P=609 — 21 December 2026

**Status:** read-only negative-match review; not a final P=609 quantity adjudication.

## Finding

The nine candidate incidents in the pinned Ladder v1.0.3 export have incident-specific public-minimum allocations supported through P=421, or P=427 for the Oct. 22 Zaporizhia missile strike. The current P checkpoint inventory extends through P=609.

A search of every post-421 transition in that inventory finds no later named P increment for any of the nine candidate incident IDs. The 518→609 post-snapshot increments likewise contain none of them. The 421→518 carry-forward includes aggregate and residual transitions whose incident membership is not fully recoverable. Therefore, the evidence does not support assigning any of those aggregate additions to the nine candidates, but it also does not prove that none of their remaining deaths were carried within an unallocated aggregate.

The correct result is a boundary statement, not a forced total: the checkpoint-supported quantities below remain the last incident-specific allocations; the composition of the aggregate carry-forward remains unresolved for these records. Do not update the approved nine/19 decision record or convert the 14 remainder deaths into final historical exclusions at P=609 without stronger evidence.

## Nine-record crosswalk

| Incident | D | A | P included at last specific boundary | P excluded at that boundary | Boundary |
|---|---:|---:|---:|---:|---:|
| Kyiv Solomiansky shop, Oct. 8 | 3 | 3 | 2 | 1 | 421 |
| Zaporizhia residential glide-bomb strike, Oct. 10 | 23 | 23 | 20 | 3 | 421 |
| Nova Vodolaha central park, Oct. 19 | 6 | 6 | 6 | 0 | 421 |
| Lozova central market, Oct. 22 | 5 | 5 | 2 | 3 | 421 |
| Zaporizhia missile strike, Oct. 22 | 3 | 3 | 2 | 1 | 427 |
| Izium public-health institution, Oct. 29 | 5 | 5 | 4 | 1 | 421 |
| Dnipro morning strike, Nov. 3 | 2 | 2 | 1 | 1 | 421 |
| Kharkiv Saltivsky district drone strike, Nov. 11 | 2 | 2 | 1 | 1 | 421 |
| Chornomorsk market, Nov. 11 | 4 | 4 | 1 | 3 | 421 |
| **Total** | **53** | **53** | **39** | **14** | |

Thus, at the last incident-specific evidence boundary, eight records are partial and Nova Vodolaha is fully included. The 39 included and 14 excluded quantities sum to 53. These are sums across different checkpoint boundaries, not a single public subtotal.

## Carry-forward search

The inventory was checked from P=421 through P=609. It contains explicit incident allocations for the 421→427 and 427→435 bridges, then a series of itemized public additions through 609. None of the nine candidate IDs appears as a later P increment. The 421→518 sequence is not wholly incident-complete: some residuals and carried-forward totals remain aggregate or unallocated, including the 427→484 and 484→518 carry-forward. The P inventory records the public transitions, but an aggregate checkpoint does not disclose which previously documented incident deaths it contains.

The 518→609 post-snapshot increments are incident-identified and none names these nine candidates. The separate Berislav 608→609 addition is also unrelated. This confirms the absence of a later named P allocation, not the absence of a possible contribution hidden inside an unallocated historical subtotal.

## Consequences for P1 schema-v2 review

- Keep the 39 / 14 incident-specific allocation as the last supported boundary result.
- Keep Nova Vodolaha fully included by P=421, based on Stages 38–39, 98 and 100.
- Keep the eight partial records' remainder quantities unallocated at P=609 until a source or recovered snapshot establishes membership.
- Do not use D−P arithmetic to allocate the aggregate carry-forward.
- Do not rewrite the approved nine/19 decision record. This report is a source-bounded follow-up for user review.
- No canonical incidents.json, revision history, ledger_effective_at, scope decision, public total, export, dashboard, Ladder or Black Square file changed.

## Machine-readable review

PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv records all nine candidate incidents, their last incident-specific boundary, and the absence of a later named P increment. It explicitly leaves P=609 membership unresolved where the aggregate carry-forward cannot be allocated.

## Sources

- Original partial-inclusion audit: PARTIAL-INCLUSION-AUDIT-2026-12-21.md.
- Original nine-record crosswalk: PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv.
- P checkpoint inventory, 421→609: P-CHECKPOINT-INVENTORY-2026-12-21.csv.
- Stage 38, 39, 98, 100, 106, 109, 121–138, 159, 171 and 227, as referenced in the original crosswalk.
- P1 schema-v2 design: fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md.

**Decision boundary:** This report does not certify the historical P membership of the 14 remainder deaths through Dec. 20. It identifies exactly what is supported and what remains unallocated.
