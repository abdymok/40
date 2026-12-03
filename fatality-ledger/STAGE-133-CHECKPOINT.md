# Stage 133 checkpoint — correct the Nov. 27 public baseline

Date: Dec. 3, 2026

## Finding

The previous audit treated 427 as the Nov. 27 public minimum. That was incorrect. The 427 figure was the Nov. 26 checkpoint before a further sequence of public additions. By Nov. 27, the method page had reached 435.

The Nov. 27 ledger snapshot contained 473 final documented deaths. Its correct comparison with the public minimum is therefore:

- Public minimum: 435
- Incident ledger: 473
- Difference: 38

The current difference of 46 is not unchanged from Nov. 27. It is eight larger.

## Direct public sequence from 427 to 435

The method-page history records these additions after the 427 checkpoint:

| Addition | Deaths | Running public minimum |
|---|---:|---:|
| Odesa region, Nov. 26 | +1 | 428 |
| Horodnia and Kramatorsk off-duty rescuer, Nov. 24 | +2 | 430 |
| Nov. 22 Sloviansk residential strike, three further recoveries | +3 | 433 |
| Izium, Nov. 27 overnight attack | +1 | 434 |
| Kryvyi Rih, Nov. 26–27 drone attacks | +1 | 435 |

The public minimum was therefore 435 by the Nov. 27 checkpoint.

## What the 473-death ledger snapshot contained

The ledger snapshot at commit `bce7f16906883ec915aa6d9bcb2e7c6e9a2d9c47` contains 191 records and 473 final documented deaths. The Nov. 22 Sloviansk record still had a final toll of two and only its initial 2-death revision. It did not yet contain the 2→5 revision for the three additional recoveries already reflected in the public 435.

The five other deaths in the 427→435 public sequence were not represented by distinct incident records in that 473-death snapshot:

1. Odesa region, Nov. 26 — one 70-year-old man.
2. Horodnia, Nov. 24 — one man killed at a woodworking enterprise.
3. Kramatorsk, Nov. 24 — one off-duty rescuer.
4. Izium, Nov. 27 — one woman killed in an overnight attack.
5. Kryvyi Rih, Nov. 26–27 — one person killed in drone attacks.

The Dec. 3 source-to-record audit added these five deaths as distinct incident records. The public had already counted them by Nov. 27, so their backfill increased the ledger but not the public minimum.

## Corrected movement across the checkpoints

| Checkpoint | Public minimum | Ledger deaths | Difference |
|---|---:|---:|---:|
| Nov. 27 | 435 | 473 | 38 |
| Dec. 2 | 483 | 504 | 21 |
| Dec. 3, before the 25-death ledger backfill | 492 | 513 | 21 |
| Dec. 3, after the backfill | 492 | 538 | 46 |

From Nov. 27 to Dec. 3, the public minimum increased by 57 (435→492), while the ledger increased by 65 (473→538). The gap widened by eight.

That eight is now explained at the level of the Nov. 27 snapshot:

- Five deaths were already in the public 435 but did not yet have distinct ledger records. They were backfilled on Dec. 3.
- Three further Sloviansk deaths were already in the public 435 but the Nov. 27 ledger still recorded only two deaths for the incident. The ledger later incorporated the 2→5 revision.

All other changes between the Nov. 27 and Dec. 3 totals are matched between the public minimum and the ledger. The 25-death Dec. 3 backfill also includes 20 deaths that entered the public count after Nov. 27; those 20 are present in both current totals and do not widen the net difference.

## What remains unresolved

This corrects the comparison baseline and explains why the gap widened from 38 to 46. It does not resolve the original 38-death net difference at the Nov. 27 checkpoint. The 17-entry historical-inclusion queue, net +27, remains open. Established exclusions, historical subtotal corrections and scope differences must continue to be considered separately. Do not infer that the 17-entry queue equals the 38 gap, and do not change the public minimum to balance the ledger.

## Integrity

- Public minimum remains 492 through Dec. 3.
- Incident ledger remains 219 records, 550 sources and 538 final documented deaths.
- No incident toll or effective date was changed in this stage.
- The method page, reconciliation files and Stage 132 checkpoint were corrected to use 435 as the Nov. 27 public baseline.
- The previous statement that the 46-death difference was unchanged from Nov. 27 is withdrawn.

## Sources and repository evidence

- Method-page update that raised the public minimum to 435: commit `8aad1f66e39cf2b608afc8edfa50f6587f26fce9`.
- Nov. 27 ledger snapshot: commit `bce7f16906883ec915aa6d9bcb2e7c6e9a2d9c47`.
- Dec. 2 public-to-ledger arithmetic: `RECONCILIATION-2026-12-02.md`.
- Dec. 3 backfill and current totals: `RECONCILIATION-2026-12-03.md`.
