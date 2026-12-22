# Partial-inclusion carry-forward review: P=421 through P=609 — 21 December 2026

**Status:** read-only P=609 boundary adjudication completed on the current checkpoint inventory; no canonical or public data changed.

## Finding

The nine candidate incidents in the pinned Ladder v1.0.3 export have incident-specific allocations at their last specific checkpoints: P=421 for eight incidents and P=427 for the Oct. 22 Zaporizhia missile strike. The current checkpoint inventory extends through P=609.

The full 421→609 bridge has now been arithmetically and incident-level rechecked. It contains 91 transition rows. Three are non-additive or invalid for summing: 495→499 (+4) is withdrawn; 525→537 (+12) is a component subtotal; and 525→557 (+32) is an aggregate summary of its component transitions. The remaining **88 additive transitions sum exactly +188**, equal to 609−421. Of those 88, 87 have incident IDs; the sole unmatched row, 517→518 (+1), is explicitly described as a new Dec. 7 Sloviansk death and does not concern any candidate incident. The five previously blank Nov. 27 bridge rows have now been assigned their matching incident IDs from the completed initial-record crosswalk.

None of the nine candidate IDs appears in any additive 421→609 transition. The 14 remainder deaths are therefore **not included in the public minimum through P=609**. This closes the previously open aggregate-membership question for this pinned checkpoint sequence; it does not change the earlier incident-specific allocation at P=421 or the public total.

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

At the incident-specific boundary, eight records are partial and Nova Vodolaha is fully included. The 39 included and 14 remainder quantities sum to 53. The new 421→609 bridge review establishes that none of the 14 remainder deaths entered P by Dec. 20; the 39/14 split is therefore retained through P=609.

## Carry-forward search

The inventory was checked from P=421 through P=609. The exact arithmetic is:

- 91 transition rows in the inventory.
- 88 additive transitions, summing to +188.
- One withdrawn +4 provisional checkpoint (495→499), excluded from the valid series.
- One +12 component subtotal (525→537) and one +32 aggregate summary (525→557), both excluded from the sum because their component increments are already counted.
- The 88 additive rows reconcile exactly to P=609 from P=421.

The 517→518 +1 row is the only additive transition without an incident ID. Its note identifies a Dec. 7 Sloviansk death as a new city-level public addition; it is not one of the nine older candidate incidents. All other additive transitions have incident IDs, including the five Nov. 27 transitions whose IDs were added during this review. The 518→609 additions and the separate Berislav 608→609 addition likewise do not identify any of the nine candidates.

Accordingly, there is no unallocated aggregate addition left in the 421→609 inventory that could carry the 14 remainder deaths. The 14 remain outside P through Dec. 20.

## Consequences for P1 schema-v2 review

- Retain the 39 included / 14 remainder allocation; the 14 remain outside P through P=609.
- Keep Nova Vodolaha fully included (six of six) by P=421, based on Stages 38–39, 98 and 100.
- Close the eight partial records as partial inclusions with their remaining quantities excluded from the public minimum through Dec. 20.
- Do not use D−P arithmetic; the conclusion follows from the fully reconciled additive checkpoint sequence.
- Do not rewrite the original draft decision record's nine/19 statement before maintainer approval. This follow-up report records the evidence boundary and is not a canonical data migration.
- No canonical incidents.json, revision history, ledger_effective_at, scope decision, public total, canonical/public export, dashboard, Ladder or Black Square file changed.

## Machine-readable review

PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv records all nine candidate incidents, their last incident-specific boundary, and the P=609 outcome. The eight remainder quantities (14 deaths total) remain outside P through Dec. 20; Nova Vodolaha is fully included.

## Sources

- Original partial-inclusion audit: PARTIAL-INCLUSION-AUDIT-2026-12-21.md.
- Original nine-record crosswalk: PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv.
- P checkpoint inventory, 421→609: P-CHECKPOINT-INVENTORY-2026-12-21.csv.
- Stage 38, 39, 98, 100, 106, 109, 121–138, 159, 171 and 227, as referenced in the original crosswalk.
- P1 schema-v2 design: fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md.

**Decision boundary:** The 14 remainder deaths are not included in the public minimum through P=609 (Dec. 20, 2026). No subtraction from or correction to the public P=609 total is made or recommended.


**A-measure qualification:** The `legacy_export_A_label` field in the companion CSV reproduces the legacy export value for provenance only. This P carry-forward review does not independently adjudicate A for the nine candidate incidents; A remains uncertified under the P1 decision record.


## Inventory classification correction — 22 December 2026

The machine-readable P checkpoint inventory now marks the 525→537 (+12) component subtotal and 525→557 (+32) aggregate summary as `itemized_increment`, not additive `reconciled_increment`. This matches the arithmetic rule already stated above: both rows are non-additive summaries and must not be counted on top of their component transitions. The 495→499 (+4) row remains `withdrawn`.

The 91-row 421→609 transition set therefore contains 88 additive rows summing exactly +188 (=609−421): 86 ordinary reconciled increments, one retrospective increment and the one unmatched 517→518 public addition. The unmatched +1 is described as a separate Dec. 7 Sloviansk death but remains without a canonical incident ID. The other 87 additive rows have incident IDs. No one of the nine candidate incident IDs appears in the 88 additive transitions.
