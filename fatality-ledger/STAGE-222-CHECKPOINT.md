# Stage 222 checkpoint — Horodnia sawmill fatality, Nov. 25 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-CHE-HORODNIA-2026-11-25-SAWMILL-ATTACK`.

A Russian drone struck a sawmill in Chernihiv region on Nov. 25, causing a fire and injuring three men. One of the injured men, a local resident of Horodnia aged about 40, later died in hospital. Horodnia community head Andrii Bohdan confirmed the death to Suspilne Chernihiv on Nov. 27.

## Source recovered
**Suspilne Chernihiv, initial incident report, Nov. 25:** https://suspilne.media/chernihiv/1457420-na-cernigivsini-vnaslidok-ataki-rf-zagorilasa-pilorama-travm-zaznali-troe-colovikiv/. It quotes Chernihiv regional DSNS spokesperson Nina Lutsenko, who confirmed the sawmill attack, fire and three injured men aged 42, 47 and 68. The existing Nov. 27 Suspilne follow-up quotes community head Andrii Bohdan and confirms that one of the injured men died in hospital.

The two reports document the same incident and the progression from three injured to one later death. The ledger still records one death, not four.

## Files changed
- `fatality-ledger/incidents.json`: added the initial Nov. 25 Suspilne report and updated the evidence classification to official-and-media.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the initial report to the Nov. 27 fatality update's source line.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory.

## Inventory after Stage 222
- 228 incident records.
- 681 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 2 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 2 one-source incidents: the Nov. 26 Zaporizhia Dnipro district death and the Dec. 2 Holosiivsky district residual death in Kyiv. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 221](STAGE-221-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
