# Stage 200 checkpoint — Nov. 12 Bilenke fatality added

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Finding

A separate fatality in Bilenke, Donetsk region, on Nov. 12 was missing from the incident ledger. The record is supported by three reports that distinguish the Bilenke death from the four deaths later reported by the Kramatorsk City Military Administration.

Incident: `UA-DON-BILENKE-2026-11-12-ATTACK`.

- Suspilne Donbas, Nov. 12 at 18:57, quotes Donetsk Regional Prosecutor's Office spokeswoman Anastasiia Medvedieva reporting that Russian shelling killed a woman and injured another person in Bilenke: https://suspilne.media/donbas/1451609-cetvero-zagiblih-ta-sestero-poranenih-vnaslidok-obstriliv-kramatorska-12-listopada/
- Free Radio, Nov. 13 at 10:09, reports the regional police tally of three deaths in Kramatorsk and one in Bilenke: https://freeradio.com.ua/u-kramatorskii-hromadi-zahynuly-chetvero-tsyvilnykh-poraneni-shche-semero-iak-mynulo-12-lystopada-na-donechchyni-zvedennyu/
- Interfax-Ukraine, Nov. 13 at 10:11, independently reports one person killed and another injured in Bilenke in the previous 24 hours, citing the National Police: https://en.interfax.com.ua/news/general/1235912-amp.html

The later Kramatorsk citywide update of four deaths is a separate tally. The regional police tally identifies three deaths in Kramatorsk and one in Bilenke. Do not merge the Bilenke victim into the Kramatorsk incident.

## Public-minimum treatment

The historical public running-minimum increment on Nov. 12, from 288 to 292, is explicitly allocated in Stage 47 to four Kramatorsk citywide deaths. The Nov. 13 increment from 292 to 297 is allocated to Odesa, Zaporizhia and the Kosmichny industrial facility. No public increment identifies the Bilenke death.

The Bilenke fatality is therefore included in the incident ledger as one documented death but excluded from the historical public minimum. Its revision has `ledger_effective_at: null` as an established exclusion, not an unresolved inclusion question. No balancing adjustment is made.

## Files and totals

- `fatality-ledger/incidents.json`: added one incident record, three source records and one initial revision.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `fatality-ledger/daily-totals.csv`: Nov. 12 now contains four records and seven deaths.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: updated to the new inventory and 49-death arithmetic difference.
- `articles/changes.html`: Stage 200 entry and current figures recorded.

## Inventory after Stage 200

- 228 incident records.
- 613 source records.
- 549 final documented incident deaths.
- 301 revision entries: 246 with dated effective dates and 55 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 29 one-source incidents remain after the source-recovery work recorded in Stages 194–199.

The 49-death arithmetic difference now matches the conditional reconstruction in Stage 171. This is a reconciliation result, not permission to add an unsupported balancing record.

## Resume point

Continue the source audit from Stage 201. The Sloviansk taxi-driver fatality remains an unallocated candidate because its event date and relationship to the Nov. 26 civilian-car FPV death described by Radio Free Europe/Radio Liberty are not yet established. The Oct. 8 Kyiv and Nov. 25 Horodnia historical-inclusion questions remain open. The Kramatorsk overnight Oct. 21–22 event-date discrepancy remains open.

Related records: [Stage 197](STAGE-197-CHECKPOINT.md), [Stage 198](STAGE-198-CHECKPOINT.md), [Stage 199](STAGE-199-CHECKPOINT.md), [Stage 201](STAGE-201-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md) and [reconciliation](RECONCILIATION-2026-12-04.md).
