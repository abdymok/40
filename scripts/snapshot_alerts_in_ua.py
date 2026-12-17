#!/usr/bin/env python3
"""Preserve the rolling alerts.in.ua Kyiv history response without storing the API token."""
from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data" / "alerts-in-ua-snapshots"
ENDPOINT = "https://api.alerts.in.ua/v1/regions/31/alerts/month_ago.json"
DOCS = "https://devs.alerts.in.ua/firewalls"
TOKEN_ENV = "ALERTS_IN_UA_TOKEN"


def main() -> int:
    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token:
        print(f"Missing {TOKEN_ENV}. Add it as a repository Actions secret; never commit or paste the token.", file=sys.stderr)
        return 2

    request = urllib.request.Request(
        ENDPOINT,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "User-Agent": "ukraine-at-war-source-snapshot/1.0",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read()
            status = response.status
            etag = response.headers.get("ETag")
            last_modified = response.headers.get("Last-Modified")
    except Exception as exc:
        print(f"alerts.in.ua history request failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"alerts.in.ua returned invalid JSON: {exc}", file=sys.stderr)
        return 1
    alerts = payload.get("alerts") if isinstance(payload, dict) else None
    if not isinstance(alerts, list):
        print("Unexpected response: expected an object containing an alerts array.", file=sys.stderr)
        return 1

    # The request is scoped to Kyiv City UID 31. If the response supplies a
    # location UID, verify it rather than silently accepting another region.
    unexpected = [
        item.get("location_uid")
        for item in alerts
        if isinstance(item, dict)
        and item.get("location_uid") not in (None, 31, "31")
    ]
    if unexpected:
        print(f"Unexpected location_uid values in Kyiv response: {sorted(set(map(str, unexpected)))}", file=sys.stderr)
        return 1

    now = datetime.now(timezone.utc)
    now_kyiv = now.astimezone(ZoneInfo("Europe/Kyiv"))
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    folder = ARCHIVE / now.strftime("%Y") / now.strftime("%m")
    folder.mkdir(parents=True, exist_ok=True)

    stem = f"kyiv-month_ago-{stamp}"
    raw_path = folder / f"{stem}.json"
    meta_path = folder / f"{stem}.meta.json"
    digest = hashlib.sha256(raw).hexdigest()

    # Preserve the original response bytes exactly; metadata is a separate file.
    raw_path.write_bytes(raw)
    metadata = {
        "retrieved_at_utc": now.isoformat().replace("+00:00", "Z"),
        "retrieved_at_kyiv": now_kyiv.isoformat(),
        "endpoint": ENDPOINT,
        "location": "Kyiv City",
        "location_uid": 31,
        "period": "month_ago",
        "http_status": status,
        "etag": etag,
        "last_modified": last_modified,
        "alert_record_count": len(alerts),
        "response_sha256": digest,
        "api_documentation": DOCS,
        "token_stored": False,
    }
    meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Saved {len(alerts)} Kyiv alert records.")
    print(f"Snapshot: {raw_path.relative_to(ROOT)}")
    print(f"SHA-256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
