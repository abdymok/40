# Stage 365 checkpoint — Dec. 9 Sloviansk fatality reconciliation

Date: Dec. 10, 2026
Fatality-data merge: 40/main commit d1c04961eb17c1e9d79f1206e40f69d408ccd8ef. Current chronology commit: 853fe5f471ab36603bc0fd50f1ba59f5db91e178.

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

Validation and deployment completed:

- [PR #215 merged](https://github.com/abdymok/40/pull/215) as d1c04961eb17c1e9d79f1206e40f69d408ccd8ef.
- [Fatality-ledger validation](https://github.com/abdymok/40/actions/runs/48500365438) — success.
- [Chronology validation](https://github.com/abdymok/40/actions/runs/48500489017) — success.
- [GitHub Pages deployment](https://github.com/abdymok/40/actions/runs/48500488799) — success.
- [GitLab backup](https://github.com/abdymok/40/actions/runs/48500489177) — success.

## Downstream Ladder data delivery

- [ukraine-war-register PR #97](https://github.com/abdymok/ukraine-war-register/pull/97) merged as ed8a595586cc46d343fd9218d5d492873ef8dd0b. [Observation/place validation](https://github.com/abdymok/ukraine-war-register/actions/runs/48501023115) — success.
- [The Ladder PR #6](https://github.com/abdymok/the-ladder/pull/6) merged as 7e955434f582e7b3a184843b0836255c581962eb. [Pages deployment](https://github.com/abdymok/the-ladder/actions/runs/48501416738) — success.
- The four primary feeds and supporting source inventory v1.3 were verified byte-for-byte against the canonical register exports.
- Published URL unchanged: https://abdymok.github.io/the-ladder/?v=20261210f.
