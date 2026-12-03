# Stage 156 checkpoint — Dec. 3, 2026

## Corrected Nov. 27 to Dec. 3 public-to-ledger gap bridge

The current comparison is:

- Nov. 27: 473 incident-ledger deaths and 435 public documented deaths. Difference: 38.
- Dec. 3: 542 incident-ledger deaths and 495 public documented deaths. Difference: 47.
- Change in the net difference: +9.

The nine-death widening is accounted for arithmetically by two components:

1. **+8 deaths already represented in the public subtotal but not yet represented in the Nov. 27 incident-ledger snapshot:** five deaths already in the Nov. 27 public minimum were added as distinct incident records in the Dec. 3 backfill, and three further deaths in the Nov. 22 Sloviansk strike were already included in the Nov. 27 public subtotal but the ledger snapshot still recorded only two.
2. **+1 ledger-only record added after Nov. 27:** the ninth death in Klitschko's Dec. 2 Kyiv citywide total was already included in the public aggregate, but its incident-level citywide residual record was added to the ledger later. This raised the ledger from 541 to 542 without changing the public minimum of 495.

Arithmetic:
- 473 − 435 = 38.
- 542 − 495 = 47.
- 47 − 38 = 9 = 8 + 1.

## Interpretation and limits

This corrects the earlier reconciliation paragraph that stopped at 541 ledger deaths and described an eight-death widening. The current 542 total includes the Dec. 2 ninth Kyiv citywide death as a ledger residual. The public 495 already included that death through the mayor's nine-person citywide aggregate.

This is an arithmetic bridge between two aggregate snapshots, not a full one-to-one incident membership reconciliation. It does not mean that nine deaths are missing, nor does it identify all 47 deaths contributing to the current net difference. The 47 null revision entries and their +93 net revision arithmetic are a separate dimension and must not be substituted for this gap calculation.

No incident record, death toll, public minimum, revision effective date or facility group changed in this stage. The public minimum remains 495; the incident ledger remains 225 records, 571 source records and 542 final documented deaths.

## Files corrected and checked

- [RECONCILIATION-2026-12-03.md](RECONCILIATION-2026-12-03.md): corrected the Nov. 27 to Dec. 3 comparison from 541 to 542 and from an eight-death to a nine-death widening.
- [README.md](README.md): already states the current 542/495 comparison and the ninth citywide residual.
- [METHOD-TO-LEDGER-RECONCILIATION.md](METHOD-TO-LEDGER-RECONCILIATION.md): retains the dated Stage 151 facility note and adds the Stage 153 correction to 153 groups.
- [DAILY-TOTALS.md](DAILY-TOTALS.md): still sums to 225 records and 542 deaths.

## Resume point

Do not repeat the Stage 152 structural audit or the Stage 156 arithmetic correction. The 47-death net difference remains partly unresolved at the incident-membership level. Next work should be limited to new evidence that can match ledger-only records to the dated public subtotal or identify additional missing incident records. Do not force a balancing adjustment.

Related records: [Stage 152](STAGE-152-CHECKPOINT.md), [Stage 153](STAGE-153-CHECKPOINT.md), [Stage 155](STAGE-155-CHECKPOINT.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), and [public-to-ledger reconciliation](RECONCILIATION-2026-12-03.md).
