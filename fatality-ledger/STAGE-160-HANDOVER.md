# Stage 160 handover — Dec. 4, 2026

This is the current resume point. It supersedes the Dec. 3 handover in [Stage 158](STAGE-158-HANDOVER.md).

## Current authoritative figures

### Fatality ledger
- Public civilian-fatality minimum: **499** through Dec. 4.
- Incident ledger: **226 records**, **575 source records**, **546 final documented deaths**.
- Revision history: **291 entries**, including **47 null `ledger_effective_at` values** and **244 dated entries**.
- Public-to-ledger net difference: **47**. The Dec. 4 citywide residual adds four to both measures, so the difference is unchanged. See [Stage 159](STAGE-159-GAP-BRIDGE.md) and [Dec. 4 reconciliation](RECONCILIATION-2026-12-04.md).
- Historical-inclusion queue: **one unresolved +1 question**, the Oct. 8 Kyiv citywide morning death. It remains outside the public minimum pending evidence.

### Kyiv air alerts
- **437 completed alerts**.
- **346 hours, 32 minutes, 46 seconds** (14 days, 10 hours, 32 minutes, 46 seconds) through the Dec. 4, 03:52 all-clear.
- The Dec. 3 morning intervals through 12:17 were already included in the 432-alert baseline. Five later intervals add five alerts and 241 source-reported minutes.

### Facility register and bridges
- **155 grouped facility entries** through Dec. 3.
- Kyiv bridge audit remains closed at **at least 12 confirmed direct impacts**: nine on the Southern Bridge and three on the Northern Bridge.
- Dec. 2 debris reported on the roadway near the North Bridge is not evidence of a direct bridge impact and does not change the count. The Dec. 1 all-bridge closure was an air-alert safety measure, not confirmed damage. Metro service restrictions on Dec. 2–3 were operational changes, not new bridge strikes.
- Do not reopen completed facility or bridge reviews without new evidence.

## Dec. 4 chronology update

The new top entry records the compiler's firsthand observation of sirens and gunfire, alongside KMVA's official report of damage at more than 20 locations across seven districts and the revised four-death citywide toll. The four deaths remain a citywide residual because the available official reports do not identify their individual locations. The top-of-page crime-scene image and cutline have been removed as requested.

## Remaining work, in priority order

1. **Incident-level membership of the 47-death difference.** Continue only where a dated public-subtotal row can be matched to, or distinguished from, a specific ledger record. Do not infer membership from dates alone and do not apply a balancing adjustment. The 25-death source-to-record backfill is complete.
2. **The Oct. 8 Kyiv historical-inclusion question.** Revisit only if new primary or corroborating evidence establishes the victim's incident or inclusion in the historical subtotal.
3. **Facility overlaps with a realistic prospect of resolution.** Continue from [FACILITY-AUDIT-2026-12-03.md](FACILITY-AUDIT-2026-12-03.md). Do not repeat the completed Horodnia, Brovary, Bila Tserkva, DTEK Odesa or Kyiv bridge reviews.
4. **Source-link verification.** Stage 152 established structural validity of all 571 prior source records, not live resolution. The four new sources are linked directly in the incident record.
5. **Final close-out.** Run the ledger validator, deterministic CSV export check and chronology validator. Verify the GitHub Pages deployment and live page, and confirm GitLab backup/ancestry.

## Completed work — do not repeat

- Stages 154–158: facility review, corrected gap bridge, two Sloviansk groups, and the Dec. 3 handover.
- Stage 159: conditional 47-death bridge. Its Dec. 3 figures are historical, not current.
- Dec. 4: one citywide four-death residual added to the public minimum and incident ledger.
- Dec. 4: five new Kyiv alert intervals reconciled, without recounting the four Dec. 3 morning intervals.
- Dec. 4: chronology advanced, top image and cutline removed, dashboard updated.

## Deployment checkpoint

PR [#134](https://github.com/abdymok/40/pull/134) was merged as commit `8c026f33772ac8372c5b9fe4ee00448be379b9c5`. Chronology validation run `47249799111`, fatality-ledger validation run `47249799353`, GitLab backup run `47249799153`, and GitHub Pages build/deploy run `47249799293` all report success. The public web fetch at verification time still returned the previous Dec. 3 rendering, so the Pages workflow is green but live-content propagation has not yet been independently confirmed. Recheck the public URL before closing.

## Related records

[Dec. 4 reconciliation](RECONCILIATION-2026-12-04.md) · [Stage 159](STAGE-159-GAP-BRIDGE.md) · [Stage 158](STAGE-158-HANDOVER.md) · [incident ledger](incidents.json) · [README](README.md) · [facility audit](FACILITY-AUDIT-2026-12-03.md) · [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md)
