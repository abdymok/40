# Stage 158 handover — Dec. 3, 2026

This is the Dec. 3 historical handover. It has been superseded by [Stage 160](STAGE-160-HANDOVER.md), the current Dec. 4 resume point. Preserve this file as the record of the prior checkpoint and do not treat its figures as current.

## Current authoritative figures

### Fatality ledger
- Public civilian-fatality minimum: **495** through Dec. 3.
- Incident ledger: **225 records**, **571 source records**, **542 final documented deaths**.
- Revision history: **290 entries**, including **47 null `ledger_effective_at` values**.
- Public-to-ledger net difference: **47**. The conditional component bridge and remaining one-death residual are consolidated in [Stage 159](STAGE-159-GAP-BRIDGE.md).
- The difference was 38 on Nov. 27 (473 ledger / 435 public). It widened by eight from the backfill and Sloviansk revision, then by one when the Dec. 2 ninth-death citywide residual was added to the ledger only. See [Stage 156](STAGE-156-CHECKPOINT.md).
- The 47 null revisions have a separate net arithmetic change of +93. Do not confuse that with the 47-death aggregate difference.
- Historical-inclusion queue: **one unresolved +1 question**, the Oct. 8 Kyiv citywide morning death. It remains outside the public minimum pending evidence. See [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md).

### Facility register
- **155 grouped entries** through Dec. 3.
- 76-entry baseline, plus 63 additions for Nov. 22–30 and 16 for Dec. 1–3.
- Method page: 96 linked site entries, comprising the original 17 additions to the 59-entry baseline plus 79 subsequent groups.
- The two Nov. 25 Sloviansk groups were added in Stage 157. The Nov. 26 Sloviansk residential attack remains pending because its site may overlap with the Nov. 25 central-area group.
- The second Dec. 3 Obolon shopping-centre site is separate from Oasis and is identified as Epicentr at Pochaina by Informator. That name remains media-attributed, not an official site naming.

### Bridges
- Kyiv bridge audit is closed at **at least 12 confirmed direct impacts**: nine on the Southern Bridge and three on the Northern Bridge.
- The Cherkasy dam crossing is a separate crossing outside Kyiv and does not change the Kyiv tally.
- Do not reopen the bridge audit without new evidence.

## Remaining work, in priority order

1. **Incident-level membership of the 47-death difference.** Continue only where a dated public-subtotal row can be matched to, or distinguished from, a specific ledger record. Do not infer membership from dates alone and do not apply a balancing adjustment. The 25-death source-to-record backfill is complete.
2. **The Oct. 8 Kyiv historical-inclusion question.** Revisit only if new primary or corroborating evidence establishes the victim's incident or inclusion in the historical subtotal. The prior snapshot review is complete.
3. **Facility overlaps with a realistic prospect of resolution.** The open cases are preserved in [FACILITY-AUDIT-2026-12-03.md](FACILITY-AUDIT-2026-12-03.md). They include:
   - DTEK Odesa Power Grids reports of Nov. 3, 17, 20 and 24, pending asset-level matching against the Oct. 20 five-facility group.
   - Four unnamed DTEK Dnipropetrovsk-region facilities reported Nov. 23, and the Nov. 25 DTEK thermal-plant report with its location withheld.
   - Horodnia Nov. 24/25 woodworking-enterprise and sawmill reports.
   - Brovary-district Nov. 23/26 property reports with settlement names withheld.
   - Bila Tserkva-district Nov. 26 warehouse fire, whose site is not identified.
   - Sloviansk Nov. 26 residential damage, which may overlap with the Nov. 25 central-area group.
   - Zaporizhia Nov. 26 unnamed production building, possibly overlapping with the Nov. 22 enterprise report.
   - Unnamed Odesa administrative/property damage, Kirovohrad infrastructure locations, Vinnytsia energy and railway infrastructure, six-region high-voltage substations reported Nov. 30, and the Dec. 2 city-level Kyiv DTEK report.
   Add a group only when a named asset, settlement, address or other discriminating evidence establishes a distinct site.
4. **Source-link verification.** Stage 152 established that all 571 source records have valid HTTP(S) URL fields and complete source metadata, but did not test whether every external page still resolves or remains accessible. A live link audit is still separate work.
5. **Final close-out.** Run ledger validation, CSV export check, chronology validation, GitLab ancestry/backup and GitHub Pages deployment. Then verify the live page reflects the latest commit, not merely that the build or deployment job succeeded.

## Completed work — do not repeat

- Stage 151: facility inventory consistency correction (superseded by Stage 153 and Stage 157).
- Stage 152: structural integrity audit of all 225 incident records, 571 sources and 290 revisions.
- Stage 153: second Obolon shopping-centre site distinguished from Oasis.
- Stage 154: Horodnia evidence review.
- Stage 155: Brovary and Bila Tserkva overlap reviews.
- Stage 156: corrected 38-to-47 public-to-ledger gap bridge.
- Stage 157: two omitted Nov. 25 Sloviansk residential groups added.
- DTEK Odesa source review and Kyiv bridge audit are already complete. Their unresolved site-matching questions remain explicit; do not repeat the completed source review.

## Current deployment checkpoint

Latest completed publication cycle was for commit `c3308ced7c1efc6b0e8a40d777b2063cd3e2821e`: chronology validation passed, fatality-ledger validation and CSV check passed during the Pages build, GitLab backup succeeded, and the Pages deployment action reported success. The public web fetch still returned an older 152-entry rendering at the time of this handover, so live-content propagation must be checked again before declaring the public page current.

## Related records

[Stage 156](STAGE-156-CHECKPOINT.md) · [Stage 157](STAGE-157-CHECKPOINT.md) · [Stage 159](STAGE-159-GAP-BRIDGE.md) · [incident ledger](incidents.json) · [README](README.md) · [reconciliation](RECONCILIATION-2026-12-03.md) · [facility audit](FACILITY-AUDIT-2026-12-03.md) · [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) · [Method site list](../method/#facilities-count-list)
