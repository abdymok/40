# Stage 374 checkpoint — Richky second fatality

Date: Dec. 17, 2026  
Branch: `dec17-richky-second-fatality-mainline`  
Base: `main` at `f568d1311f87cbc3442e592ed46cfb1211e69ad3`

## Evidence and incident treatment

- Hryhorov's Dec. 14, 23:29 post reported that a Russian drone struck a private house in Richky community, Sumy district. A 51-year-old man was found dead during the response; his 13-year-old daughter was hospitalized with severe burns. [Original official post](https://t.me/hryhorov_oleg/3790).
- Interfax-Ukraine reported on Dec. 15 at 21:06, citing Hryhorov, that the daughter had died in hospital. [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1252747.html).
- The existing Dec. 14 incident is revised from one death to two. The original incident date and chronology placement are retained. No separate Dec. 15 incident is created.
- Injuries are not counted.

## Public-minimum inclusion dates

- The father's death first entered the running minimum on Dec. 15. The initial incident revision therefore has `ledger_effective_at: 2026-12-15`, matching the Method page's ≥565 through Dec. 14 to ≥566 through Dec. 15 sequence.
- The daughter's death was reported on Dec. 15 at 21:06 and incorporated in the Dec. 16 update. The second revision has `recorded_at: 2026-12-15T21:06:00+02:00` and `ledger_effective_at: 2026-12-16`.
- The public minimum rises from ≥581 to ≥582 through Dec. 16. Both deaths remain attached to the Dec. 14 incident.

## Accounting after revision

- Incident records: **266** (unchanged)
- Documented deaths: **632** (from 631)
- Source records: **805** (from 804)
- Revisions: **347** (from 346)
- Provisional public civilian minimum: **≥582** (from ≥581 through Dec. 16)
- Raw ledger-minus-public difference: **50 (632 − 582)**

The Dec. 14 incident-date distribution changes from **5 records / 5 deaths** to **5 records / 6 deaths**. Dec. 15 is unchanged.

## Files updated

- `fatality-ledger/incidents.json`: revised the Richky incident to two deaths, added the Interfax-Ukraine source and appended revision 002; corrected the two public-inclusion dates.
- `fatality-ledger/incident-ledger.csv`: regenerated Richky row.
- `fatality-ledger/DAILY-TOTALS.md`: Dec. 14 and grand totals updated.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover refreshed.
- `articles/critical-infrastructure-damage.html`: existing Richky chronology entry updated; original anchor and Dec. 14 placement retained; public minimum raised to ≥582.
- `method/index.html`: fatality reconciliation and ledger totals updated.
- `articles/changes.html`: dated correction and current summary updated.

## Validation

Run:

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Expected ledger totals: **266 records, 632 documented deaths, 805 sources and 347 revisions**. Expected CSV export check: **266 rows and 632 deaths**. Confirm the father's and daughter's public-inclusion dates are Dec. 15 and Dec. 16 respectively; the chronology retains its existing Richky anchor; the Method and chronology agree at **≥582**; and the public-to-ledger arithmetic difference is **50**. Verify GitHub Actions and Pages deployment before publication.
