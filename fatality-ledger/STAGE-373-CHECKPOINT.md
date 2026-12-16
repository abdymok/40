# Stage 373 checkpoint — Kamianske railway source reconciliation

Date: Dec. 16, 2026
Branch: `dec16-remove-unverified-kamianske-drone-entry`
Base: `main` after PR #251

## Finding

The source sequence supplied for review resolves the apparent two-death Kamianske mystery. It does not describe two separate Kamianske attacks with three deaths. It describes one railway-infrastructure attack and one separate fatal attack in Dnipro:

- **Dec. 15, 20:08:** Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha reported a Russian drone attack on railway infrastructure in Kamianske district and said casualty information was still being clarified. [Official post](https://t.me/dnipropetrovskaODA/34027).
- **Dec. 15, 22:29:** Hanzha reported that a 37-year-old woman had been killed in an attack on Dnipro. This is already recorded as the Dec. 15 Dnipro fatality. [Official post](https://t.me/dnipropetrovskaODA/34030).
- **Dec. 16, 07:32:** Hanzha's regional summary reported two deaths across Dnipropetrovsk region: one person killed in the Kamianske district railway-infrastructure attack in Piatykhatky and Saksahanska communities, and the same 37-year-old woman killed in Dnipro. [Official post](https://t.me/dnipropetrovskaODA/34032).

The 07:32 figure of two is a regional total across these two already identified incidents. It is not evidence of two additional deaths in a separate Kamianske district drone attack. The earlier Stage 372 entry used three post references that do not match the source sequence above. That incident was unsupported and has been removed from the canonical ledger. Stage 372 remains in the repository as a superseded historical checkpoint.

## Ledger corrections

- Removed unsupported incident `UA-DNP-KAMIANSKE-2026-12-16-DRONE-ATTACK-RESIDENTIAL-INFRASTRUCTURE` (two deaths, three mismatched source records, one revision).
- Added the Dec. 15, 20:08 Hanzha railway-attack post to the existing railway incident as source `DNP-OVA-KAMIANSKE-2026-12-15-2008`, URL `https://t.me/dnipropetrovskaODA/34027`.
- Corrected the railway incident date from Dec. 16 to Dec. 15 using an `event_date` revision. The attack was first reported on Dec. 15; the fatality was confirmed in the Dec. 16 morning regional summary.
- Retained the railway death as one civilian fatality after the assistant driver was identified by Ukrzaliznytsia.
- Retained the 37-year-old Dnipro woman as one separate civilian fatality under Dec. 15. No death was removed from the public civilian minimum.

## Accounting after correction

- Incident records: **266**
- Documented deaths: **631**
- Source records: **804**
- Revisions: **346**
- Provisional public civilian minimum: **≥581**
- Raw ledger-minus-public difference: **50 (631 − 581)**

Daily distribution is corrected to Dec. 15: **4 records / 10 deaths**; Dec. 16: **3 records / 5 deaths**. The public minimum is unchanged because the unsupported two-death record had never contributed to it.

## Files updated

- `fatality-ledger/incidents.json`: removed the unsupported two-death record, added the Dec. 15 preliminary railway source, and corrected the railway incident date.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md`: Dec. 15 and Dec. 16 rows and grand totals regenerated.
- `fatality-ledger/README.md`, `RESUME-HERE.md`, `HISTORICAL-INCLUSION-QUEUE.md`: current counts and source crosswalk updated.
- `fatality-ledger/METHOD-TO-LEDGER-RECONCILIATION.md`: Stage 373 supersession notice added. Stage 372 preserved as historical but superseded.
- `fatality-ledger/STAGE-372-CHECKPOINT.md`: marked as superseded and linked to this correction.
- `method/index.html`: running fatality reconciliation corrected.
- `articles/critical-infrastructure-damage.html`: removed the unsupported separate Kamianske entry, clarified the two regional deaths, linked both Hanzha posts and updated the correction note.
- `articles/changes.html`: added a dated correction entry.

## Validation

Run:

```
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Expected inventory: **266 records / 631 documented deaths / 804 sources / 346 revisions**. Expected daily totals: Dec. 15 = **4 / 10**; Dec. 16 = **3 / 5**. Expected public minimum: **≥581**. Confirm no references to the removed incident remain in current pages, except the explicit supersession/audit trail in Stage 372 and Stage 373.

PR #196 remains untouched. The v1.0.3 review release remains immutable. No force-push.
