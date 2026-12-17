# Stage 381 checkpoint — Dec. 15 Zolochiv community FPV fatality

Date: Dec. 17, 2026  
Branch: `dec17-kharkiv-fourth-fatality-reconciliation`  
Base: `main`

## Finding

Mykola Riabukha, 33, an agricultural machinery operator from Zolochiv community, died in hospital on Dec. 16 after a Russian FPV drone struck equipment while he was loading animal feed on Dec. 15.

Primary source: [Zolochiv Settlement Council statement](https://www.facebook.com/groups/2088160274750979/?hoisted_section_header_type=recently_seen&multi_permalinks=4671432646423716), linked by [Suspilne Kharkiv, Dec. 16, 23:32](https://suspilne.media/kharkiv/1466490-u-likarni-pomer-zitel-zolocivskoi-gromadi-fpv-dron/).  
Corroboration: [Status Quo, Dec. 17, 00:57](https://www.sq.com.ua/ukr/novini/17.12.2026/rosiyani-fpv-dronom-vbili-colovika-koli-toi-zavantazuvav-korm-dlya-tvarin); [First Free, Dec. 16](https://1svobodnyi.kh.ua/mehanizator-iz-pysarivky-mykola-ryabuha-pomer-pislya-udaru-rosijskogo-drona/).

The local council statement says the FPV drone struck machinery during animal-feed loading. Suspilne quotes the council and links to its post. Status Quo and First Free independently report the death and the Dec. 15 attack.

## Location and dates

The sources identify the victim as a resident and agricultural machinery operator from Zolochiv community. He worked at SK Pysarivka and was born in Pysarivka, but they do not establish that the attack itself occurred in Pysarivka. The record therefore uses **Zolochiv community, Bohodukhiv district, Kharkiv region** rather than inferring an exact village.

- Incident date: Dec. 15, 2026.
- Date of death: Dec. 16, 2026.
- Reconciliation date: Dec. 17, 2026.

This is a missed fatality backfill, not an injury entry. No injury figure is added.

## Decision

Add one civilian fatality to a Dec. 15 incident-level record. Record the death in hospital on Dec. 16 in the description. Preserve the location at community level. Do not infer Pysarivka as the attack site from the victim's workplace or birthplace.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Public civilian minimum | ≥589 | ≥590 |
| Incident records | 271 | 272 |
| Documented deaths | 639 | 640 |
| Source records | 824 | 828 |
| Revision records | 353 | 354 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum remains a provisional project minimum, not a complete national count. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing people.

## Files updated

- `fatality-ledger/incidents.json` — one Zolochiv record, four source records and one revision.
- `fatality-ledger/incident-ledger.csv` — regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md` — Dec. 15 and overall totals refreshed.
- `articles/critical-infrastructure-damage.html` — missed-fatality backfill under Dec. 15; current dashboard/footer totals refreshed.
- `method/index.html` — date and location rationale plus current totals.
- `articles/changes.html` — correction summary and dated audit note.
- `fatality-ledger/README.md` and `fatality-ledger/RESUME-HERE.md` — current inventory and handover.
- `.github/workflows/pages.yml` — built-output verification now checks the ≥590 minimum and current totals.

## Validation required

```bash
python scripts/validate_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 272 records, 640 deaths, 828 sources and 354 revisions. Inspect the Dec. 15 backfill, the Dec. 16 entries, the ≥590 dashboard, the Method totals and the live Pages deployment. No unrelated historical incident or prior entry is to be removed.
