# Reconciliation resume marker — start here

Date: Dec. 5, 2026  
Current completed checkpoint: [Stage 332](STAGE-332-CHECKPOINT.md)  
Latest sampled-record audit: [2026-W50 second review](reviews/2026-W50.md)  
Previous sampled-record audit: [2026-W49 second review](reviews/2026-W49.md)

## Do not repeat

Stages 331 and 332 are committed. Do not rerun their historical-lead research or W49/W50 samples unless new evidence appears.

Completed through Stage 332:
- Closed the stale Kramatorsk Oct. 9 lead against the already-recorded incident and Stage 138 historical-membership finding. No additional death.
- Closed the Kharkiv Oct. 19–25 weekly-aggregate research sweep at the evidence limit. One city death is matched to the existing Oct. 24 Novobavarsky incident; two deaths remain unallocated. No placeholder incidents or toll additions.
- Completed the deterministic 10-record ISO 2026-W49 sample (seed 202649) and documented all ten records.
- Completed the deterministic 10-record ISO 2026-W50 sample (seed 202650) and documented all ten records.
- In W50, added prosecutor-sourced Ukrinform corroboration to the Odesa Nov. 13 record. No death toll or public subtotal changed.
- W50 identified one evidence exception: the Balakliia Nov. 16 one-death report was preliminary and not repeated in the next day's regional summary. Keep the existing ledger entry visible, but do not treat the confirmation question as settled. Reopen only on stronger primary or victim-level evidence.
- Corrected the Kramatorsk Oct. 22/23 source assignment and added the separate Oct. 23 City Council source record in Stage 331.
- Regenerated the incident CSV after ledger changes. The pre-change CSV matched the deterministic exporter exactly.

## Exact resume point

1. Begin the next deterministic weekly second-review sample: ISO 2026-W51, using seed 202651 and the same procedure documented in W49/W50.
2. Record the exact ten sampled incident IDs before reviewing them. Do not substitute convenient records or silently change the sample.
3. Check each sampled record against source evidence for date, place, deaths, victim/incident overlap, source assignment and revisions. Record inaccessible source bodies and preliminary-only claims as limitations, not as independently verified evidence.
4. Update `last_verified_date` only for records actually reviewed. Make corrections only when supported by evidence.
5. If `incidents.json` changes, regenerate `incident-ledger.csv` with `python scripts/export_fatality_ledger.py` and verify exact parity. Check source-ID uniqueness and ledger/revision invariants.
6. Write a dated W51 review log and a new checkpoint. Run the repository validators and GitLab backup workflow. Report only confirmed workflow outcomes.

## Current inventory after Stage 332

- 229 incident records
- 728 source records
- 551 final documented deaths in the incident ledger
- 306 revision entries (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49 (not an itemized list of missing cases)

No death toll, revision value or public subtotal changed in Stage 332. Recalculate these figures from the ledger after later stages.

## Re-entry rule

Start with this marker, then read Stage 332 and the W50 review log. Do not redo Stages 289–332. Reopen a closed historical lead only on new, specific evidence that could change its disposition. Keep chronology publication work separate from ledger reconciliation.
