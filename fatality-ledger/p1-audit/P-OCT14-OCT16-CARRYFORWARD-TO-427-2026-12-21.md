# Historical P carry-forward: Oct. 14 and Oct. 16 subtotal discrepancies — 21 December 2026

**Status:** read-only source reconciliation; no historical public figure or canonical incident changed.

## Findings

Two separate one-death overstatements enter the historical public-minimum lineage before the Oct. 28 ≈148 baseline:

1. **Oct. 14, 82→92:** the published subtotal rises by ten, while the dated incident descriptions support nine distinct new deaths. The 82→85 update repeats two Desniansky deaths already included in the ≈82 baseline; the 85→89 update describes five distinct additions while the displayed subtotal rises by four. Net result: P is one higher than the distinct-incident arithmetic at ≈92.
2. **Oct. 16, 95→98:** the dashboard adds three deaths in the Kharkiv market strike, but the final incident toll is two. The official correction does not produce a -1 subtraction from the historical subtotal. A second one-death overstatement enters.

Stage 124 explicitly concludes that both discrepancies are present by the ≈118 snapshot, are carried into the Oct. 28 ≈148 baseline, and have no recorded subtraction in the additive 148→421 bridge or the later 421→427 update. The published subtotal therefore appears to carry both historical differences forward through P=427.

## Other scope and membership changes

The two known one-death overstatements cannot be used as a stand-alone correction to P:

- **99→102 / 103→100:** three Chabany deaths were temporarily included and then removed after the source basis was judged insufficient. This is a separate correction within the Oct. 20 sequence.
- **118→121:** the three Chabany deaths were later included again after corroboration. They remain in the historical P sequence, although the current structured ledger excludes them because the later review judged the source basis insufficient.
- **121→123:** Stage 130 supersedes the preliminary Stage 63/124 interpretation. The contemporaneous project update at 16:53:38 UTC explicitly attributes the +2 to two victims of the Oct. 22 Zaporizhia private-house strike (OVA post 68556). The third victim was reported at 18:22 UTC, after the 16:52:18 UTC dashboard commit, and is an established P exclusion. The initial two deaths are included; the third is not.
- **123→148:** the Oct. 25–28 sequence adds 25 through itemized updates.
- **148→167:** now fully allocated as Dnipro railway station 14 + Chernihiv 2 + Kremenchuk 3 = 19. The two Chernihiv deaths previously absent from the revision-only 42-row map are identified in Stage 28's 161→163 transition.
- **148→421 and 421→427:** the surviving bridge is additive and contains no recorded subtraction for either one-death overstatement.

The 148 baseline is not a complete incident roster. It contains the two known one-death historical subtotal overstatements, the three Chabany deaths in the 118→121 historical inclusion, and the two Zaporizhia deaths explicitly allocated to 121→123. Other current-ledger incidents also have unresolved membership in the 148 baseline or 421 carry-forward. Positive and negative differences cannot be collapsed into one correction without a complete incident-level roster.

## Evidence trail

- [Stage 122 — Oct. 14 82→92 arithmetic](../STAGE-122-CHECKPOINT.md).
- [Stage 124 — Oct. 14/16 discrepancies through ≈148](../STAGE-124-CHECKPOINT.md).
- [Stage 130 — direct 121→123 attribution to two Zaporizhia victims; Stage 63 is superseded on this point](../STAGE-63-CHECKPOINT.md).
- [Stage 100 — 123→148 bridge](../STAGE-100-CHECKPOINT.md).
- [Stage 106 — 148→421 carry-forward](../STAGE-106-CHECKPOINT.md).
- [P 148→167 incident reconciliation](P-148-167-BRIDGE-2026-12-21.md).
- [P 421→427 bridge](P-421-427-BRIDGE-2026-12-21.md).

## Decision boundary

- Keep the historical Oct. 14 and Oct. 16 discrepancies separately recorded.
- Do not reduce P=427 or any later published minimum by two.
- Keep the two Zaporizhia deaths separate from the Oct. 14 and Oct. 16 one-death subtotal overstatements; the third Zaporizhia death is excluded from P.
- Do not alter incidents.json, revision history, ledger_effective_at, scope decisions or canonical exports.
- The next required work is a complete incident-level reconstruction of the ≈148 baseline and 148→421 carry-forward, including which current-ledger incidents were or were not present. Until then, P remains a historical published subtotal, not a recomputable sum of current incident records.
