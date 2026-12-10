# Stage 365 checkpoint — Dec. 9 Sloviansk fatality reconciliation

Date: Dec. 10, 2026
Base: 40/main at 5de46aaa1d7e94106667bd91e983bc5b6cf6a09e

## Evidence and disposition

- Donetsk Regional Military Administration head Vadym Filashkin's Dec. 10, 09:33 operational update reports two people killed and six injured in Sloviansk over the preceding day. Source: [Telegram post 19954](https://t.me/VadymFilashkin/19954).
- Ukrinform reported on Dec. 9 at 19:27 that Sloviansk City Military Administration head Vadym Liakh identified one death, a 48-year-old woman, in morning FAB-250 airstrikes on residential areas. The report said two people were injured and at least 50 private homes had been damaged or destroyed. [Ukrinform](https://www.ukrinform.net/rubric-ato/4193508-russian-fab-strikes-damage-50-buildings-in-sloviansk-killing-one-and-injuring-several.html).
- No Dec. 9 Sloviansk fatality record was present in the current ledger before this amendment.
- The identified woman is recorded as UA-DON-SLOVIANSK-2026-12-09-FAB-250-RESIDENTIAL-AIRSTRIKES (one death, media_reported).
- The additional death is recorded as UA-DON-SLOVIANSK-2026-12-09-CITYWIDE-RESIDUAL (one-person residual, official_only). The OVA total supports the additional death but does not identify its site or attack. It is not assigned to the FAB-250 strike or any damaged building.
- No police or prosecutor incident-level report identifying the residual was located in this pass. Both deaths are classified civilian under the register's reporting convention; neither source identifies a military victim.

## Accounting

- Public minimum: 523 through Dec. 9 → 525 through Dec. 10 (+2).
- Current ledger: 247 incidents / 575 documented deaths / 761 sources / 324 revisions.
- Raw ledger-minus-public arithmetic difference: 50 (575 − 525). This remains an arithmetic difference, not an identified list of missing deaths.
- The Chernihiv Dec. 9 historical-membership question remains indeterminate. No change to its null ledger-effective date.
- The immutable v1.0.3 review release is unchanged.

## Validation

Run the fatality-ledger validator, deterministic CSV parity check, chronology validator and Pages deployment after this branch is opened as a pull request. Record workflow run links here after completion.
