# alerts.in.ua source snapshots

This directory is populated by the scheduled workflow `.github/workflows/snapshot-alerts-in-ua.yml`.

- API endpoint: `/v1/regions/31/alerts/month_ago.json`
- Location UID 31: Kyiv City
- The endpoint returns the documented rolling `month_ago` history; daily snapshots preserve records before they roll out of that window.
- Each retrieval stores the raw response bytes and a separate metadata file containing UTC/Kyiv retrieval times, response headers, record count and SHA-256.
- The API token is read from the GitHub Actions secret `ALERTS_IN_UA_TOKEN`; it is never written to the repository or printed in logs.
- Snapshots are committed to the `alerts-in-ua-snapshots` branch. Cite a specific file and its commit, not the moving `month_ago` endpoint, when referring to a historical retrieval.

The workflow is deliberately limited to one request per day, below the API's documented two-requests-per-minute limit. It skips with a warning when the secret is not configured. No historic response is fabricated or backfilled by this workflow.
