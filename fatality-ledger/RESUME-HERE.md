# Reconciliation resume marker — start here

Date: Dec. 5, 2026  
Current completed checkpoint: [Stage 333](STAGE-333-CHECKPOINT.md)  
Latest sampled-record audit: [2026-W51 second review](reviews/2026-W51.md)  
Previous sampled-record audits: [W50](reviews/2026-W50.md) · [W49](reviews/2026-W49.md)

## Do not repeat

Stages 331–333 are committed. Do not rerun their historical-lead research or W49/W50/W51 samples unless new, specific evidence appears.

Completed through Stage 333:
- Closed the stale Kramatorsk Oct. 9 lead against the already-recorded incident and Stage 138 historical-membership finding. No additional death.
- Closed the Kharkiv Oct. 19–25 weekly-aggregate research sweep at the evidence limit. One city death is matched to the existing Oct. 24 Novobavarsky incident; two deaths remain unallocated. No placeholder incidents or toll additions.
- Completed the deterministic 10-record ISO 2026-W49 sample (seed 202649), W50 sample (seed 202650), and W51 sample (seed 202651). All exact sample IDs and results are in their review logs.
- W50 added prosecutor-sourced Ukrinform corroboration to the Odesa Nov. 13 record and retained the Balakliia Nov. 16 preliminary-death evidence exception.
- W51 added an Evidence Hub source identifying Dnipro's Nov. 16 additional citywide fatality as a 54-year-old man, while preserving the unknown strike/site.
- W51 documented the Dec. 2 Kyiv discrepancy: the mayor's later total was nine, while the Interior Ministry and State Emergency Service reported ten. The tenth death remains unattributed and is not added.
- W51 reviewed the Lozova Oct. 22 market discrepancy: five local deaths versus four OHCHR-verified. No public-minimum addition.
- Corrected the Kramatorsk Oct. 22/23 source assignment and added the separate Oct. 23 City Council source record in Stage 331.
- Regenerated the incident CSV after source and verification-date changes. Check exact parity after every subsequent update.

## Exact resume point

1. Begin the next deterministic weekly second-review sample: ISO 2026-W52, using seed 202652 and the repository script `scripts/sample_for_review.py`.
2. Reproduce the exact Python `random.Random(seed).sample(records, 10)` selection method. Confirm the W49/W50/W51 control samples match their saved logs before relying on a new sample. Do not substitute convenient records or silently change the sample.
3. Check each selected record against source evidence for date, place, deaths, victim/incident overlap, source assignment and revisions. Record inaccessible source bodies and preliminary-only claims as limitations, not as independently verified evidence.
4. Update `last_verified_date` only for records actually reviewed. Make corrections only when supported by evidence.
5. If `incidents.json` changes, regenerate `incident-ledger.csv` with `python scripts/export_fatality_ledger.py` and verify exact parity. Check source-ID uniqueness and ledger/revision invariants.
6. Write a dated W52 review log and checkpoint. Run the repository validators and GitLab backup workflow. Report only confirmed workflow outcomes.

## Current inventory after Stage 333

- 229 incident records
- 731 source records
- 551 final documented deaths in the incident ledger
- 306 revision entries (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49 (not an itemized list of missing cases)

No death toll, revision value or public subtotal changed in Stage 333. Recalculate these figures from the ledger after later stages.

## Re-entry rule

Start with this marker, then read Stage 333 and the W51 review log. Do not redo Stages 289–333. Reopen a closed historical lead only on new, specific evidence that could change its disposition. Keep chronology publication work separate from ledger reconciliation.
