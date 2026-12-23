> **Superseded on 23 December 2026.** The Step 1 crosswalk in [Stage 393](STAGE-393-CHECKPOINT.md) retains both Dec. 22 deaths in the ledger but classifies their civilian status as unresolved. The earlier claim that they raise the public minimum to ≥618 is withdrawn. This original checkpoint is preserved below as a record of the earlier proposal, not as the current decision.

# Stage 392 — Dec. 22 fatality reconciliation

Date: Dec. 23, 2026  
Base: current PR branch from main commit c2300e788d9fc213531518a4a4fe1aa772746ac0

## Decision

Add two distinct civilian deaths from Dec. 22 to the provisional public minimum, moving it from ≥616 through Dec. 21 to ≥618 through Dec. 22. The Kyiv mayor's preliminary report and the subsequent State Emergency Service confirmation describe one person and are counted once.

## Accepted additions

1. **Bohdanivka community, Pavlohrad district, Dnipropetrovsk region — one death.** Regional Military Administration head Oleksandr Hanzha reported one person killed in the Dec. 22 attack; a private house and another structure were destroyed. The victim was not identified as military. Source: [Hanzha, Dec. 22, 07:30](https://t.me/dnipropetrovskaODA/34189). Incident ID: `UA-DNE-BOHDANIVKA-2026-12-22-ATTACK-ONE-KILLED`.
2. **Kyiv, Sviatoshynskyi district — one death.** Mayor Vitali Klitschko's 00:00 Dec. 23 update reported that a body had been found in the courtyard of the damaged five-storey residential building. The State Emergency Service subsequently confirmed one person killed. These are successive reports of the same fatality, not two deaths. Sources: [Klitschko, Dec. 23, 00:00](https://t.me/vitaliy_klitschko/8509); [State Emergency Service, Dec. 23](https://t.me/dsns_telegram/83740). Incident ID: `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-22-BALLISTIC-STRIKE`.

## Reconciliation

- Public minimum: ≥616 through Dec. 21 → **≥618 through Dec. 22**.
- Incident ledger: 291 records / 666 documented deaths / 866 sources / 375 revisions → **293 / 668 / 869 / 377**.
- Raw ledger-minus-public difference remains 50 (668 − 618). This is an aggregate comparison between datasets with different membership, not a list of 50 individually identified missing deaths.
- Injuries excluded.
- Event date is Dec. 22 for both incidents; the Kyiv source updates were posted just after midnight on Dec. 23.

## Files updated

- `articles/critical-infrastructure-damage.html`: dashboard count and cutoff; fatality explanation; Dec. 23 review note.
- `method/index.html`: dated reconciliation and primary-source links.
- `fatality-ledger/incidents.json`: two incident records.
- `fatality-ledger/incident-ledger.csv`: regenerated rows for the two incidents.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: Dec. 22 total of two records / two deaths.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover.
- No injury figures added; no earlier chronology records removed.
