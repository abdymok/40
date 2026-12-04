# Stage 224 checkpoint — Holosiivsky district residual fatality, Dec. 2 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-KYI-KYIV-HOLOSIIVSKY-2026-12-02-DISTRICT-RESIDUAL`.

The Holosiivsky District State Administration head reported three people killed in the district on Dec. 2, including a 16-year-old girl. Kyiv Mayor Vitali Klitschko had earlier reported two deaths at a roadway-debris site in the same district. The ledger records only the one-person residual beyond those two deaths, without assigning it to a specific building.

## Sources recovered
1. **State Emergency Service of Ukraine, direct Telegram post, Dec. 2:** https://t.me/dsns_telegram/77594. Reports one person killed and another injured after a strike on a non-residential building in Holosiivsky district. This corroborates the district-level residual but does not name the building.
2. **Sofia Dunaievska, direct Telegram follow-up, Dec. 2 at 20:57:** https://t.me/sofiadunaevska/2347. Confirms three people killed in Holosiivsky district, including a 16-year-old girl. Two deaths are already assigned to the roadway-debris site, so this establishes one additional district-level death.
3. **Sofia Dunaievska, direct Telegram post, Dec. 2 at 18:36:** https://t.me/sofiadunaevska/2343. Existing primary source reporting three people killed in the district and damage to buildings and vehicles.

The new DSNS source is consistent with one additional death in Holosiivsky district. It does not justify assigning that death to the National Scientific Medical Library or any other named building. The residual remains one death.

## Files changed
- `fatality-ledger/incidents.json`: added the DSNS post and Dunaievska's follow-up post; updated verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-damage.html`: expanded the district-level entry's source line.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and closed the one-source queue.

## Inventory after Stage 224
- 228 incident records.
- 687 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 0 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
The one-source incident queue is closed. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25. PR #145 still needs its main-branch reconciliation and validation before merge.

Related records: [Stage 223](STAGE-223-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [Dec. 2 chronology](../articles/critical-infrastructure-damage.html).
