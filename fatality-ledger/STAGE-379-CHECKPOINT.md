# Stage 379 checkpoint — Dec. 16 Stepne missed-fatality reconciliation

Date: Dec. 17, 2026  
Branch: `dec17-stepne-missed-fatality-reconciliation`  
Base: `main`

## Finding

A source sweep found that the Dec. 16 attack on a civilian car in Stepne, Zaporizhia district, had been omitted from both the chronology and the canonical incident ledger. Zaporizhia Regional Military Administration head Mykhailo Semikin reported that a 10-year-old girl was killed.

Primary source: [Semikin's official Telegram post](https://t.me/zoda_gov_ua/70068).  
Corroboration: [Ukrinform, Dec. 16, 16:13](https://www.ukrinform.ua/rubric-regions/4195947-na-zaporizzi-rosiani-atakuvali-avto-zaginula-ditina.html); [LB.ua, Dec. 16, 16:04](https://lb.ua/society/2026/12/16/788857_unaslidok_rosiyskogo_teroru.html).  
The official and media accounts agree on the incident, location and one death. The weapon and exact incident time are not stated in the official source. No injury figure is incorporated.

## Decision

Add one civilian fatality to the Dec. 16 incident record. Retain Dec. 16 as the event date; record Dec. 17 as the reconciliation date. Do not add a second incident for the same event and do not count injuries.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Public civilian minimum | ≥587 | ≥588 |
| Incident records | 269 | 270 |
| Documented deaths | 637 | 638 |
| Source records | 815 | 818 |
| Revision records | 351 | 352 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum remains a provisional project minimum, not a complete national count. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing people.

## Files updated

- `fatality-ledger/incidents.json` — one Stepne incident, three source records and one fatality revision.
- `fatality-ledger/incident-ledger.csv` — regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md` — Dec. 16 and overall totals refreshed.
- `articles/critical-infrastructure-damage.html` — Stepne chronology entry and current dashboard/footer totals.
- `method/index.html` — reconciliation note and current export totals.
- `articles/changes.html` — correction summary and dated audit note.
- `fatality-ledger/README.md` and `fatality-ledger/RESUME-HERE.md` — current inventory and handover.

## Validation required

```bash
python scripts/validate_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 270 records, 638 deaths, 818 sources and 352 revisions. Inspect the rendered Dec. 16 chronology entry, the ≥588 dashboard, the Method totals and the live Pages deployment. No historical incident or prior entry is to be removed.
