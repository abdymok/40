# Public-minimum / incident-ledger bridge — structured audit note

**Position:** 17 December 2026  
**Canonical ledger:** 269 records / 637 documented deaths  
**Public provisional minimum:** ≥587 through Dec. 16  
**Raw arithmetic difference:** 50 (637 − 587)

This document structures the historical bridge without converting aggregate arithmetic into a fictitious victim roster. The accompanying `PUBLIC-MINIMUM-BRIDGE.csv` preserves the components, their signs, and the unresolved caveats.

## Historical Stage 328 bridge

Stage 328's conditional bridge totals **49**:

| Component | Ledger-minus-public effect |
|---|---:|
| Previously established historical exclusions | +32 |
| Oct. 8 Bilenke and Kramatorsk evening-car exclusions | +5 |
| Seven further pre-Oct. 12 exclusions | +9 |
| Horodnia Nov. 25 exclusion | +1 |
| Kyiv Oct. 8 morning death, membership indeterminate | +1 |
| Chabany public-only deaths absent from structured ledger | −3 |
| Kramatorsk bus-strike public-subtotal overstatement | −3 |
| Oct. 14 public-subtotal overstatement | −1 |
| Oct. 16 Kharkiv market public-subtotal overstatement | −1 |
| Nov. 27–Dec. 3 widening | +9 |
| **Conditional bridge** | **+49** |

The Nov. 12 Bilenke death is not separately represented in the component list. Stage 328 states that if it was not included in the public 288→292 increment, the bridge would be one higher. That membership remains formally closed as indeterminate. The Kyiv Oct. 8 morning death is also closed as indeterminate. Neither case may be settled by forcing the bridge to equal a later raw difference.

## Later ledger/public movements

- **Dec. 9 Chernihiv:** one civilian death was added to the ledger. Dated public subtotals show it was not included; Stage 371 formally closed the case as an exclusion.
- **Dec. 5 Izium:** one death remains unresolved as civilian or military and is excluded from the public minimum.
- **Dec. 16 Kamianske railway employee:** initially ledger-only while status was unresolved; later identified as a commuter-train assistant driver, classified civilian and included in the public minimum. This removes its prior ledger-only contribution to the raw gap.
- **Dec. 14 backfills:** three deaths already in the public minimum but missing from the ledger were backfilled in Stage 370; these add three to the ledger without increasing the public minimum.
- **Other matched additions:** later reconciliations, including Richky, Zaporizhia, Lubny and Kharkiv, added deaths to both the ledger and public minimum. They change the totals but not the raw difference.

The current raw difference of 50 is an arithmetic check, not proof that each historical component has been individually mapped to a current accounting unit. The Bilenke caveat and the Kyiv morning indeterminate case remain visible. No balancing adjustment has been made.

## How to use the companion CSV

- Positive values mean ledger deaths in excess of the public subtotal; negative values mean public subtotal deaths not represented in the ledger or a public overstatement.
- `alternative_effect_if_unresolved` is a conditional branch, not part of the base sum.
- `disposition` is the current documented treatment.
- The CSV is an audit index of aggregate bridge components, **not** a list of people and **not** an input to the public-minimum calculation.

## Per-death migration status

The per-death register remains the authoritative place to adjudicate individual accounting units. Revision dates and source pointers are triage signals only. Every row remains `public_status=unassessed` until a human-reviewed decision has a source trail and reviewer provenance. See [PUBLIC-INCLUSION-MODEL-v1.md](PUBLIC-INCLUSION-MODEL-v1.md) and [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md).
