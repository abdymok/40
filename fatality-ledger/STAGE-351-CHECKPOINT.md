# Stage 351 — regional fatality map layer

Date: 2026-12-08

## Result

Created [fatalities-region-summary-2026-12-08.csv](fatalities-region-summary-2026-12-08.csv) from the broad v1 map register.

- 240 canonical incident records
- 566 map-display deaths
- 21 populated regional units after normalization
- 542 deaths attributed to named settlements
- 18 deaths attributed only to a district or community
- 6 deaths attributed only to a region

The regional summary includes every record with a populated `map_display_deaths` value. It excludes the three canonical unresolved-scope records and ten external discovery supplements whose map counts remain blank in the source register.

## Regional label normalization

Source labels `Kyiv` and `Kyiv City` are normalized to `Kyiv city` in this summary. `Kyiv region` remains separate. Original labels are retained in `source_region_labels`.

## Map interpretation

This is a regional attribution layer, not a record of exact impact locations. Each death is counted once through its incident record. Settlement-, district/community- and region-only attribution are retained as separate columns. The settlement and city layer is deferred.

A first-pass choropleth SVG is available at [fatalities-regional-map-v1-2026-12-08.svg](fatalities-regional-map-v1-2026-12-08.svg). It joins the regional totals to 27 first-level administrative polygons, including Kyiv city. The regional map join reconciles to 566 deaths. This is a working visual draft and still requires visual review of label placement and boundary/name matching before publication. Do not place settlement pins or imply exact strike coordinates from these regional matches.

## Source and reproducibility

Source register: `fatalities-map-register-v1-2026-12-08.csv`.

Boundary reference for the next map-rendering step: OCHA Ukraine / HDX COD-AB, dataset version 05, reviewed 18 December 2025. It provides 27 first-level administrative units, including the autonomous republic and the cities of Kyiv and Sevastopol. The map join must explicitly reconcile the project's English region labels with the boundary dataset's names.

Dataset description: https://data.humdata.org/dataset/cod-ab-ukr

Validation performed:
- regional totals sum to 566
- incident counts sum to 240
- precision subtotals sum to 542 + 18 + 6 = 566
- Kyiv city aliases normalized without merging Kyiv city and Kyiv region
