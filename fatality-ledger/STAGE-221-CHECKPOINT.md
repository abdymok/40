# Stage 221 checkpoint — Stepaniivka civilian fatality, Nov. 21 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-DON-STEPANIIVKA-2026-11-21-CIVILIAN`.

The Donetsk regional police reported retrospectively on Nov. 23 that one civilian had been killed in Stepaniivka on Nov. 21. The ledger already cited the regional police website report. The original official Telegram-channel post has now been recovered.

## Source recovered
**Donetsk regional police, direct Telegram post, Nov. 23 at 07:54:** https://t.me/don_gunp/24430. This is the official channel's original post of the same casualty roundup. It states that police established one civilian death in Stepaniivka on Nov. 21 and one injury in Raihorodok. The website report was published at 09:47 Kyiv time and carries the same text.

The Telegram post is not an independent second investigation. It is the direct primary-channel version of the police statement already in the ledger. No second death is indicated.

## Files changed
- `fatality-ledger/incidents.json`: added the direct official Telegram post.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the direct Telegram source beside the police website report.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory.

## Inventory after Stage 221
- 228 incident records.
- 680 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 3 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 3 one-source incidents: the Nov. 25 Horodnia sawmill death, the Nov. 26 Zaporizhia Dnipro district death and the Dec. 2 Holosiivsky district residual death in Kyiv. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 220](STAGE-220-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
