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

## Dated movement after the 615 / 574 snapshot

The Stage 370 checkpoint records the movement from **615 ledger deaths / ≥574 public deaths** (raw gap 41) to **631 / ≥580** (raw gap 51):

| Change | Ledger | Public | Gap movement |
|---|---:|---:|---:|
| Seven Dec. 15 Kyiv deaths backfilled to ledger; already public | +7 | 0 | +7 |
| Kropyvnytsky | +3 | +3 | 0 |
| Mariivka | +1 | +1 | 0 |
| Krasnopillia family-car deaths | +2 | +2 | 0 |
| Three Dec. 14 public-minimum deaths backfilled to ledger | +3 | 0 | +3 |
| **Net** | **+16** | **+6** | **+10** |

After Stage 370, the Kamianske railway employee was reclassified and included in the public minimum without a ledger-count change, reducing the gap from 51 to 50. Subsequent Richky, Zaporizhia, Lubny and Kharkiv reconciliations added six deaths to both datasets, leaving the gap unchanged. The current totals are **637 / ≥587**, raw gap **50**.

This movement table is an exact snapshot-to-snapshot accounting of the cited checkpoints. It does not resolve the separate conditional historical bridge or identify every person represented by its aggregate components.

## How to use the companion CSV

- Positive values mean ledger deaths in excess of the public subtotal; negative values mean public subtotal deaths not represented in the ledger or a public overstatement.
- `alternative_effect_if_unresolved` is a conditional branch, not part of the base sum.
- `disposition` is the current documented treatment.
- The CSV is an audit index of aggregate bridge components, **not** a list of people and **not** an input to the public-minimum calculation.

## Per-death migration status

The per-death register remains the authoritative place to adjudicate individual accounting units. Revision dates and source pointers are triage signals only. Every row remains `public_status=unassessed` until a human-reviewed decision has a source trail and reviewer provenance. See [PUBLIC-INCLUSION-MODEL-v1.md](PUBLIC-INCLUSION-MODEL-v1.md) and [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md).


## Per-death adjudication cross-check — 17 December 2026

The register now contains **587 included / 47 excluded / 3 deferred / 0 unassessed** accounting units. Ten previously deferred units were resolved: nine aggregate or settlement-level residuals whose official totals can be reconciled against separately represented deaths, and one Kharkiv Nov. 26 fatality whose initial university attribution was corrected to a private-house location. The included-unit count matches the current public headline ≥587.

This match is a strong ledger-backed cross-check, **not a completed independent reconstruction of every historical public-subtotal component**. The Kyiv Oct. 8 morning and Bilenke Nov. 12 membership questions remain formally indeterminate; the Dec. 5 Izium death remains scope unresolved. The historical bridge also retains public-only Chabany deaths, subtotal overstatements and the Nov. 27–Dec. 3 period widening. Those components must be reconciled explicitly; they are not to be silently netted against per-death rows or treated as identified people.

See [the per-death adjudication note](PUBLIC-INCLUSION-ADJUDICATION-2026-12-17.md) and [the review queue](PUBLIC-INCLUSION-REVIEW-QUEUE.md). The public pages and headline have not been changed by this register work.


## Complete movement bridge from Stage 366 to the current snapshot

The directly observed Stage 366 baseline was **610 ledger / ≥560 public**, raw gap **50**. The subsequent movements are now itemized in the companion CSV:

| Transition | Ledger change | Public change | Gap effect | Resulting gap |
|---|---:|---:|---:|---:|
| Stage 366 baseline | 610 | ≥560 | — | 50 |
| Stage 367: Holoveshkina + two Dnipro deaths entered publicly before ledger backfill | 0 | +3 | −3 | 47 |
| Stage 367: Richky father death added to both | +1 | +1 | 0 | 47 |
| Stage 367 → Stage 370: seven Kyiv deaths added publicly before ledger backfill | 0 | +7 | −7 | 40 |
| Stage 367 → Stage 370: Dnipro, Zaporizhia and Kharkiv matched additions | +3 | +3 | 0 | 40 |
| Stage 367 → Stage 370: Kamianske railway death added to ledger only while status unresolved | +1 | 0 | +1 | 41 |
| Stage 370: seven Kyiv deaths backfilled to ledger | +7 | 0 | +7 | 48 |
| Stage 370: Kropyvnytsky, Mariivka and Krasnopillia matched additions | +6 | +6 | 0 | 48 |
| Stage 370: three Dec. 14 public-only deaths backfilled to ledger | +3 | 0 | +3 | 51 |
| Stage 371: Kamianske railway death included publicly after civilian classification | 0 | +1 | −1 | 50 |
| Stage 374–378: Richky daughter, Zaporizhia, Lubny and Kharkiv matched additions | +6 | +6 | 0 | 50 |

Thus Stage 366→Stage 370 contributes **−9** to the raw gap, and Stage 370→current contributes **+9**. The net movement from the observed Stage 366 gap to the current raw gap is zero: **50 → 50**. This is an arithmetic reconciliation of the two datasets' movement, not proof that every public-minimum unit has a matching person-level ledger row.

The Stage 328 conditional bridge (+49) is an earlier, separate historical decomposition. It must not be added to the Stage 366 baseline or the post-Stage-366 movements. The Oct. 22 ≈121→≈123 change was a scope/method reclassification from a selected-incident subtotal to a nationwide minimum; no two incident-level deaths were identified. That transition is retained as unallocated and is not treated as two additional people.

## Chabany public-only component: source review reopened

The three Chabany deaths remain in the historical public subtotal but are absent from the structured incident ledger. A fresh source check has recovered direct posts from the Kyiv Regional Prosecutor's Office and National Police of Ukraine, both reporting three people killed and four injured (preliminary), with corroboration from Reuters, Suspilne, Ukrainska Pravda and Ukraine Evidence Hub. The official sources are [Prosecutor's Office post 4533](https://t.me/s/press_kobl/4533) and [National Police post 59062](https://t.me/s/UA_National_Police/59062). Independent coverage includes [Reuters](https://www.reuters.com/world/europe/russian-drone-strike-kills-three-near-kyiv-ukrainian-prosecutors-say-2026-10-20/), [Suspilne](https://suspilne.media/amp/kyiv/1431889-e-zagibli-ta-travmovani-u-cabanah-na-kiivsini-vnaslidok-obstrilu-rf-zagorilisa-avtivki/), [Ukrainska Pravda](https://www.pravda.com.ua/eng/news/2026/10/20/8058860/) and [Ukraine Evidence Hub case file cf-21](https://ukraine-evidence.org/case-files/cf-21).

Stage 63's earlier statement that the source basis was insufficiently verified should be reconsidered against these recovered official reports and the current SOP rule to count reported deaths unless a person is specifically identified as military. The sources still describe the three-death figure as preliminary, and the current incident ledger has no Chabany record. This is a genuine editorial/source-quality decision: do not backfill the canonical ledger or alter any public total until the decision is recorded. The public-only component remains an explicit bridge caveat.

