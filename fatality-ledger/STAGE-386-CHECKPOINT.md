# Stage 386 checkpoint — Dec. 19 Zaporizhia fatality

Date: Dec. 19, 2026  
Branch: chrono/2026-12-19-zaporizhia-fatality  
Base: main

## Finding

Zaporizhia Regional Military Administration head Mykhailo Semikin reported that a 44-year-old man was killed in an attack on Voznesenivsky district overnight into Dec. 19. The report sequence also described damage to a multi-storey residential building and a fire.

Primary source: [Semikin, official Telegram post 70149](https://t.me/zoda_gov_ua/70149), Dec. 19.  
Corroboration: [Interfax-Ukraine](https://interfax.com.ua/news/general/1255004.html), Dec. 19, 02:02 Kyiv time.

A separate attack in Dniprovsky district damaged three private houses and caused a fire that rescuers extinguished. It is not combined with the Voznesenivsky fatality incident. No death was reported in the Dniprovsky update. Injury counts are excluded.

## Decision

Add one civilian death as a distinct Dec. 19 Voznesenivsky-district incident. The official statement and Interfax-Ukraine corroboration establish the death and location. No aggregate overlap was identified in the existing ledger or the public minimum through Dec. 17.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Provisional public civilian minimum | ≥594 through Dec. 17 | ≥595 through Dec. 19 |
| Incident records | 274 | 275 |
| Final documented ledger deaths | 644 | 645 |
| Source records | 837 | 839 |
| Revision records | 358 | 359 |
| Raw ledger-minus-public difference | 50 | 50 |

The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing deaths.

## Files updated

- `articles/critical-infrastructure-damage.html` — Dec. 19 Zaporizhia entry, dashboard minimum and update timestamp.
- `fatality-ledger/incidents.json` — one new civilian incident record.
- `fatality-ledger/incident-ledger.csv` — regenerated deterministically.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md` — Dec. 19 total added.
- `method/index.html` — dated public-minimum reconciliation and current ledger inventory.
- `articles/changes.html` — dated change-log entry.
- `fatality-ledger/README.md` and `RESUME-HERE.md` — current inventory and handover.
- `fatality-ledger/STAGE-386-CHECKPOINT.md` — this checkpoint.

## Validation required

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 275 records, 645 final documented deaths, 839 sources and 359 revisions; confirm the public minimum is ≥595 through Dec. 19. Verify PR checks and Pages deployment before calling the update published.
