# Oct. 14 initial records and P transition remap — 21 December 2026

**Status:** read-only correction to the audit crosswalks; no canonical data changed.

## Public sequence, in Kyiv time

| P transition | Named incident addition | Displayed increment |
|---|---|---:|
| 80→81 | First death in the Oct. 13 Desniansky residential-building strike | +1 |
| 81→82 | Second death in the same strike | +1 |
| 82→85 | First Holosiivsky death | +3 |
| 85→89 | Third Desniansky death + four Lutsk deaths | +4 |
| 89→90 | Second Holosiivsky death | +1 |
| 90→92 | Two further Lutsk deaths | +2 |

The first two Desniansky deaths were already included in P=82. The 82→85 page update described three Kyiv deaths (two Desniansky and one Holosiivsky), but only the Holosiivsky death was new to P. The displayed +3 therefore overstates distinct additions by two.

The 85→89 page update described four deaths in Lutsk and revised the Kyiv toll from two to three Desniansky deaths. That is five distinct additions against a displayed +4. The 89→90 update adds the second Holosiivsky death; 90→92 adds two more Lutsk deaths. Across 82→92, the named additions total nine while the displayed subtotal rises ten. The net +1 historical discrepancy remains; this remap does not authorize a public-total correction or prove the discrepancy's later carry-forward.

## Initial-record and revision allocations

### Desniansky, Oct. 13 ballistic strike

The incident's current D is three women. The first death is the initial record and enters at 80→81 (Method commit `b630f05`, 02:03 Kyiv). The second death is revision REV-002 (1→2) at 81→82. The third death is REV-003 (2→3) at 85→89, after the P=82 baseline. The former 42-row map assigned REV-002 to 80→81 and REV-003 to 81→82, shifting both revision allocations one checkpoint earlier and conflicting with the dated public sequence. Those two rows are remapped.

### Holosiivsky, Oct. 14 overnight strikes

The initial one-death record enters at 82→85. The second death, revision REV-002 (1→2), enters at 89→90. The 82→85 displayed +3 is not three new Kyiv deaths; two Desniansky deaths were already included in P=82.

### Lutsk, Oct. 14 drone strike

The initial regional report recorded three deaths; the P=85→89 page update describes four Lutsk deaths. The 42-row map's P=4 value for REV-002 is a cumulative final-toll cohort that **includes the initial three plus the 3→4 revision**. It is not an additional +4 on top of the initial record. The final two deaths enter separately at 90→92. Total P contribution for the Lutsk incident is six.

## Evidence

- Stage 122, including the dated snapshots, incident descriptions and arithmetic finding: [STAGE-122-CHECKPOINT.md](../STAGE-122-CHECKPOINT.md).
- Method commits:
  - [b630f05 — 80→81, first Desniansky death](https://github.com/abdymok/40/commit/b630f05c50a0aa7459815a4e63b16e662f63b791).
  - [e394809 — 81→82, second Desniansky death](https://github.com/abdymok/40/commit/e394809eb026530afc1933ccf9514483a740fb1f).
  - [6096fa1 — 82→85, first Holosiivsky death](https://github.com/abdymok/40/commit/6096fa1309044424382b309e2545033c8b017eec).
  - [10a74ad — 85→89, third Desniansky and four Lutsk deaths described](https://github.com/abdymok/40/commit/10a74ad99f3fb3911689965e6449fe41ded0c772).
  - [fdbf975 — 89→90, second Holosiivsky death](https://github.com/abdymok/40/commit/fdbf9759933d6119841de42baf50ab0c03f19a2b).
  - [203f67d — 90→92, final Lutsk toll of six](https://github.com/abdymok/40/commit/203f67dd701b0a0f34d152fcf0bb4b664d8d9c52).

The initial-record P review, 318-row status register, 42-row ordinary-increase map and P checkpoint inventory are updated to reflect this sequence. All six inventory rows have incident attribution; the two Desniansky revision rows are shifted to their supported checkpoints.

## Limits

This corrects the allocation of the named deaths within the dated sequence. It does not resolve the net +1 excess at ≈92, whether that excess carried through to ≈148, or the later aggregate composition of 148→421. No canonical incident, revision, effective date, scope decision, D/A/P total, schema, dashboard or public output changed.

## Resume point

Continue the remaining initial-record P matches by checkpoint cohort. Keep the Oct. 14 +1 discrepancy open until the ≈92→≈118→≈148 carry-forward is directly established; do not balance it against D−P.
