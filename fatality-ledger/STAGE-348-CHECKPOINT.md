# Stage 348 — broad v1 map register

Date: 2026-12-08

The broad v1 map register is now exported as [fatalities-map-register-v1-2026-12-08.csv](fatalities-map-register-v1-2026-12-08.csv).

It carries all 253 rows from the flat incident register rather than restricting the map feed to the 216 records with dated public-minimum contributions. It preserves the distinction between final documented deaths and dated public-minimum deaths.

- 240 canonical records have a populated v1 map count, totalling 566 documented deaths.
- Three canonical records with unresolved scope are retained but have a blank map count pending review.
- Ten Oct. 1–4 external discovery supplements are retained but have blank map counts pending chronology integration and scope review.
- Location text is retained in a combined location_label field. Latitude and longitude remain blank. No coordinates or settlement centroids have been invented.
- The map count is the final documented incident toll for eligible canonical records. public_minimum_deaths remains a separate field and must not be substituted for it.
- This is a working v1 register, not a claim that the October reconciliation is complete. Additions and corrections can be made as new incidents are verified.

The register is suitable as the first structured source for map development and geocoding. It is not yet a plotted coordinate feed. The 146 numerical difference between the October working subtotal and OHCHR's October minimum remains a discovery/reconciliation signal, not an allocatable incident count.

