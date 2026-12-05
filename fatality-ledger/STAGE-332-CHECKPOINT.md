# Stage 332 checkpoint — ISO W50 second review

Date: Dec. 5, 2026  
Previous checkpoint: [Stage 331](STAGE-331-CHECKPOINT.md)  
Review log: [2026-W50 second review](reviews/2026-W50.md)  
Resume marker: [RESUME-HERE.md](RESUME-HERE.md)

## Scope

Completed the deterministic 10-record second-review sample for ISO week 2026-W50 using seed 202650. The sample was reproduced from the repository's Python sampling procedure. As a control, the same implementation reproduced the ten exact IDs in the W49 review log. The sample population was 229 incident records.

## Review result

- Ten sampled records reviewed: Novodonetske (Oct. 27), Bilenke and Druzhkivka (Nov. 2), Yasnohirka (Nov. 4), Kharkiv Saltivsky district (Nov. 11), Odesa (Nov. 13), Balakliia (Nov. 16), Nikopol (Nov. 23), Horodnia (Nov. 24), and Kyiv Sviatoshynsky district (Dec. 2).
- Nine records passed without a toll, date, location or overlap correction.
- Balakliia remains a specific evidence exception. Regional and city officials reported one death, but the original report was preliminary and the death was not repeated in the following day's regional summary. No police/prosecutor or UN confirmation was found in the separate case-file review. The ledger's existing one-death record and Nov. 16 public-subtotal effective date were not silently reversed. Reopen this point only on stronger primary or victim-level evidence.
- Added the Nov. 13 Ukrinform report citing the Odesa Regional Prosecutor's Office. It identifies two women killed and strengthens the Odesa incident record. The source count increases by one.
- Confirmed no additional deaths from the Nov. 2 Donetsk regional four-death aggregate, the Nov. 4 Yasnohirka report, the Nov. 23 Nikopol aggregate, or the Dec. 2 Kyiv citywide total. Each aggregate is reconciled to the already-recorded incident rows, not added again.
- Confirmed the Nov. 24 Horodnia woodworking-enterprise death is separate from the Nov. 25 sawmill death in the same town.
- All ten sampled records have `last_verified_date: 2026-12-05`.

## Inventory and effect

- Incident records: 229
- Source records: 728
- Final documented deaths in incident ledger: 551
- Revision entries: 306 (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49

No death toll, revision value or public subtotal changed. The Odesa source addition and ten verification-date updates were exported to the CSV. The pre-change CSV matched the deterministic exporter exactly. The post-change CSV was regenerated using `python scripts/export_fatality_ledger.py` field ordering and serialization rules.

## Validation

Post-write checks must confirm:
- unique incident, source and revision IDs
- incident CSV exactly matches the deterministic exporter
- fatality-ledger and chronology validation workflows pass
- GitLab backup workflow passes

Do not report validation or backup as complete until the corresponding workflow runs have finished successfully.

## Resume point

W50 is complete. The next deterministic weekly second-review sample is ISO 2026-W51 using seed 202651. Start from [RESUME-HERE.md](RESUME-HERE.md). Do not repeat W49 or W50. Keep the Balakliia evidence exception visible and reopen it only if new evidence appears.
