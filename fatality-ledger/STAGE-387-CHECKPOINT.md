# Stage 387 checkpoint — Dec. 19 Cherkasy fatality

Date: Dec. 19, 2026  
Branch: chrono/2026-12-19-cherkasy-fatality  
Base: main

## Finding

Cherkasy Regional Military Administration head Ihor Taburets reported that Russian forces attacked Cherkasy region overnight into Dec. 19 with ballistic missiles and jet-powered drones. In Cherkasy, a 65-year-old man was killed when a residential house caught fire after an aerial target fell in a private sector. Four people were injured; one was hospitalized and three were treated at the scene.

The same report records at least three houses damaged and another destroyed in Cherkasy, windows damaged in five apartment buildings, a critical-infrastructure facility damaged in Cherkasy district, and a private civilian enterprise damaged in Uman district. Further details about the infrastructure facility were withheld for security reasons.

Primary source: [Taburets, official Telegram post 27118](https://t.me/cherkaskaODA/27118), Dec. 19, 05:14 Kyiv time.  
Corroboration: [RBC-Ukraine](https://newsukraine.rbc.ua/news/russia-attacks-cherkasy-region-with-drones-1797663327.html), Dec. 19, 09:18 Kyiv time.

## Decision

Add one civilian death as a distinct Dec. 19 Cherkasy incident. The official regional administration report and RBC-Ukraine corroboration establish the death and location. Four injuries are excluded. The incident is separate from the Dec. 19 Zaporizhia fatality.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Provisional public civilian minimum | ≥595 through Dec. 19 | ≥596 through Dec. 19 |
| Incident records | 275 | 276 |
| Final documented ledger deaths | 645 | 646 |
| Source records | 839 | 841 |
| Revision records | 359 | 360 |
| Raw ledger-minus-public difference | 50 | 50 |

The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing deaths.

## Files updated

- `articles/critical-infrastructure-damage.html` — new Dec. 19 Cherkasy entry and public minimum.
- `fatality-ledger/incidents.json` — one new civilian incident record.
- `fatality-ledger/incident-ledger.csv` — synchronized incident export.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md` — Dec. 19 total updated.
- `method/index.html` — dated public-minimum reconciliation.
- `articles/changes.html` — dated change-log entry.
- `fatality-ledger/README.md` and `RESUME-HERE.md` — current inventory and handover.
- `fatality-ledger/STAGE-387-CHECKPOINT.md` — this checkpoint.

## Validation required

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 276 records, 646 final documented deaths, 841 sources and 360 revisions; confirm the public minimum is ≥596 through Dec. 19. Verify PR checks and Pages deployment before calling the update published.
