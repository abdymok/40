# Ukraine, 1 October to 30 December 2026: reported deaths and physical damage

Prepared 31 December 2026 from the published ukraine@war chronology, the canonical fatality ledger and the 23 December physical-damage snapshot, extended with chronology observations published through 30 December.

This is the updated combined public snapshot. The 23 December directory is retained unchanged as a historical release.

## Files

| File | One row is | Rows |
|---|---|---:|
| reported-fatalities.csv | a fatal incident or a separately reported residual toll | 338 |
| physical-damage-observations.csv | one reported observation, including grouped chronology entries | 998 |

Both files are UTF-8 CSV. Multiple source URLs in one cell are separated by ` | `. Blank or "not stated" fields mean the available source did not establish the value.

## Fatalities

The fatality file preserves the 23 December public snapshot and adds incident records dated 24–30 December from the canonical fatality ledger. It contains 760 documented deaths in 353 records, of which 673 are classified as civilian in wholly civilian records. These are reported project records, not a complete or independently verified national death toll. Injuries are excluded. Incident dates, not publication dates, determine the period.

The canonical ledger is the source for the added rows. Where the canonical ledger's scope classification is not a settled civilian classification, the public row is not silently described as civilian.

## Physical damage

The 956 observations in the 23 December snapshot are retained. 42 additional observations are drawn from chronology entries dated 24–30 December that explicitly describe physical damage. The new rows preserve the chronology's wording and source links and are marked `held for review`: several entries group multiple affected assets or locations, and have not been independently disaggregated against the private observation register. They should not be treated as a count of unique sites, facilities or attacks.

Service interruptions alone are not physical-damage observations. A report of a strike or threat without a specific physical-damage description is not counted as confirmed damage. The chronology can describe both physical damage and service effects; only the former is represented in this CSV.

## Interpretation and limitations

- One fatality row is an incident or separately reported residual toll, not necessarily one person. Sum `documented_deaths` only after checking status, overlap notes and the canonical ledger.
- A damage row is an observation, not a unique site, facility or attack. Grouped chronology entries may describe more than one asset or location.
- All new chronology-derived damage rows remain held for review; they are transparent additions, not a claim that the underlying private register has been fully reconciled.
- The record is incomplete. It is a source-linked reporting dataset, not a national census or independent verification of every claim.
- Injuries are not included in the fatality CSV.
- Blank or "not stated" fields mean the source material did not establish that value. Do not fill them by inference.
- The reporting window is 1 October–30 December inclusive (91 calendar days). The chronology's formal closeout and January reconciliation are separate from this snapshot.

For the methodology and inclusion rules, see [Method](../../method/). For the source chronology, see [critical-infrastructure-damage.html](../../articles/critical-infrastructure-damage.html). For the historical 23 December release, see [the archived snapshot](../2026-10-01_to_2026-12-23/README.md).
