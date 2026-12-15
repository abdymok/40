# Stage 367 checkpoint — Dec. 15 Sumy fatality

Date: Dec. 15, 2026
Base commit: bf8b4029c15115bf66c9b578cc9654a53e0287fe

## Evidence and disposition

- Sumy Regional Military Administration head Oleh Hryhorov reported that a Russian drone struck a private house in Richky community, Sumy district, causing a fire.
- During the response, officials found the body of a 51-year-old man. Hryhorov identified him as the father of the 13-year-old girl who suffered severe burns, received emergency medical care and was hospitalized.
- Official source: [Telegram post 3790](https://t.me/hryhorov_oleg/3790), published Dec. 14 at 23:29 Kyiv time.
- The fatality is classified as civilian and supported by an official social post. The daughter's injuries are excluded from the fatality count.
- The incident date is Dec. 14, 2026. The chronology entry is placed under Dec. 15 at the editor's direction because the late report was missed in the previous day's chronology.

## Accounting

- Public minimum: ≥563 through Dec. 14 → ≥564 through Dec. 15 (+1).
- The Dec. 14 public minimum of 563 includes three additions after Stage 366: Oksana Holoveshkina's death in Nikopol district and two deaths reported by Dnipro Info in Dnipro.
- Current incident ledger: 256 records / 611 final documented deaths / 778 source records / 333 revisions.
- The new Sumy incident adds one record, one documented death, one source and one revision to the Stage 366 ledger inventory.
- Raw ledger-minus-public arithmetic difference: 47 (611 − 564). This compares datasets with different membership and is not a list of 47 individually identified missing deaths.
- The immutable v1.0.3 review snapshot remains unchanged.

## Files updated together

- `articles/critical-infrastructure-damage.html`: Dec. 15 chronology entry, fatality dashboard, update history and page timestamp.
- `fatality-ledger/incidents.json`: one Dec. 14 incident record.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: regenerated through Dec. 14.
- `method/index.html`: public minimum, current ledger totals, source links and audit trail.
- `README.md` and `RESUME-HERE.md`: current inventory and handover.
- This checkpoint records the source, date distinction and accounting.

## Validation targets

Run after commit:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Expected ledger validation totals: 256 records, 611 documented deaths, 778 sources and 333 revisions. Expected CSV export check: 256 rows and 611 deaths. Confirm GitHub Actions validation and Pages deployment before treating the pages as live.
