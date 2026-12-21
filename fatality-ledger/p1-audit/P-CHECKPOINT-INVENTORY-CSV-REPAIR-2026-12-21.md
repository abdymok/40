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
