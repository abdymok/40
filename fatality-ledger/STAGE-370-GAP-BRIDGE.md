# Stage 370 checkpoint — public minimum and incident-ledger gap bridge

Date: Dec. 16, 2026
Branch: `fatality-gap-bridge-2026-12-16`

## Result

The Dec. 16 morning snapshot was **615 documented deaths in the incident ledger against a public provisional minimum of ≥574**, a raw difference of **41**. That snapshot is the repository state at commit [`d0925c5`](https://github.com/abdymok/40/commit/d0925c5d4b39bdad4b8425e471fc82f25b3a4159), created at 08:41:55 UTC (10:41:55 Kyiv time). It held 260 incident records, 615 deaths, 783 sources and 337 revisions.

The current ledger is **266 records / 631 deaths / 798 sources / 345 revisions**. The public minimum remains **≥580 through Dec. 16**. The current raw difference is **51 (631 − 580)**. This is an aggregate comparison between two datasets with different membership. It is not a list of 51 individually identified missing deaths.

## The 615 / 574 snapshot

At the 08:41:55 UTC snapshot:

- The public minimum had reached ≥574: seven deaths in the Dec. 15 Kyiv ballistic-missile strike, one woman killed in Dnipro, one woman killed in Zaporizhia and one person killed in Kharkiv.
- The incident ledger included the Dnipro, Zaporizhia and Kharkiv deaths, as well as one additional death in Kamianske whose civilian or non-combatant status was unresolved.
- The seven Kyiv deaths were already included in the public minimum but did not yet have an incident record in `incidents.json`.
- Three deaths added to the public minimum after Stage 366 — Oksana Holoveshkina in Pokrovske community and two people killed in separate attacks in Dnipro — were also not yet represented by incident records. They are backfilled in this stage.

The next commit, [`d8bf73a`](https://github.com/abdymok/40/commit/d8bf73aa1afa64277ed77a9636ebb74cc8ce3c83), was created three seconds later and added the Dec. 15 Kyiv incident with seven deaths to the ledger. The public minimum did not rise because those seven deaths were already included.

## Line-by-line movement from the 615 / 574 snapshot

| Change after the snapshot | Ledger change | Public-minimum change | Effect on raw gap |
|---|---:|---:|---:|
| Dec. 15 Kyiv ballistic-missile strike, seven deaths already counted publicly | +7 | 0 | +7 |
| Dec. 16 Kropyvnytsky attack, three deaths | +3 | +3 | 0 |
| Dec. 16 Mariivka private-home strike, one death | +1 | +1 | 0 |
| Dec. 10 Krasnopillia family-car strike, two deaths confirmed Dec. 11 | +2 | +2 | 0 |
| **Subtotal before the Dec. 14 backfill** | **+13** | **+6** | **+7** |
| Dec. 14 Pokrovske community, Oksana Holoveshkina | +1 | 0 | +1 |
| Dec. 14 Dnipro railway-infrastructure strike, 50-year-old man | +1 | 0 | +1 |
| Dec. 14 Dnipro private-enterprise strike, one man | +1 | 0 | +1 |
| **Current change from the 615 / 574 snapshot** | **+16** | **+6** | **+10** |

The first four rows explain the previously reported movement from 615 / 574 to 628 / 580, a raw gap of 48. The three final rows backfill deaths that were already counted publicly but had been omitted from the incident ledger. They raise the ledger to 631 without changing the public minimum. The current gap is therefore 51.

## How the 41-death snapshot gap developed

The 615 / 574 snapshot can also be carried forward from the preceding checkpoints:

1. Stage 366 recorded 610 ledger deaths against ≥560 public deaths, a gap of 50.
2. Stage 367 raised the public minimum by three for deaths already not represented in the ledger: Oksana Holoveshkina and two deaths reported by Dnipro Info in Dnipro. The Richky death was added to both totals. The resulting snapshot was 611 / 564, a gap of 47.
3. Between Stage 367 and the 615 / 574 snapshot, seven Kyiv deaths were added to the public minimum before their ledger record. This reduced the gap by seven. Dnipro's Dec. 15 death, Zaporizhia's Dec. 15 death and Kharkiv's Dec. 16 death were added to both datasets and did not change the gap. The unresolved Kamianske death was added to the ledger only, increasing the gap by one. The net movement was −6, from 47 to 41.
4. The seven Kyiv deaths were then backfilled in the ledger, restoring seven to the raw difference. Kropyvnytsky, Mariivka and Krasnopillia added six deaths to both datasets and did not change the difference.
5. Stage 370 now backfills the three Dec. 14 deaths already present in the public minimum, increasing the ledger-only total by three.

Arithmetic: **50 − 3 − 7 + 1 + 7 + 3 = 51**. The six Kropyvnytsky, Mariivka and Krasnopillia deaths are matched additions and have zero effect on the difference.

## Historical bridge inherited by the Dec. 16 snapshot

The 50-death gap recorded at Stage 366 has a longer, conditional history. Stage 328's independent bridge test gave a **49-death conditional bridge**:

| Historical component | Ledger-minus-public effect |
|---|---:|
| Previously established historical exclusions (25 revisions) | +32 |
| Oct. 8 Bilenke and Kramatorsk evening-car exclusions | +5 |
| Seven further pre-Oct. 12 exclusions | +9 |
| Horodnia Nov. 25 established exclusion | +1 |
| Kyiv Oct. 8 morning death, historical membership indeterminate | +1 |
| Chabany deaths present in the public subtotal but absent from the structured ledger | −3 |
| Kramatorsk bus-strike subtotal overstatement (33 reported, final incident toll 30) | −3 |
| Oct. 14 public-subtotal overstatement | −1 |
| Oct. 16 Kharkiv market public-subtotal overstatement | −1 |
| Nov. 27–Dec. 3 widening | +9 |
| **Conditional bridge** | **+49** |

Stage 339 then recorded one additional Izium death with unresolved civilian or military status, raising the observed gap to 50. Stage 366 still showed a raw gap of 50. Later updates and backfills changed the membership of the two datasets, as itemized above.

The historical bridge is conditional, not a victim-by-victim roster. Stage 328 noted that the Nov. 12 Bilenke death is not separately represented in the component list. If it was not included in the public 288→292 increment, the historical bridge would be one higher and leave a one-death residual. The available sources do not resolve that question. The Oct. 8 Kyiv morning death is formally closed as indeterminate. The Dec. 9 Chernihiv shopping-centre death remains the one open historical-membership question. The Kamianske and Izium deaths remain separate scope-unresolved incidents. None is used as a balancing plug.

## Three Dec. 14 incident records backfilled

The public minimum already included the three deaths by Dec. 14. They were described in the chronology and the Dec. 14 Method reconciliation but did not have incident-level records in `incidents.json`.

1. **Pokrovske community, Nikopol district:** primary-school teacher Oksana Holoveshkina was killed when a Russian FPV drone struck her home while she was conducting an online lesson. Sources: [Hanzha, official Telegram post 33990](https://t.me/dnipropetrovskaODA/33990) and [Ukrainska Pravda, Dec. 14](https://www.pravda.com.ua/eng/news/2026/12/14/8067676/).
2. **Dnipro railway infrastructure:** a 50-year-old man was killed in a separate strike on railway infrastructure. This is distinct from the electric-locomotive strike that killed a woman and is already represented in the ledger. Sources: [Hanzha, official post 33986](https://t.me/dnipropetrovskaODA/33986), [Hanzha's Dec. 14 operational summary, post 33994](https://t.me/dnipropetrovskaODA/33994) and [Ukrinform, Dec. 14](https://www.ukrinform.net/amp/rubric-ato/4195184-russian-attacks-kill-four-and-injure-more-than-20-in-dnipropetrovsk-region-over-one-day.html).
3. **Dnipro private enterprise, Novokodatsky district:** one man was killed in a separate attack on a private enterprise. Sources: [Hanzha, official post 33987](https://t.me/dnipropetrovskaODA/33987), [Hanzha's Dec. 14 operational summary, post 33994](https://t.me/dnipropetrovskaODA/33994) and [Ukrinform, Dec. 14](https://www.ukrinform.net/amp/rubric-ato/4195184-russian-attacks-kill-four-and-injure-more-than-20-in-dnipropetrovsk-region-over-one-day.html).

Each is entered as a distinct civilian incident dated Dec. 14, with `ledger_effective_at: 2026-12-14`. The source record distinguishes the second railway strike from the electric-locomotive strike and the private-enterprise strike from both railway incidents. The three records add three deaths, eight source records and three revisions to the ledger. They do not change the public minimum.

## Current unresolved status

- Historical membership: one open question (Chernihiv) and two formally closed indeterminate cases (Oct. 8 Kyiv and Nov. 12 Bilenke).
- Scope: Kamianske (Dec. 16) and Izium (Dec. 5) remain unresolved as to civilian/non-combatant status and are excluded from the public minimum.
- The four deaths in the Dec. 11 Kyiv car explosion remain outside the Russian-strike civilian minimum. Later reporting identified three as military officers. The fourth was not identified in the reporting checked on Dec. 16.
- No balancing adjustment has been made to either total.
- The immutable v1.0.3 review snapshot remains unchanged.

## Files updated

- `fatality-ledger/incidents.json`: three Dec. 14 incident records added.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: regenerated through Dec. 16. Dec. 14 now totals five records and five deaths.
- `method/index.html`: current ledger totals, backfill explanation and Stage 370 link.
- `fatality-ledger/README.md`, `RESUME-HERE.md` and `HISTORICAL-INCLUSION-QUEUE.md`: current inventory and handover updated.
- `METHOD-TO-LEDGER-RECONCILIATION.md`: this amendment records the line-by-line bridge.

## Validation targets

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Expected ledger totals: 266 records, 631 documented deaths, 798 sources and 345 revisions. Expected CSV export check: 266 rows and 631 deaths.
