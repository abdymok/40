# Stage 334 checkpoint — ISO W52 second review

Date: Dec. 5, 2026  
Previous checkpoint: [Stage 333](STAGE-333-CHECKPOINT.md)  
Review log: [2026-W52 second review](reviews/2026-W52.md)  
Resume marker: [RESUME-HERE.md](RESUME-HERE.md)

## Scope

Completed the deterministic 10-record second-review sample for ISO 2026-W52 using seed 202652. The selection was reproduced using the repository script's exact `random.Random(seed).sample(records, 10)` procedure, including the CPython set-based selection path for the 229-record population. The implementation reproduced all ten saved IDs in each of the W49, W50 and W51 review logs before W52 was accepted. The W52 sample is fixed and recorded in the review log.

## Review result

- Ten records reviewed: Kramatorsk (Oct. 8), Korotych (Oct. 21), Kharkiv Novobavarsky district (Oct. 24), Kherson minibus (Oct. 25), Zolota Balka (Nov. 13), Horenychi (Nov. 19), Zaporizhia Dnipro district (Nov. 26), Krasnopillia community (Nov. 27), Nizhyn (Nov. 27), and Dnipro (Dec. 1).
- All ten records now have `last_verified_date: 2026-12-05`.
- No source or revision records were added.
- No death toll, revision value, effective date or public subtotal changed.
- The Kramatorsk Oct. 8 car strike remains an established exclusion from the historical public subtotal; it is distinct from the same-day bus strike.
- The Zolota Balka two-death toll is corroborated by the Nov. 13 regional administration report and the Nov. 14 Berislav district report. The exact time of death remains unknown; the two reports refer to the same two people.
- The Kharkiv Novobavarsky source identity exception for Syniehubov post 27017 remains unresolved. The other official and media sources support the one-death count. No guessed post ID was substituted.
- The Dnipro Dec. 1 office victim's identity and military status remain unspecified in available reporting. No identity or occupation was inferred.
- The Nizhyn seven-death final toll is distinct from the separate Chernihiv city fatality reported in the same regional update.

## Inventory and effect

- Incident records: 229
- Source records: 731
- Final documented deaths in incident ledger: 551
- Revision entries: 306 (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49

The incident CSV was regenerated after the ten verification-date updates. No source IDs, revision IDs, incident counts, death totals or effective dates changed. A fresh comparison confirmed byte-for-byte parity with the deterministic exporter. All 731 source IDs and 306 revision IDs are unique.

## Validation results

The W52 data and documentation state at commit `33adc757490a31fa8a3cb8d43de015a59982b9a0` passed all three repository workflows:
- Fatality-ledger validation: run `47476623099`, success. Ledger/revision validation and CSV parity both passed.
- Chronology validation: run `47476623127`, success.
- GitLab backup: run `47476623105`, success. Main ancestry verification and backup of main and tags passed.

The Stage 334 checkpoint and resume-marker updates are documentation-only. Their resulting commit workflows are checked separately before final handoff.

## Resume point

W52 is complete after the validations above pass. Do not repeat W49–W52 or Stages 289–334. The next deterministic weekly second-review sample is ISO 2026-W53, seed 202653, when that review is scheduled. Reopen the Zolota Balka date/time question or the Novobavarsky source-identity exception only if new, specific evidence appears.
