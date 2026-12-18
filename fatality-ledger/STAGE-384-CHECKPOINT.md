# Stage 384 checkpoint — Mykolaiv drone damage and heating disruption

Date: Dec. 18, 2026  
Branch: `chrono/2026-12-18-mykolaiv-heating-damage`  
Base: current `main` at time of branch creation

## Finding

Acting head of Mykolaiv Regional Military Administration Heorhii Reshetilov reported that Russian drones attacked Mykolaiv during the evening of Dec. 17 and overnight into Dec. 18. Windows and doors were damaged in five apartment buildings, an administrative building and three trucks. Some residential buildings in one district remained without heat while repair work continued. No casualties were reported.

Primary source: [Heorhii Reshetilov, Mykolaiv Regional Military Administration, Telegram channel](https://t.me/mykolaiv_ova), Dec. 18, 2026, 08:00 Kyiv time. The report's stated coverage window is 07:00 Dec. 17 to 07:00 Dec. 18. The separate 09:17–09:18 air-raid warning forwarded in the supplied material is not treated as evidence of additional damage.

## Editorial treatment

- Chronology grouping: Dec. 18, the publication date.
- Event window: evening Dec. 17 through the night of Dec. 17–18; exact strike times are not specified.
- Location: Mykolaiv.
- Include the loss of heat supply and reported damage to residential and administrative buildings and trucks.
- No casualty count is added; the regional administration explicitly reported no casualties.
- No fatality-ledger, public fatality minimum or Kyiv air-alert figures change.

## Files updated

- `articles/critical-infrastructure-damage.html` — added the Dec. 18 Mykolaiv chronology item and updated the page modification/publication timestamp.
- `articles/changes.html` — added a dated change-log note.
- `fatality-ledger/STAGE-384-CHECKPOINT.md` — this checkpoint.

## Validation required

```bash
python scripts/check_chronology.py
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
```

The fatality validator is a regression check only; this update makes no changes to the ledger. Verify the pull-request checks and Pages deployment before calling the update published.
