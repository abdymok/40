# Stage 380 checkpoint — Dec. 16 Kharkiv fourth fatality

Date: Dec. 17, 2026  
Branch: `dec17-kharkiv-fourth-fatality-reconciliation`  
Base: `main`

## Finding

At 23:52 on Dec. 16, Ukrinform reported that the citywide death toll from Russian attacks on Kharkiv that day had risen to four after rescuers recovered one body from rubble in Kyivsky district. At 22:11, Kharkiv Regional Military Administration head Oleh Syniehubov had reported the recovery and said two more people might remain under rubble.

Primary source: [Syniehubov, official Telegram post 28729](https://t.me/synegubov/28729).  
Citywide confirmation: [Ukrinform, Dec. 16, 23:52](https://www.ukrinform.ua/rubric-regions/4196105-kilkist-zagiblih-u-harkovi-zrosla-do-cotiroh.html).  
Additional reporting: [NV, Dec. 16, 23:57](https://nv.ua/ukr/ukraine/events/udar-bpla-po-harkovu-zagibli-ta-poraneni-v-kijivskomu-rayoni-mista-50668735.html); [Interfax-Ukraine, Dec. 16, 22:35](https://interfax.com.ua/news/general/1253533.html); [Suspilne Kharkiv](https://suspilne.media/kharkiv/1466485-pid-zavalami-se-mozut-buti-dvoe-ludej-naslidki-rosijskih-atak-na-harkiv-16-grudna/).

## Incident attribution

The three deaths already recorded for Dec. 16 were two at the morning industrial-site strike and an 85-year-old woman killed in a separate residential-building strike. The additional body recovery is a fourth citywide death.

Contemporaneous reporting conflicts on the impact site. NV links the 22:11 recovery to the 17:56 drone strike reported in Syniehubov's preceding post 28728. Interfax-Ukraine labels the same 22:11 recovery as part of the morning missile strike. Gwara Media had reported two bodies recovered from the morning industrial-site debris at 17:46. The official recovery post itself identifies Kyivsky district but does not name the exact building or strike. The new record therefore stays at district level and is not assigned to either impact site pending clearer primary evidence. This preserves the confirmed additional death without guessing or double-counting an existing victim.

## Decision

Add one civilian fatality as a separate district-level incident record, dated Dec. 16. Keep the exact impact site and strike attribution unresolved. Do not revise the existing morning industrial-site record or the separate 85-year-old woman's record. No injury figures are added.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Public civilian minimum | ≥588 | ≥589 |
| Incident records | 270 | 271 |
| Documented deaths | 638 | 639 |
| Source records | 818 | 824 |
| Revision records | 352 | 353 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum remains a provisional project minimum, not a complete national count. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing people.

## Files updated

- `fatality-ledger/incidents.json` — one district-level Kharkiv fatality record, six source records and one revision.
- `fatality-ledger/incident-ledger.csv` — regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md` — Dec. 16 and overall totals refreshed.
- `articles/critical-infrastructure-damage.html` — 22:11 fatality entry and current dashboard/footer totals.
- `method/index.html` — source-attribution note and current totals.
- `articles/changes.html` — correction summary and dated audit note.
- `fatality-ledger/README.md` and `fatality-ledger/RESUME-HERE.md` — current inventory and handover.

## Validation required

```bash
python scripts/validate_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 271 records, 639 deaths, 824 sources and 353 revisions. Inspect the rendered Dec. 16 chronology entry, the ≥589 dashboard, the Method totals and the live Pages deployment. No historical incident or prior entry is to be removed.
