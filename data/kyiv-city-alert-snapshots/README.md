# Kyiv city air-alert source snapshots

This archive preserves publicly accessible Kyiv city data published by the Department of Municipal Security through the Kyiv Data Portal.

## Sources

- **airAlert.json** — public downloadable chronological alert dataset. Dataset page: https://data.kyivcity.gov.ua/dataset/statystyka-povitrianykh-tryvoh-u-misti-kyievi ; resource ID: `5e4fb8a8-f0c8-4a12-885f-192d1f0dba75`.
- **airAlertHistory** — public CKAN datastore resource exposed by the same portal; resource ID: `cbf3758e-031c-42b0-a477-e731cd79b261`. This is distinct from the separately documented authenticated Kyiv Digital API endpoints.

The collector makes unauthenticated HTTPS GET requests only. It uses no API key, access token, registration, webhook or private credential. If either public endpoint stops working without credentials, the run fails visibly and does not fall back to a third-party tracker.

## Preservation

Each run stores the exact raw response bytes, retrieval timestamps in UTC and Kyiv time, request URL, available HTTP metadata, record/page counts and SHA-256 checksum sidecars. History pagination responses are retained individually. A manifest records the completed retrieval.

The collector is initially manual-only. Do not add a schedule until the first run has been checked for successful retrieval, record completeness, schema and actual coverage. A successful download is not proof that the city dataset is current or complete; compare its latest timestamps and coverage with the existing reconciled series.

## Historical continuity

The older alerts.in.ua archive is retained separately, unchanged, as historical evidence. Do not merge, delete or relabel those records. The new city-source snapshots begin a separately attributable source stream.
