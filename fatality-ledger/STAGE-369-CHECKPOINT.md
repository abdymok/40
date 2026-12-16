# Stage 369 checkpoint — Dec. 10 Krasnopillia family-car deaths

Date: Dec. 16, 2026
Event date: Dec. 10, 2026
Public inclusion date: Dec. 11, 2026

## Evidence and disposition

- Sumy Regional Military Administration head Oleh Hryhorov initially reported that a Russian drone struck a civilian family car in Krasnopillia community on Dec. 10. His preliminary Dec. 10 post said there were deaths and injuries but gave no toll.
- In a Dec. 11 follow-up, Hryhorov confirmed that two women aged 41 and 22 were killed and two men aged 18 and 20 were injured.
- Primary source: [Hryhorov, Telegram post 3758](https://t.me/hryhorov_oleg/3758). Initial report: [post 3757](https://t.me/hryhorov_oleg/3757). Corroboration: [Suspilne Sumy, Dec. 11](https://suspilne.media/sumy/1463907-rosijskij-dron-atakuvav-civilnu-avtivku-z-rodinou-u-krasnopilskij-gromadi-poperedno-e-zagibli-ta-poraneni/).
- This is one Dec. 10 incident with two deaths. It updates the existing provisional incident record. It is not a second incident.
- The two deaths are civilian and supported by an official follow-up plus a corroborating news report. The two injuries are excluded.

## Accounting

- Public minimum through Dec. 10 remains ≥525.
- The two deaths are first included in the Dec. 11 public running minimum. The Dec. 11 total is corrected from ≥555 to ≥557 after all Dec. 11 additions, including the two Krasnopillia deaths.
- Later running minimums increase by two. Current public minimum: ≥580 through Dec. 16, up from ≥578.
- Incident ledger: 263 records / 628 documented deaths / 790 source records / 342 revisions.
- One existing record changes from 0 to 2 documented deaths. One count revision and two source records are added. No new incident record is created.
- Raw ledger-minus-public arithmetic difference remains 48 (628 − 580). The two datasets have different membership. This is not a list of 48 individually identified missing deaths.
- The Dec. 16 Kamianske death remains in the ledger with unresolved civilian/non-combatant status and is excluded from the public civilian minimum.
- The v1.0.3 review snapshot remains immutable.

## Files updated together

- `articles/critical-infrastructure-damage.html`: updated Dec. 10 chronology entry, public dashboard, page stamp and update history.
- `fatality-ledger/incidents.json`: updated existing Krasnopillia record from zero to two deaths and added official follow-up and Suspilne sources.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: regenerated through Dec. 16.
- `method/index.html`: running minimum, Dec. 11–16 reconciliation, current ledger totals and audit trail.
- `fatality-ledger/HISTORICAL-INCLUSION-QUEUE.md`: current position and totals.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover.
- `METHOD-TO-LEDGER-RECONCILIATION.md`: Stage 369 evidence and accounting amendment.
- This checkpoint records the source and accounting.

## Validation targets

Run after commit:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Expected ledger validation totals: 263 records, 628 documented deaths, 790 sources and 342 revisions. Expected CSV export check: 263 rows and 628 deaths.
