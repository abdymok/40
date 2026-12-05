# Stage 325 checkpoint — Oct. 8 historical-inclusion question formally closed

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous checkpoint:** [Stage 324](STAGE-324-CHECKPOINT.md)  
**Prior substantive review:** [Stage 229](STAGE-229-CHECKPOINT.md)

## Result

The Oct. 8 Kyiv morning death's historical membership in the Oct. 11 ≈80 selected subtotal is **formally closed as indeterminate**. Stage 229 had already completed the source search and reached this conclusion. Stage 325 does not repeat that research; it updates the current register and resume documentation to distinguish a closed indeterminate item from an active investigation.

## Evidence already established

The Kyiv Dnipro District State Administration's Oct. 8 live timeline records:
- 09:31 — drone debris fell on open ground in Holosiivsky district.
- 10:38 — one person killed and five injured in the morning attack.
- 10:52 — citywide total of one death and 11 injured, repeating the 10:38 death.
- 12:13 — two people killed in the separate Solomiansky shop strike.
- 13:11 — three people killed citywide.

Kyiv Police later reported three people killed in the Solomiansky shop strike and four across the day's attacks. The morning fatality is therefore distinct from the three shop victims. No source identifies the morning victim's exact site or connects that person to one of the selected district-level rows.

## Why inclusion cannot be determined

The Oct. 11, 17:01 Kyiv snapshot (commit `b9ce46536bc5ecb7af0d9ec28b9f386f769df0fb`) shows:
- Seven selected incident/region rows totalling 82.
- A separate one-death Kyiv citywide row, which would make the gross visible-row sum 83.
- A rounded dashboard label of approximately 80.
- A methodology warning that broad citywide totals are not added separately where they may overlap with incident-level reports.

Both 82 and 83 are compatible with the rounded label. The snapshot contains no unrounded working total or inclusion ledger. The complete 80→148 and 148→421 bridges do not identify whether the morning death was already embedded in one of the selected incident-level rows.

## Formal adjudication

- Active historical-inclusion investigations: **0**
- Formally closed indeterminate revisions: **1** (+1)
- Incident-level death: **1**, unchanged.
- `ledger_effective_at`: **null**, unchanged.
- Public minimum: **502**, unchanged.
- Incident ledger: **229 records, 726 sources, 551 documented deaths**, unchanged.
- Raw arithmetic difference: **49**, unchanged.
- Conditional 49-death bridge: unchanged; the Oct. 8 +1 remains a conditional possibility, not a confirmed omission or exclusion.

Do not add the death to the public minimum, subtract it from the incident ledger, or use it as a balancing adjustment. Reopen only if an unrounded Oct. 11 working tally, private project ledger or equivalent direct record is recovered.

## Files updated

- `incidents.json`: revision rationale now records the Stage 229/325 formal closeout; no toll, source, date or effective-date field changed.
- `HISTORICAL-INCLUSION-QUEUE.md`: current status changed to zero active investigations and one closed indeterminate item.
- `METHOD-TO-LEDGER-RECONCILIATION.md`: formal closeout added to the conditional bridge notes.
- `RECONCILIATION-2026-12-05.md` and `README.md`: resume point advanced to Stage 325.

**Next workstream:** DTEK Odesa facility-overlap audit. Do not repeat the Oct. 8 source search or the 80→148 / 148→421 arithmetic without new direct evidence.
