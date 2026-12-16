> **Superseded by Stage 373.** The separate two-death Kamianske drone incident described below was based on an incorrect source crosswalk. It has been removed from the canonical ledger. The Dec. 16, 07:32 regional summary reports one Kamianske railway fatality and one Dnipro woman already recorded separately. The railway attack was first reported Dec. 15 at 20:08, and its incident date is now Dec. 15. See [Stage 373](STAGE-373-CHECKPOINT.md) for the correction and current totals.

# Stage 372 checkpoint — Dec. 16 Kamianske district drone attack

Date: Dec. 16, 2026
Branch: `dec16-kamianske-drone-attack-two-unresolved`
Base: `main` at `904c6f8` (post-PR #250)

## Result

The incident ledger now contains **267 records / 633 documented deaths / 806 source records / 346 revisions**. The provisional public civilian fatality minimum remains **≥581 through Dec. 16**. The raw arithmetic difference is **52 (633 − 581)**. It remains an aggregate comparison between datasets with different membership, not a list of 52 individually identified missing deaths.

Two deaths from a separate drone attack on Kamianske district are now recorded as one new incident with `scope_classification: unresolved`. The official reports identify the victims as a man and a woman but do not identify their civilian or non-combatant status. Both deaths are retained in the incident ledger and excluded from the public minimum. No public-minimum change is made.

## 1. Kamianske district drone attack — two deaths, status unresolved

Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha reported:

- **06:38:** a UAV struck Kamianske district. Consequences were being clarified. [Official post](https://t.me/dnipropetrovskaODA/22976).
- **07:26:** two people, a man and a woman, were killed. A fire broke out. Administrative buildings, a shop and private houses were damaged. [Official post](https://t.me/dnipropetrovskaODA/22978).
- **12:05:** the administration confirmed two deaths and updated the injury toll to 12. Damage included several administrative buildings, a school, five private houses, an outbuilding, four shops and infrastructure. Nine cars were damaged and four destroyed. [Official post](https://t.me/dnipropetrovskaODA/22980).

The victims' civilian or non-combatant status is not stated in these reports. The new incident is recorded as:

- Incident ID: `UA-DNP-KAMIANSKE-2026-12-16-DRONE-ATTACK-RESIDENTIAL-INFRASTRUCTURE`
- Documented deaths: 2
- Scope classification: `unresolved`
- Evidence classification: `official_only`
- `ledger_effective_at`: null
- Public-minimum contribution: 0 pending victim-status evidence

The new record is distinct from the Dec. 16 railway-infrastructure attack in Piatykhatky and Saksahanska communities. Hanzha's 07:32 report recorded one railway death. Ukrzaliznytsia later identified the victim as an assistant driver of a commuter electric train on the Prydniprovska Railway. That railway death remains classified as civilian and included in the public minimum. The two attacks must not be merged.

## 2. Accounting

One new incident, two documented deaths, three official source records and one revision are added:

- Incident records: 266 → **267**
- Documented deaths: 631 → **633**
- Source records: 803 → **806**
- Revisions: 345 → **346**
- Public civilian minimum: remains **≥581**
- Raw ledger-minus-public difference: 50 → **52**

The two new deaths are not added to the public minimum because the available evidence does not establish civilian or non-combatant status. The separate railway death remains included.

## 3. Kyiv alert-series checkpoint

PR #250 separately reconciled the official Kyiv Digital interval **12:19–12:54 on Dec. 16**, reported as 35 minutes. The alert series now records **474 completed intervals** and **15 days, 15 hours, 55 minutes and 53 seconds** through the 12:54 all-clear.

The 13:46 alerts.in.ua SITREP reports three Kyiv city alerts totalling 86 minutes. Kyiv Digital's interval-specific durations for 00:11–00:50 (38 minutes), 04:07–04:19 (11 minutes) and 12:19–12:54 (35 minutes) total 84 minutes. The two-minute discrepancy is documented in the Method page. The working total retains Kyiv Digital's interval-specific durations. This alert correction does not change fatality totals.

## Files updated

- `fatality-ledger/incidents.json`: added the two-death unresolved Kamianske drone-attack incident and three official source records.
- `fatality-ledger/incident-ledger.csv`: regenerated from the canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md`: Dec. 16 row updated to 5 records / 8 deaths. Total updated to 267 / 633.
- `fatality-ledger/README.md`, `RESUME-HERE.md` and `HISTORICAL-INCLUSION-QUEUE.md`: current inventory and scope notes refreshed.
- `fatality-ledger/METHOD-TO-LEDGER-RECONCILIATION.md`: Stage 372 amendment added.
- `method/index.html`: two unresolved deaths and current ledger totals documented in the fatality reconciliation.
- `articles/critical-infrastructure-damage.html`: separate 07:26 chronology entry and update note added. The public minimum remains ≥581 and the alert dashboard remains 474 / 15d 15h 55m 53s through 12:54.
- `articles/changes.html`: dated reconciliation entry added.

## Validation targets

Run:

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Expected ledger totals: **267 records, 633 documented deaths, 806 source records and 346 revisions**. Expected CSV export check: **267 rows and 633 deaths**. Confirm the two Kamianske incidents remain separate, the new drone-attack record remains unresolved and excluded from the public minimum, and the Method and chronology pages agree at **≥581**. Verify GitHub Actions checks, GitLab backup and the Pages deployment before describing the rendered page as live.

PR #196 remains a conflicting draft. Do not merge or force-push it. The v1.0.3 review release remains immutable.
