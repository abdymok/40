# Reconciliation resume marker — start here

Date: Dec. 5, 2026  
Current completed checkpoint: [Stage 334](STAGE-334-CHECKPOINT.md)  
Latest sampled-record audit: [2026-W52 second review](reviews/2026-W52.md)  
Previous sampled-record audits: [W51](reviews/2026-W51.md) · [W50](reviews/2026-W50.md) · [W49](reviews/2026-W49.md)

## Do not repeat

Stages 331–334 are committed. Do not rerun their historical-lead research or W49/W50/W51/W52 samples unless new, specific evidence appears.

Completed through Stage 334:
- Closed the stale Kramatorsk Oct. 9 lead against the already-recorded incident and Stage 138 historical-membership finding. No additional death.
- Closed the Kharkiv Oct. 19–25 weekly-aggregate research sweep at the evidence limit. One city death is matched to the existing Oct. 24 Novobavarsky incident; two deaths remain unallocated. No placeholder incidents or toll additions.
- Completed the deterministic 10-record ISO 2026-W49, W50, W51 and W52 second-review samples. Exact sample IDs and findings are in their review logs.
- W50 added prosecutor-sourced Ukrinform corroboration to the Odesa Nov. 13 record and retained the Balakliia Nov. 16 preliminary-death evidence exception.
- W51 added an Evidence Hub source identifying Dnipro's additional Nov. 16 victim as a 54-year-old man, while preserving the unknown strike/site.
- W51 documented the Dec. 2 Kyiv discrepancy: the mayor's later total was nine, while the Interior Ministry and State Emergency Service reported ten. The tenth death remains unattributed and is not added.
- W51 reviewed the Lozova Oct. 22 market discrepancy: five local deaths versus four OHCHR-verified. No public-minimum addition.
- W52 rechecked ten incident records. No source or revision records were added and no death toll or public subtotal changed.
- W52 retained the unknown exact time of death for the two Zolota Balka victims, the unresolved Novobavarsky Telegram post identity and the unspecified identity/military status of the Dnipro Dec. 1 office victim.
- W52 reconfirmed the Kramatorsk Oct. 8 car-strike deaths as an established exclusion from the historical public subtotal.
- Corrected the Kramatorsk Oct. 22/23 source assignment and added the separate Oct. 23 City Council source record in Stage 331.
- Regenerated the incident CSV after each data change. Check exact parity after every subsequent update.

## Exact resume point

1. W52 sample and record checks are complete. First confirm the final W52 commit's fatality-ledger validation, chronology validation and GitLab backup workflows all succeeded.
2. If any workflow failed, inspect and fix only the failure, then rerun the relevant workflow. Do not redo the ten W52 factual checks unless new evidence appears.
3. Recalculate the inventory and confirm exact CSV parity, unique source IDs and unique revision IDs.
4. The next scheduled deterministic weekly second-review sample is ISO 2026-W53, seed 202653, using `scripts/sample_for_review.py`. Confirm the population and the saved W52 sample before selecting it.
5. Keep chronology publication work separate from ledger reconciliation.

## Current inventory after Stage 334

- 229 incident records
- 731 source records
- 551 final documented deaths in the incident ledger
- 306 revision entries (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49 (not an itemized list of missing cases)

No death toll, revision value or public subtotal changed in Stage 334. Recalculate these figures from the ledger after later stages.

## Re-entry rule

Start from this marker, then read Stage 334 and the W52 review log. Do not redo Stages 289–334. Reopen a closed historical lead only on new, specific evidence that could change its disposition. Keep chronology publication work separate from ledger reconciliation.
