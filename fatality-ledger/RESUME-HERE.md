# Reconciliation resume marker — start here

Date: Dec. 5, 2026  
Current completed checkpoint: [Stage 339](STAGE-339-CHECKPOINT.md)  
Latest sampled-record audit: [2026-W53 second review](reviews/2026-W53.md)  
Previous sampled-record audits: [W52](reviews/2026-W52.md) · [W51](reviews/2026-W51.md) · [W50](reviews/2026-W50.md) · [W49](reviews/2026-W49.md)

## Do not repeat

Stages 331–339 remain complete. Stage 336 corrects a separate Dec. 4 source/incident mismatch. Stage 338 adds two Dec. 5 Zaporizhia incidents and reconciles the Dec. 5 Kyiv alert intervals. Do not repeat these checks or the earlier historical-lead research and W49/W50/W51/W52/W53 samples unless new, specific evidence appears.

Completed through Stage 339:
- Stage 339 adds six previously omitted fatality incidents from Dec. 4–5. Six confirmed civilian deaths raise the public minimum to 513. One Izium death remains scope unresolved and is recorded in the ledger but excluded from the public minimum. The ledger contains 563 deaths across 238 records and 748 sources. Six revisions bring the revision history to 315 entries. The raw difference is 50. See [Stage 339](STAGE-339-CHECKPOINT.md).
- Stage 337 added one civilian death in the Dec. 5 Khmelnytsky district residential strike, with the exact settlement left unspecified.
- Stage 338 added four deaths in the Dec. 5 Shevchenkivsky district residential strike in Zaporizhia and two deaths near the former underground school shelter in Balabyne. The OVA's successive residential toll updates were counted once. Six deaths were added to both public and ledger totals.
- Stage 338 reconciled the Dec. 5 Kyiv alerts: 03:39–09:21, 09:49–10:06 and 13:50–14:04. The 06:13 and 06:42 changes were transitions within the first alert. The count is 443 completed alerts and cumulative duration 355:02:46 through 14:04.

Completed through Stage 335:
- Closed the stale Kramatorsk Oct. 9 lead against the already-recorded incident and Stage 138 historical-membership finding. No additional death.
- Closed the Kharkiv Oct. 19–25 weekly-aggregate research sweep at the evidence limit. One city death is matched to the existing Oct. 24 Novobavarsky incident; two deaths remain unallocated. No placeholder incidents or toll additions.
- Completed the deterministic 10-record ISO 2026-W49, W50, W51, W52 and W53 second-review samples. Exact sample IDs and findings are in their review logs.
- W50 added prosecutor-sourced Ukrinform corroboration to the Odesa Nov. 13 record and retained the Balakliia Nov. 16 preliminary-death evidence exception.
- W51 added an Evidence Hub source identifying Dnipro's additional Nov. 16 victim as a 54-year-old man, while preserving the unknown strike/site.
- W51 documented the Dec. 2 Kyiv discrepancy: the mayor's later total was nine, while the Interior Ministry and State Emergency Service reported ten. The tenth death remains unattributed and is not added.
- W51 reviewed the Lozova Oct. 22 market discrepancy: five local deaths versus four OHCHR-verified. No public-minimum addition.
- W52 retained the unknown exact time of death for the two Zolota Balka victims, the unresolved Novobavarsky Telegram post identity and the unspecified identity/military status of the Dnipro Dec. 1 office victim.
- W52 reconfirmed the Kramatorsk Oct. 8 car-strike deaths as an established exclusion from the historical public subtotal.
- W53 added direct police corroboration for Orikhiv and media corroboration for the Kyiv Solomiansky and Odesa-region incidents.
- W53 removed unsupported district specificity from the Chernihiv regional record and unsupported settlement specificity from the Odesa-region record.
- W53 rechecked the Kramatorsk Nov. 24 off-duty rescuer against the earlier same-day regional casualty summary. The summary predates the rescuer's 13:40 fatal attack.
- Corrected the Kramatorsk Oct. 22/23 source assignment and added the separate Oct. 23 City Council source record in Stage 331.
- Regenerated the incident CSV after each data change. W53 exact parity and all validations must be confirmed before closure.

## Exact resume point

1. Stage 339 is complete. Do not repeat the six fatality additions or Stages 336–338 absent new evidence. The six new incidents, ledger records, CSV exports, daily totals and public minimum were reconciled together. Stage 338's Zaporizhia records and Kyiv alert intervals remain complete.
2. The previous PR head passed fatality-ledger and revision-history validation, exact CSV parity, chronology validation and the GitLab backup. The latest Izium scope clarification requires a fresh validation run. All 748 source IDs and 315 revision IDs are unique. The PR remains open, so Pages deployment has not run.
3. The next scheduled deterministic weekly second-review sample is ISO 2027-W01, seed 202701, using `scripts/sample_for_review.py`. Confirm the population and saved W53 sample before selecting it.
4. Keep chronology publication work separate from ledger reconciliation.

## Current inventory after Stage 339

- 238 incident records
- 748 source records
- 563 final documented deaths in the incident ledger
- 315 revision entries (256 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 513 through Dec. 5
- Net difference: 50 (the pre-existing 49-death arithmetic bridge plus one scope-unresolved Izium death)

No death toll, revision value or public subtotal changed in Stage 335. Recalculate these figures from the ledger after later stages.

## Re-entry rule

Start from this marker, then read Stage 335 and the W53 review log. Do not redo Stages 289–335. Reopen a closed historical lead only on new, specific evidence that could change its disposition. Keep chronology publication work separate from ledger reconciliation.
