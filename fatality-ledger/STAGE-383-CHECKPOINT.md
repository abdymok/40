# Stage 383 checkpoint — Dec. 17 Ploske fatality reported Dec. 18

Date: Dec. 18, 2026  
Branch: `chrono/2026-12-18-kharkiv-ploske-fatality`  
Base: `main` at `c55635aafcf1997702612502d6346fc92b49fca5`

## Finding

Kharkiv Regional Military Administration head Oleh Synehubov reported that one civilian was killed and two injured in Russian attacks on Kharkiv and eight settlements in Kharkiv region over the preceding day. The person killed was an 86-year-old man in Ploske, Velykyi Burluk community. A 66-year-old man was injured there and a 43-year-old man in Kharkiv.

Primary source: [Oleh Synehubov, Telegram post 28769](https://t.me/synegubov/28769), Dec. 18, 2026, 08:28 Kyiv time.

## Date and location treatment

- Chronology grouping: Dec. 18, the date the official report was published.
- Incident date: Dec. 17, assigned from the report's description of events during the preceding day.
- The exact time of the fatal strike is not specified.
- Ledger location: Ploske, Velykyi Burluk community, Kupiansk district, Kharkiv region.
- This is distinct from the 81-year-old woman killed in Ploske on Nov. 17.

## Decision

Add one civilian death. The two injuries are not included in the fatality register. The single official report supports an `official_only` record.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Provisional public civilian minimum | ≥591 | ≥592 |
| Incident records | 271 | 272 |
| Final documented ledger deaths | 641 | 642 |
| Source records | 834 | 835 |
| Revision records | 355 | 356 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum is a provisional project count, not a complete national total. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing deaths.

## Files updated

- `articles/critical-infrastructure-damage.html` — Dec. 18 chronology item; dashboard, reporting timestamp and running note updated.
- `fatality-ledger/incidents.json` — one new Dec. 17 Ploske civilian fatality record.
- `fatality-ledger/incident-ledger.csv` — regenerated deterministically from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md` — regenerated from canonical JSON.
- `method/index.html` — dated public-minimum reconciliation and current ledger inventory.
- `articles/changes.html` — dated change-log entry.
- `fatality-ledger/README.md` and `RESUME-HERE.md` — current inventory and handover.
- `fatality-ledger/STAGE-383-CHECKPOINT.md` — this checkpoint.

## Validation required

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 272 records, 642 final documented deaths, 835 sources and 356 revisions; confirm the public minimum is ≥592 through Dec. 17. Verify the PR checks and Pages deployment before calling the update published.
