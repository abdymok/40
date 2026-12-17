# Kyiv city air-alert source snapshots

This archive preserves publicly accessible Kyiv city data published by the Department of Municipal Security through the Kyiv Data Portal.

## Sources

- **airAlert.json** — public downloadable chronological alert dataset. Dataset page: https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi ; resource ID: `5e4fb8a8-f0c8-4a12-885f-192d1f0dba75`.
- **airAlertHistory** — public JSON history download exposed by the same portal; resource ID: `cbf3758e-031c-42b0-a477-e731cd79b261`. The collector first reads the portal's public CKAN catalogue pointer, then downloads the actual `data/download` resource. This is distinct from the separately documented Kyiv Digital Open API endpoints that require registration or a token for certain functions.

The city-data requests are unauthenticated HTTPS GETs. They use no API key, access token, registration, webhook or private credential. The GitHub Actions workflow uses GitHub's automatically issued, short-lived, repository-scoped `GITHUB_TOKEN` solely to commit the downloaded snapshots (`contents: write`); that token is not sent to the city endpoint and no user-supplied or third-party secret is stored. If either public endpoint stops working without credentials, the run fails visibly and does not fall back to a third-party tracker.

## First verified retrieval — Dec. 17, 2026

The first retrievals on Dec. 17 were collector tests. `2026/12/20261217T100014Z/` preserves the CKAN catalogue pointer only; `2026/12/20261217T100139Z/` preserves the actual history JSON but predates the record-count metadata fix. The first complete, validated snapshot is `2026/12/20261217T100317Z/` on the `kyiv-city-alert-snapshots` branch.

- `airAlert.json`: 3,027 interval records. The portal describes the dataset period as ending Dec. 14, but the last record in the downloaded JSON ends **Dec. 12, 2026, 11:35:51**. The file's HTTP Last-Modified header is Dec. 14, 06:00:01 UTC.
- `airAlertHistory.json`: 6,125 state-change items, from **Feb. 25, 2022, 07:19:07** through **Dec. 17, 2026, 04:13:57** in the timestamp strings supplied by the source. The state field contains 3,083 `1` (alert-start/state-on) and 3,042 `0` (clear/state-off) events.
- The history feed contains consecutive same-state records (47 start-to-start and six clear-to-clear transitions when sorted by source timestamp). It must therefore be treated as a state-change log, not as a ready-made interval list. Do not equate its raw event count with the number of alerts or derive durations without reconciling those transitions.
- The static interval dataset begins Feb. 28, 2022, whereas the history feed reaches back to Feb. 25. The coverage difference must remain explicit.

## Preservation

Each run stores exact raw response bytes, retrieval timestamps in UTC and Kyiv time, request URL, available HTTP metadata, record counts, date coverage and SHA-256 checksum sidecars. The history catalogue response is retained separately from the actual history JSON. A manifest records the retrieval.

The workflow runs daily at 04:15 UTC and can also be run manually. Daily snapshots preserve the source as observed; they do not imply that the city publishes a complete or corrected record on every run.

## Historical continuity

The older alerts.in.ua archive is retained separately, unchanged, as historical evidence. Do not merge, delete or relabel those records. New city-source snapshots form a separately attributable stream. Do not replace the existing reconciled dashboard series until the city feeds have been independently parsed, compared with the historical ledger and reconciled interval by interval.
