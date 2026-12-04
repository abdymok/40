# Stage 218 checkpoint — Kramatorsk off-duty rescuer fatality, Nov. 24 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-DON-KRAMATORSK-2026-11-24-OFF-DUTY-RESCUER`.

A Russian attack in Kramatorsk on Nov. 24 killed 37-year-old rescuer Ruslan Pryhodskyi while he was off duty. The existing Kramatorsk City Council post is now joined by the regional administration's direct Telegram post, the Donetsk regional DSNS Facebook announcement and Suspilne Donbas's report.

## Sources recovered
1. **Vadym Filashkin, direct Telegram post, Nov. 24:** https://t.me/VadymFilashkin/19568. Regional administration corroboration, already linked in the chronology archive.
2. **Donetsk regional DSNS, direct Facebook post, Nov. 24 at 18:30:** https://www.facebook.com/photo/?fbid=1599433412225391&set=a.468306002004810. Identifies Pryhodskyi as a colleague and confirms that injuries from the attack proved fatal.
3. **Suspilne Donbas, Nov. 24 at 18:45:** https://suspilne.media/donbas/1457046-vnaslidok-obstrilu-kramatorska-24-listopada-zaginuv-ratuvalnik-pid-cas-ataki-vin-buv-poza-sluzbou/. Identifies the victim as a 37-year-old rescuer and confirms he was off duty.

The sources all refer to the same person and one death. His status as a rescuer does not make him a combatant: he was off duty and the existing record classifies him as a civilian.

## Files changed
- `fatality-ledger/incidents.json`: added the regional administration post, direct DSNS announcement and Suspilne report; updated evidence classification and verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded the Nov. 24 source line.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized the source inventory.

## Inventory after Stage 218
- 228 incident records.
- 674 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 6 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 6 one-source incidents. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 217](STAGE-217-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
