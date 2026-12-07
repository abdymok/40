# Stage 340 checkpoint — Dec. 7 Zaporizhia fatality and alert update

Recorded: 2026-12-07 16:23 Kyiv time

## Public fatality minimum

Zaporizhia Regional Military Administration head Mykhailo Semikin reported one person killed in an attack on Dniprovsky district of Zaporizhia. Separate updates reported two women and a 35-year-old man injured in Voznesenivsky district. Two cars were damaged and another caught fire.

The death is added once to the public civilian fatality minimum, from 517 to 518 through Dec. 7. The three injuries are excluded. The incident is recorded as one death with three official source records.

Sources:
- https://t.me/zoda_gov_ua/69722 — Dec. 7, 13:01
- https://t.me/zoda_gov_ua/69723 — Dec. 7, 13:12
- https://t.me/zoda_gov_ua/69725 — Dec. 7, 14:49

## Incident ledger

The exported CSV already contained three Dec. 7 incidents (Kryvyi Rih, Izium and the Naftogaz facility) that were not yet present in `incidents.json`. Those three source-backed records are now brought into the structured JSON ledger, and the Zaporizhia incident is added.

Current ledger inventory:
- 242 incident records
- 754 source records
- 568 final documented deaths
- 319 revision entries

The ledger sum is not the public running minimum. The raw arithmetic difference remains 50, including the existing scope-unresolved Izium death and the established historical reconciliation bridge.

## Kyiv air alerts

The supplied alerts.in.ua history lists five completed Kyiv citywide alerts on Dec. 7:
- 09:27–09:42 — 14 minutes reported
- 10:20–10:34 — 13 minutes
- 11:00–11:17 — 17 minutes
- 12:47–12:57 — 10 minutes
- 15:56–16:14 — 18 minutes

These add 72 minutes and five completed alerts to the Dec. 6 baseline. The cumulative dashboard now shows 448 completed alerts and 15 days, 19 minutes and 53 seconds through the 16:14 all-clear. The 10:28 explosion report is not a separate alert. Reported durations are retained where they differ by one minute from endpoint subtraction.

## Files updated

- `articles/critical-infrastructure-damage.html`
- `method/index.html`
- `fatality-ledger/incidents.json`
- `fatality-ledger/incident-ledger.csv`
- `fatality-ledger/DAILY-TOTALS.md`
- `fatality-ledger/daily-totals.csv`
- `fatality-ledger/README.md`

Validation still required before merge: `python3 scripts/validate_fatality_ledger.py` and `python3 scripts/check_chronology.py`.
