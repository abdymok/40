# Stage 206 checkpoint — Kramatorsk Oct. 22 event-date resolution

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Finding

The existing record `UA-DON-KRAMATORSK-2026-10-22-PRIVATE-SECTOR-STRIKE` is correctly dated Oct. 22. The event-specific Donetsk regional police report published that morning says one person was killed "tonight" in the city's private sector. The Oct. 22 regional administration summary and an Interfax report also mention a Kramatorsk death, but group it under the Oct. 21 reporting period.

A stronger time-specific source resolves the event date. Kramatorsk City Council's retrospective two-day incident log, published Oct. 24, records a Gerbera UAV strike on a private house at 02:20 on Thursday, Oct. 22, killing a man born in 1978. The same log separately records a fatal strike at 15:44 on Oct. 23. The Oct. 22 02:20 fatality is therefore the existing overnight private-sector incident, not the Oct. 23 death.

The Oct. 21 regional daily tally remains a reporting-window discrepancy. It does not justify moving this event to Oct. 21, creating a second record, or counting another death. The time-specific municipal record supports Oct. 22.

## Oct. 22 incident cohort closeout

The incident ledger contains five records dated Oct. 22, with 11 final documented deaths:

| Incident | Final deaths | Public-minimum treatment |
|---|---:|---|
| Zaporizhia private-house strike | 3 | The initial two deaths were included on Oct. 22; the third death is an established exclusion. |
| Lymanivka, Lozova community | 1 | Included effective Oct. 22. |
| Marhanets community, Nikopol district | 1 | Included effective Oct. 26. |
| Lozova central market | 5 | The first two deaths were included effective Oct. 26; the later three are established exclusions. |
| Kramatorsk private-sector strike | 1 | Established exclusion from the public 427 minimum; the event date is now confirmed as Oct. 22. |

Across this Oct. 22 incident cohort, six deaths have dated public-minimum inclusion (three effective Oct. 22 and three effective Oct. 26). Five later or separately reported deaths remain established exclusions: one additional Zaporizhia victim, three later Lozova market deaths and the Kramatorsk fatality. This is a record-membership summary, not a new public-count adjustment. The incident cohort remains 11 deaths in the ledger; no count changes.

## Public-minimum membership

Stage 130 classified this Kramatorsk incident among the four Oct. 21–22 records established as exclusions from the public 427 minimum. The new city council source clarifies the event date and victim, but does not establish inclusion in the public running minimum. Keep `ledger_effective_at: null`. No public-minimum or historical-inclusion decision changes.

## Files changed

- `fatality-ledger/incidents.json`: added the official Kramatorsk City Council report as a fourth source for the existing Oct. 22 incident; advanced `last_verified_date`.
- `fatality-ledger/incident-ledger.csv`: regenerated from the JSON master.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized the current source inventory.
- `articles/changes.html`: added this checkpoint and its date-resolution finding.

## Inventory after Stage 206

- 228 incident records.
- 637 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated effective dates and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 21 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. The source addition does not change the one-source incident count because this record already had three sources.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The regenerated CSV matches the repository's existing column order, sorting, quoting and delimiter conventions. All revision references remain unchanged because no revision was added or edited.

Continue the remaining 21 one-source incidents, prioritizing exact primary sources and direct public post URLs. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25. Do not reopen the completed Oct. 22 Zaporizhia attribution or the Oct. 22 Lozova market toll. Do not change the Kramatorsk event date again without new time-specific evidence.

Related records: [Stage 130](STAGE-130-CHECKPOINT.md), [Stage 196](STAGE-196-CHECKPOINT.md), [Stage 205](STAGE-205-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
