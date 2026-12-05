# Stage 335 checkpoint — ISO W53 second review

Date: Dec. 5, 2026  
Previous checkpoint: [Stage 334](STAGE-334-CHECKPOINT.md)  
Review log: [2026-W53 second review](reviews/2026-W53.md)  
Resume marker: [RESUME-HERE.md](RESUME-HERE.md)

## Scope

Completed the deterministic 10-record second-review sample for ISO 2026-W53 using seed 202653. The selection was reproduced using the repository script's exact `random.Random(seed).sample(records, 10)` procedure, including the CPython set-based selection path for the 229-record population. The implementation reproduced all ten saved IDs in each of the W49, W50, W51 and W52 review logs before W53 was accepted. No prior W49–W52 sample record was selected again. The W53 sample is fixed and recorded in the review log.

## Review result

- Ten records reviewed: Kharkiv Kholodnohirsky district (Oct. 12), Kharkiv market (Oct. 16), Iverske (Oct. 27), Orikhiv (Oct. 30), Serhiivka (Nov. 4), Kyiv Solomiansky district (Nov. 12), Chernihiv region energy attack (Nov. 19), Kramatorsk off-duty rescuer (Nov. 24), Odesa region (Nov. 26), and Kramatorsk shop attack (Nov. 29).
- All ten records now have `last_verified_date: 2026-12-05`.
- Three corroborating source records were added: direct Zaporizhia Regional Police evidence for Orikhiv, Ukrinform for the Kyiv Solomiansky district fatality, and Suspilne Odesa for the Nov. 26 Odesa-region fatality.
- The Orikhiv and Solomiansky evidence classifications were corrected from `media_reported` and `official_only`, respectively, to `official_and_media`.
- The Chernihiv regional record's unsupported district value was cleared; the Odesa record's unsupported settlement value was cleared because the exact victim settlement is not identified in the sources.
- No incident death toll, revision value, `ledger_effective_at` or public running minimum changed.
- The Kharkiv Oct. 16 ledger retains two final documented deaths while preserving the preliminary three-death public increment and the un-applied downward correction.
- The Kharkiv Oct. 12 four-death incident remains an established exclusion from the historical public subtotal.
- The Kramatorsk Nov. 24 off-duty rescuer fatality is separate from the earlier same-day two-death/two-injury summary, which was published before the 13:40 attack.

## Inventory and effect

- Incident records: 229
- Source records: 734
- Final documented deaths in incident ledger: 551
- Revision entries: 306 (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49

The incident CSV was regenerated after the source and location updates and the ten verification-date updates. A fresh comparison against the committed CSV confirmed byte-for-byte parity. All 734 source IDs and 306 revision IDs are unique.

## Validation results

The W53 data and documentation state at commit `cedeab20c027fb93420e36fe6f7eb2613e4efac8` passed all three repository workflows:
- Fatality-ledger validation: run `47477058158`, success. Ledger/revision validation and CSV parity both passed.
- Chronology validation: run `47477058151`, success.
- GitLab backup: run `47477058146`, success. Main ancestry verification and backup of main and tags passed.

The Stage 335 checkpoint and resume-marker updates are documentation-only. Their resulting commit workflows are checked separately before final handoff.

## Resume point

W53 is complete after the validations above pass. Do not repeat W49–W53 or Stages 289–335. The next deterministic weekly second-review sample is ISO 2027-W01, seed 202701, when that review is scheduled. Reopen a W53 issue only if new, specific evidence appears.
