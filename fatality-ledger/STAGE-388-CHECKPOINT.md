# Stage 388 checkpoint — Dec. 19 Zaporizhia additional fatalities reported Dec. 20

Date: Dec. 20, 2026  
Branch: `chrono/2026-12-20-zaporizhia-fatalities`  
Base: `main` at `6e17507a48eb91e26641019a60c5ad0588497928`

## Finding

At 00:26 Kyiv time on Dec. 20, the State Emergency Service of Ukraine (DSNS) reported that Russian airstrikes on Zaporizhia had killed three people and injured 20. It said blast waves and debris damaged residential buildings, eight passenger cars burned at two locations, and rescue operations were complete.

Reuters separately reported that two people were killed in two incidents in Zaporizhia on Saturday, Dec. 19, and one person was killed there on Friday, Dec. 18. The Friday death is already recorded as the 44-year-old man killed in the late-evening Voznesenivsky attack. The Kyiv Independent noted that it was not immediately clear whether the DSNS aggregate included casualties from earlier reported attacks.

## Decision and treatment

- Add two civilian deaths for the two Saturday, Dec. 19 incidents reported by Reuters, citing Zaporizhia Regional Military Administration head Mykhailo Semikin.
- Keep the earlier Friday death as its existing record; do not count it again.
- The two new deaths are recorded at city level. The available reports do not identify the victims or specify their districts.
- The DSNS aggregate is retained as corroborating context, not added as three further deaths.
- The 20 injuries are excluded.
- Add a concise chronology follow-up under Dec. 19, with the DSNS publication time (Dec. 20, 00:26) shown as the source time.

Primary source: [DSNS Ukraine, official Telegram channel](https://t.me/dsns_telegram), Dec. 20, 00:26 Kyiv time.  
Corroboration: [Reuters, Dec. 19, 23:32 Kyiv time](​https://www.reuters.com/world/russian-shelling-kills-two-ukraines-zaporizhzhia-governor-says-2026-12-19/), reporting two deaths on Saturday and one on Friday; [The Kyiv Independent, Dec. 20, 03:53](​https://kyivindependent.com/russian-airstrikes-kill-3-injure-20-in-zaporizhzhia/), reporting the DSNS/Interior Ministry aggregate and noting uncertainty about overlap with earlier reports.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Provisional public civilian minimum | ≥596 | ≥598 |
| Incident records | 276 | 277 |
| Final documented ledger deaths | 646 | 648 |
| Source records | 841 | 844 |
| Revision records | 360 | 361 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum remains provisional. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing deaths.

## Files updated

- `articles/critical-infrastructure-damage.html` — concise Dec. 19 Zaporizhia follow-up; dashboard minimum and update time.
- `fatality-ledger/incidents.json` — two additional Dec. 19 civilian deaths, recorded at city level.
- `fatality-ledger/incident-ledger.csv` — regenerated row for the new incident.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md` — Dec. 19 now has three records and four documented deaths.
- `method/index.html` — dated public-minimum reconciliation.
- `articles/changes.html` — dated change-log entry.
- `fatality-ledger/README.md` and `RESUME-HERE.md` — current inventory and handover.
- `fatality-ledger/STAGE-388-CHECKPOINT.md` — this checkpoint.

## Validation required

```bash
python scripts/validate_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 277 records, 648 final documented deaths, 844 sources and 361 revisions; confirm the provisional public minimum is ≥598 through Dec. 19. Inspect the full diff, PR checks and Pages deployment before calling the update published.
