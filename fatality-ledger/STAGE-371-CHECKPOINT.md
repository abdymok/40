# Stage 371 checkpoint — Dec. 16 source follow-ups and inclusion decisions

Date: Dec. 16, 2026
Branch: `dec16-chernihiv-source-and-membership-closure`
Base: `main`

## Result

The Dec. 16 public provisional civilian fatality minimum is **≥581**. The incident ledger remains **266 records / 631 documented deaths**, with **803 source records and 345 revisions**. The raw arithmetic difference is **50 (631 − 581)**. It remains an aggregate comparison between datasets with different membership, not a list of 50 individually identified missing deaths.

This checkpoint closes the only open historical-inclusion question, resolves the Dec. 16 Kamianske railway fatality as civilian, updates the fourth victim's identity in the Dec. 11 Kyiv car-explosion note, and confirms the Dec. 10 Sumy family-car follow-up already recorded in Stage 369.

## 1. Chernihiv, Dec. 9 — historical public-minimum membership closed as excluded

The Dec. 9 Russian strike on a shopping centre in central Chernihiv killed one woman. The incident was added to the ledger in Stage 364 on the strength of Reuters' report, but the exact official posts were not then recovered and historical inclusion remained open.

Direct official sources have now been recovered:

- [National Police of Ukraine, Telegram post 84131](https://t.me/UA_National_Police/84131), Dec. 10: reports that a woman's body was found during clearance of the shopping-centre rubble.
- [Chernihiv City Council, Telegram post 5052](https://t.me/chernihivrada/5052), Dec. 10: reports the recovery of the woman's body and 35 injured.
- [Dmytro Bryzhynskyi, Telegram post 4483](https://t.me/bryzynskyi/4483), Dec. 10: confirms that a young woman was killed and her body recovered from the shopping-centre rubble.
- [Reuters, Dec. 9](https://www.reuters.com/world/russian-strike-shopping-centre-northern-ukraine-injures-16-local-official-says-2026-12-09/): independently reported the death and attributed the recovery update to Bryzhynskyi.

The incident remains one civilian death. Its evidence classification is updated from `media_reported` to `official_and_media`. Three official source records are added. The ledger CSV is regenerated. No incident, death or revision count changes.

The public-minimum sequence resolves historical membership. The Dec. 9 public subtotal remained **523**. The Dec. 10 subtotal rose to **525** for two deaths in Sloviansk. The Chernihiv death was not included in either subtotal. The historical-membership question is therefore closed as **excluded**, not indeterminate. Its `ledger_effective_at` remains null because it made no public-minimum contribution. The public minimum does not change.

## 2. Kamianske district, Dec. 16 — railway fatality classified as civilian

At 07:32, Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha reported one person killed in attacks on railway infrastructure in Piatykhatky and Saksahanska communities, Kamianske district. The post did not identify the victim's status, so the death was initially recorded as unresolved and excluded from the public civilian minimum.

Later on Dec. 16, Ukrzaliznytsia Board Chairman Oleksandr Pertsovsky reported that an assistant driver of a commuter electric train on the Prydniprovska Railway had remained in the cab during the strike and was killed. [Interfax-Ukraine, 09:13](https://en.interfax.com.ua/news/general/1252865.html) carried the statement. [MIC, Dec. 16](https://mis.dp.ua/news-ua/pid-chas-nichnoyi-vorozhoyi-ataky-na-zaliznychnu-infrastrukturu-v-kamyanskomu-rajoni-zagynuv-pomichnyk-mashynista) identifies the fatal commuter-train attack as occurring in Kamianske district.

The victim was a railway employee on a civilian commuter service and was not identified as military personnel. The incident is reclassified as `civilian`. The existing death is included in the public minimum from Dec. 16, raising the figure from **≥580 to ≥581**. No new incident or documented death is added. Two source records are added, bringing the source count from 801 to **803**. The existing count revision records the Dec. 16 public-inclusion date and the later evidence. The revision count remains 345.

## 3. Kyiv car explosion, Dec. 11 — fourth victim identified

The four deaths in the Dec. 11 car explosion on Velyka Zhytomyrska Street remain outside the Russian-strike civilian minimum. The incident was separate from a Russian attack and was investigated as a terrorist act.

Later reporting identified the three military officers as Brigadier General Serhii Sirchenko, Lieutenant Colonel Bohdan Kalyniuk and Major Viktor Romaniuk. The fourth victim was identified as **Serhii Ohii**, who had served in the National Guard until June 2025. [RBC-Ukraine, Dec. 11](https://newsukraine.rbc.ua/news/explosion-in-central-kyiv-leaves-people-dead-1797005858.html) reported the four identities and Ohii's former service. The Method page is corrected; no fatality-ledger or public-minimum entry is made for this separate incident.

## 4. Sumy, Dec. 10 — family-car deaths already reconciled

The Dec. 10 drone strike on a civilian family car in Krasnopillia community remains one incident with two civilian deaths. Sumy Regional Military Administration head Oleh Hryhorov confirmed on Dec. 11 that two women aged 41 and 22 were killed and two men aged 18 and 20 were injured. The two deaths are already in the existing incident record and were first included in the public minimum on Dec. 11. No further change is required. See [Stage 369](STAGE-369-CHECKPOINT.md).

## 5. Kyiv alert-series start

The Kyiv air-alert series begins on **Oct. 1, 2026**. Oct. 10 is the date the dashboard was first published, not the start of the alert series. The retrospective alert baseline includes Oct. 1–9. The Dec. 16 dashboard records 473 completed intervals and 15 days, 15 hours, 20 minutes and 53 seconds through the Dec. 16, 04:19 all-clear. The Method page and change log now state this distinction consistently.

## Files updated

- `fatality-ledger/incidents.json`: three direct official Chernihiv sources added; Kamianske record updated with two follow-up sources, civilian classification and Dec. 16 public-inclusion date.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/HISTORICAL-INCLUSION-QUEUE.md`: Chernihiv closed as excluded; no open historical-membership questions remain.
- `fatality-ledger/README.md`, `RESUME-HERE.md` and `DAILY-TOTALS.md`: current scope, inventory and counts refreshed.
- `method/index.html`: public minimum, Kamianske classification, Chernihiv exclusion and Kyiv car-explosion identification updated.
- `articles/critical-infrastructure-damage.html`: dashboard raised to ≥581; Kamianske chronology entry and update history refreshed.
- `articles/changes.html`: material reconciliation and Oct. 1 alert-series start corrected.
- `METHOD-TO-LEDGER-RECONCILIATION.md`: this amendment.

## Validation targets

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Expected ledger totals: **266 records, 631 documented deaths, 803 sources and 345 revisions**. Expected CSV export check: **266 rows and 631 deaths**. Confirm the Method and chronology figures agree at **≥581**, inspect the complete diff, run all required repository checks, and verify the Pages deployment before publication.
