# P checkpoint inventory CSV repair — 21 December 2026

The five Nov. 27 transitions appended in the Sloviansk P bridge update had been written with a nine-field row against the inventory's eleven-column header. The values and notes were present but shifted two columns left.

This repair restores the canonical column order:

`row_type,date,as_of_date,from_total,to_total,increment,incident_ids,source_status,reconciliation_status,evidence_reference,notes`

Five rows are corrected:
- 427→428 (+1), Odesa region
- 428→430 (+2), Horodnia and Kramatorsk rescuer
- 430→433 (+3), Nov. 22 Sloviansk recoveries
- 433→434 (+1), Izium
- 434→435 (+1), Kryvyi Rih

Structural validation after repair:
- 159 data rows
- 11 fields on every row
- all five Nov. 27 transitions have numeric from/to/increment values in the correct columns
- no quote-only placeholder cells
- no source data or published totals changed

This was an audit-artifact repair only.


## 22 December 2026 — current-main checkpoint extension

The 21 December predecessor inventory is preserved unchanged at 223 rows. A separate migration-audit extension, `P-CHECKPOINT-INVENTORY-2026-12-22.csv`, contains 227 rows: 23 checkpoint anchors, 203 transition rows and one correction row. Four rows were added for P610 and P616 (two checkpoint anchors and two transitions). The corresponding six-row `P-609-616-CROSSWALK-2026-12-22.csv` contains five accepted incident components totaling +7 deaths and one explicit excluded disputed Sloviansk third-death claim. No canonical incident, public page or D/A/P value was changed by creating these audit artifacts.
