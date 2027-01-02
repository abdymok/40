# Ukraine, 1 October to 30 December 2026: reported deaths and physical damage

Prepared 31 December 2026 from the published ukraine@war chronology, the canonical fatality ledger and the 23 December physical-damage snapshot, extended with chronology observations published through 30 December; refreshed as a 2 January 2027 reconciliation draft.

This is the updated combined public snapshot. The 23 December directory is retained unchanged as a historical release.

## Files

| File | One row is | Rows |
|---|---|---:|
| reported-fatalities.csv | a fatal incident or a separately reported residual toll | 356 |
| physical-damage-observations.csv | one reported observation, including grouped chronology entries | 998 |

Both files are UTF-8 CSV. Multiple source URLs in one cell are separated by ` | `. Blank or "not stated" fields mean the available source did not establish the value.

## Fatalities

The fatality file is a full export of the canonical incident ledger at the 30 December cutoff, refreshed in the 2 January reconciliation draft. The Chabany three-death record is a ledger backfill for deaths already present in the public minimum; the Novomykolaivka death and Dec. 11 municipal-bus toll revision each add one to the public minimum; the Dec. 27 Sloviansk airstrikes add two deaths after the late recovery of another resident's body. On 2 January, the Dec. 5 Izium death was reclassified as civilian after the prosecutor identified the victim as a 46-year-old freight forwarder; this adds one to P and the wholly-civilian subtotal without changing D. It contains 768 documented deaths in 356 records, of which 679 are in records classified wholly as civilian. These are reported project records, not a complete or independently verified national death toll. Injuries are excluded. Incident dates, not publication dates, determine the period.

The canonical ledger is the source for all fatality rows. Where the canonical ledger's scope classification is not a settled civilian classification, the public row is not silently described as civilian.

## Physical damage

The 956 observations in the 23 December snapshot were used as the baseline. Compared with that file, 43 new record IDs were added from chronology entries dated 24–30 December that explicitly describe physical damage, while one earlier observation was removed; the net increase is 42 rows, to 998. Of the 43 additions, 38 are marked `approved` and five `held for review` in this chronology-derived CSV. These are CSV review labels, not a substitute for the canonical register's asset-level review. Several entries group multiple affected assets or locations and have not been independently disaggregated against the private observation register. They should not be treated as a count of unique sites, facilities or attacks.

Service interruptions alone are not physical-damage observations. A report of a strike or threat without a specific physical-damage description is not counted as confirmed damage. The chronology can describe both physical damage and service effects; only the former is represented in this CSV.

## Interpretation and limitations

- One fatality row is an incident or separately reported residual toll, not necessarily one person. Sum `documented_deaths` only after checking status, overlap notes and the canonical ledger.
- A damage row is an observation, not a unique site, facility or attack. Grouped chronology entries may describe more than one asset or location.
- The chronology-derived CSV is a reconciliation checklist, not the canonical asset-level register. Its `approved` and `held for review` labels do not by themselves establish whether an item has been processed or approved in that register.
- The record is incomplete. It is a source-linked reporting dataset, not a national census or independent verification of every claim.
- Injuries are not included in the fatality CSV.
- Blank or "not stated" fields mean the source material did not establish that value. Do not fill them by inference.
- The reporting window is 1 October–30 December inclusive (91 calendar days). The chronology's formal closeout and January reconciliation are separate from this snapshot.

For the methodology and inclusion rules, see [Method](../../method/). For the source chronology, see [critical-infrastructure-damage.html](../../articles/critical-infrastructure-damage.html). For the historical 23 December release, see [the archived snapshot](../2026-10-01_to_2026-12-23/README.md).
