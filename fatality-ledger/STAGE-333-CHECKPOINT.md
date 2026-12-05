# Stage 333 checkpoint — ISO W51 second review

Date: Dec. 5, 2026  
Previous checkpoint: [Stage 332](STAGE-332-CHECKPOINT.md)  
Review log: [2026-W51 second review](reviews/2026-W51.md)  
Resume marker: [RESUME-HERE.md](RESUME-HERE.md)

## Scope

Completed the deterministic 10-record second-review sample for ISO 2026-W51 using seed 202651. The sample was reproduced using the repository script's actual `random.Random(seed).sample(records, 10)` method. The implementation was checked against the exact W49 and W50 saved samples before selection. An initial W51 candidate generated with a different selection algorithm was discarded before any repository changes; it is not the W51 sample.

## Review result

- Ten sampled records reviewed: Kramatorsk (Oct. 5), Kherson (Oct. 6), Lozova (Oct. 22), Zaporizhia (Nov. 13), Dnipro (two records, Nov. 16), Kyiv Podilsky district (Nov. 19), Kramatorsk (Nov. 23), Seredyno-Budska community (Nov. 23), and Kherson Korabelny district (Dec. 1).
- All ten sampled records have `last_verified_date: 2026-12-05`.
- One linked aggregate record, Kyiv's Dec. 2 citywide residual, was also reviewed and has `last_verified_date: 2026-12-05`.
- Added three source records: the Ukraine Evidence Hub weekly record identifying Dnipro's additional Nov. 16 victim as a 54-year-old man, and Radio Svoboda/Interfax reports documenting the Interior Ministry and State Emergency Service 10-death Kyiv aggregate.
- Updated the linked Kyiv citywide residual's evidence classification to `official_and_media` to match its official and news-report source mix.
- Clarified the Dnipro Nov. 16 residual description. The additional victim is identified as a 54-year-old man, but the exact strike/site and name remain unknown. No separate incident is invented.
- Clarified the Kyiv Dec. 2 citywide residual description. The mayor's 22:08 figure remained nine; the Interior Ministry at 19:19 and SES at 21:05 reported ten. The extra death's incident attribution and civilian status remain unresolved. It is not added.
- No death toll, revision value or public subtotal changed.

## Evidence exceptions retained

- Kramatorsk Oct. 5 remains a valid incident record but is excluded from the public minimum because the project's fatality count begins Oct. 10.
- Lozova Oct. 22 market: five deaths locally reported, four verified by OHCHR, and three in the earlier Evidence Hub case-file version. The later local fifth toll and the UN-verified figure remain separate; no public-minimum addition is made.
- Dnipro Nov. 16: one morning road fatality and one additional citywide residual. The latter is now identified as a 54-year-old man, but the strike/site remains unknown.
- Kyiv Dec. 2: the mayor's nine-death citywide total conflicts with the ten-death Interior Ministry and SES reports. The additional death is not added without incident attribution and victim-level civilian-status evidence.
- Dnipro morning road fatality: police and Ukrainska Pravda report age 32; Ukrinform reports 22. The ledger does not encode age, so no change is made.

## Inventory and effect

- Incident records: 229
- Source records: 731
- Final documented deaths in incident ledger: 551
- Revision entries: 306 (247 with non-null `ledger_effective_at`, 59 null)
- Public running minimum: 502 through Dec. 4
- Net difference: 49

The incident CSV was regenerated after the three source additions, two description clarifications and verification-date updates. Validation confirmed: the regenerated CSV matches the deterministic exporter byte-for-byte. All 731 source IDs and 306 revision IDs are unique.

## Validation results

The final data and documentation state at commit `cce1d78bee6260cd36128f75ac42f457e5a82555` passed all three repository workflows:
- Fatality-ledger validation: run `47474298944`, success. Both ledger/revision validation and CSV parity steps passed.
- Chronology validation: run `47474298956`, success.
- GitLab backup: run `47474298947`, success. Main ancestry verification and backup of main and tags passed.

No validation or backup step remains pending.

## Resume point

W51 is complete. The next deterministic weekly second-review sample is ISO 2026-W52 using seed 202652. Start from [RESUME-HERE.md](RESUME-HERE.md). Do not repeat W49, W50 or W51. Reopen the Lozova, Dnipro or Kyiv evidence exceptions only on new, specific evidence.
