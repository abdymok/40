# Reconciliation resume marker — start here

Date: Dec. 5, 2026  
Current completed checkpoint: [Stage 331](STAGE-331-CHECKPOINT.md)  
Detailed sampled-record audit: [2026-W49 second review](reviews/2026-W49.md)

## Do not repeat

Stage 331 is committed and validated. Do not rerun its historical-lead research or its ISO W49 sample unless new evidence appears.

Completed in Stage 331:
- Closed the stale Kramatorsk Oct. 9 lead against the already-recorded incident and Stage 138 historical-membership finding. No additional death.
- Closed the Kharkiv Oct. 19–25 weekly-aggregate research sweep at the evidence limit. One city death is matched to the existing Oct. 24 Novobavarsky incident; two deaths remain unallocated. No placeholder incidents or toll additions.
- Completed the deterministic 10-record ISO 2026-W49 second review (seed 202649). The ten IDs, checks, exceptions and source limitations are in the W49 review log.
- Corrected the Kramatorsk Oct. 22/23 source assignment and added the separate Oct. 23 City Council source record.
- Regenerated the incident CSV and verified it matches the deterministic exporter exactly.
- GitHub Actions passed: chronology validation, fatality-ledger validation (including CSV parity), and GitLab backup ancestry/backup.

## Exact resume point

1. Begin the next deterministic weekly second-review sample: ISO 2026-W50, using seed 202650 and the same sampling procedure documented in the W49 review.
2. Record the exact ten sampled incident IDs before reviewing them. Do not substitute convenient records or silently change the sample.
3. Check each sampled record against its source evidence for date, place, deaths, victim/incident overlap, source assignment and revisions. Record inaccessible source bodies as limitations, not as verified evidence.
4. Update `last_verified_date` only for records actually reviewed. Make corrections only when supported by evidence.
5. If `incidents.json` changes, regenerate `incident-ledger.csv` with the repository's deterministic exporter and verify exact parity. Check source-ID uniqueness and ledger/revision invariants.
6. Write a dated W50 review log and a new checkpoint before moving to the next stage. Run the repository validators and GitLab backup workflow; report their actual outcomes.

## Frozen Stage 331 inventory

- 229 incident records
- 727 source records
- 551 final documented deaths in the incident ledger
- 306 revision entries (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49 (not an itemized list of missing cases)

No death toll, revision value or public subtotal changed in Stage 331. Do not carry forward these figures as current if subsequent stages change the data; recalculate from the ledger.

## Re-entry rule

Start with this marker, then read the Stage 331 checkpoint and W49 review log. Do not redo Stages 289–331. Reopen a closed historical lead only on new, specific evidence that could change its disposition. Keep chronology publication work separate from ledger reconciliation.
