#!/usr/bin/env python3
"""Preserve public Kyiv city air-alert JSON datasets without credentials."""
from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data" / "kyiv-city-alert-snapshots"
USER_AGENT = "ukraine-at-war-kyiv-city-open-data-archive/1.0"
AIR_ALERT_URL = (
    "https://data.kyivcity.gov.ua/dataset/"
    "bb0f27d3-00e2-414a-9d6e-a8b6633f8a2a/resource/"
    "5e4fb8a8-f0c8-4a12-885f-192d1f0dba75/download/airalerts.json"
)
HISTORY_RESOURCE_ID = "cbf3758e-031c-42b0-a477-e731cd79b261"
HISTORY_API = "https://data.kyivcity.gov.ua/api/action/datastore_search"
PAGE_SIZE = 1000
MAX_PAGES = 100


def request_bytes(url: str) -> tuple[bytes, dict[str, str]]:
    request = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": USER_AGENT},
        method="GET",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
        return raw, {
            "http_status": str(response.status),
            "content_type": response.headers.get("Content-Type", ""),
            "etag": response.headers.get("ETag", ""),
            "last_modified": response.headers.get("Last-Modified", ""),
        }


def save_snapshot(folder: Path, name: str, raw: bytes, metadata: dict) -> None:
    (folder / name).write_bytes(raw)
    metadata = {
        **metadata,
        "response_bytes": len(raw),
        "response_sha256": hashlib.sha256(raw).hexdigest(),
    }
    (folder / (name + ".meta.json")).write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    now = datetime.now(timezone.utc)
    kyiv = now.astimezone(ZoneInfo("Europe/Kyiv"))
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    folder = ARCHIVE / now.strftime("%Y") / now.strftime("%m") / stamp
    folder.mkdir(parents=True, exist_ok=False)

    common = {
        "retrieved_at_utc": now.isoformat().replace("+00:00", "Z"),
        "retrieved_at_kyiv": kyiv.isoformat(),
        "publisher": "Kyiv City Department of Municipal Security",
        "authentication": "none",
        "credential_used": False,
    }

    # Preserve the published weekly chronological dataset byte-for-byte.
    raw, headers = request_bytes(AIR_ALERT_URL)
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"airAlert download was not valid JSON: {exc}") from exc
    if not isinstance(payload, (list, dict)):
        raise RuntimeError("airAlert JSON has an unexpected top-level type.")
    if isinstance(payload, list):
        air_alert_count = len(payload)
        starts = sorted(str(x.get("dateTimeStart", "")) for x in payload if isinstance(x, dict))
        ends = sorted(str(x.get("dateTimeEnd", "")) for x in payload if isinstance(x, dict))
    else:
        records = payload.get("items") or payload.get("alerts") or payload.get("data") or []
        air_alert_count = len(records) if isinstance(records, list) else None
        starts = sorted(str(x.get("dateTimeStart", "")) for x in records if isinstance(x, dict))
        ends = sorted(str(x.get("dateTimeEnd", "")) for x in records if isinstance(x, dict))
    if not air_alert_count:
        raise RuntimeError("airAlert JSON contains no alert records.")
    save_snapshot(
        folder,
        "airAlert.json",
        raw,
        {
            **common,
            "source_url": AIR_ALERT_URL,
            "dataset": "airAlert",
            "record_count": air_alert_count,
            "earliest_start": starts[0] if starts else None,
            "latest_start": starts[-1] if starts else None,
            "latest_end": ends[-1] if ends else None,
            **headers,
        },
    )
    print(f"Saved airAlert.json ({air_alert_count} records, {len(raw)} bytes).")

    # The CKAN datastore row is a catalogue pointer, not the alert history itself.
    query = urllib.parse.urlencode({"resource_id": HISTORY_RESOURCE_ID, "limit": 1000, "offset": 0})
    catalog_url = f"{HISTORY_API}?{query}"
    catalog_raw, catalog_headers = request_bytes(catalog_url)
    try:
        catalog = json.loads(catalog_raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"airAlertHistory catalogue was not valid JSON: {exc}") from exc
    if not isinstance(catalog, dict) or catalog.get("success") is not True:
        raise RuntimeError("airAlertHistory public catalogue request failed.")
    result = catalog.get("result")
    records = result.get("records") if isinstance(result, dict) else None
    if not isinstance(records, list) or len(records) != 1:
        raise RuntimeError("Unexpected airAlertHistory catalogue schema; expected one resource pointer.")
    pointer = records[0]
    if pointer.get("resource_name") != "airAlertHistory" or not pointer.get("resource_url"):
        raise RuntimeError("airAlertHistory catalogue did not provide its public resource download URL.")
    save_snapshot(
        folder,
        "airAlertHistory-catalog.json",
        catalog_raw,
        {
            **common,
            "source_url": catalog_url,
            "dataset": "airAlertHistory-catalogue",
            "resource_id": HISTORY_RESOURCE_ID,
            **catalog_headers,
        },
    )

    history_url = pointer["resource_url"]
    history_raw, history_headers = request_bytes(history_url)
    try:
        history_payload = json.loads(history_raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"airAlertHistory download was not valid JSON: {exc}") from exc
    if not isinstance(history_payload, (list, dict)):
        raise RuntimeError("airAlertHistory download has an unexpected top-level type.")
    if isinstance(history_payload, dict) and history_payload.get("resource_name") == "airAlertHistory":
        raise RuntimeError("airAlertHistory download returned only a catalogue pointer, not event data.")
    if isinstance(history_payload, dict) and history_payload.get("success") is False:
        raise RuntimeError("airAlertHistory download returned an API error.")
    if isinstance(history_payload, list):
        history_record_count = len(history_payload)
    else:
        history_record_count = None
        for key in ("items", "history", "alerts", "events", "data", "records"):
            value = history_payload.get(key)
            if isinstance(value, list):
                history_record_count = len(value)
                break
    if history_record_count == 0:
        raise RuntimeError("airAlertHistory download returned an empty event list.")
    history_items = history_payload.get("items") if isinstance(history_payload, dict) else history_payload
    state_counts = {}
    history_times = []
    if isinstance(history_items, list):
        for item in history_items:
            if isinstance(item, dict):
                state = str(item.get("state"))
                state_counts[state] = state_counts.get(state, 0) + 1
                if item.get("created_at"):
                    history_times.append(str(item["created_at"]))
    history_times.sort()
    save_snapshot(
        folder,
        "airAlertHistory.json",
        history_raw,
        {
            **common,
            "source_url": history_url,
            "dataset": "airAlertHistory",
            "resource_id": HISTORY_RESOURCE_ID,
            "record_count": history_record_count,
            "state_counts": state_counts,
            "earliest_event_at": history_times[0] if history_times else None,
            "latest_event_at": history_times[-1] if history_times else None,
            **history_headers,
        },
    )
    print(f"Saved airAlertHistory response ({len(history_raw)} bytes; event count {history_record_count}).")

    summary = {
        **common,
        "snapshot_id": stamp,
        "airAlert_source_url": AIR_ALERT_URL,
        "airAlertHistory_resource_id": HISTORY_RESOURCE_ID,
        "airAlertHistory_source_api": HISTORY_API,
        "airAlertHistory_resource_url": history_url,
        "airAlert_record_count": air_alert_count,
        "airAlert_latest_start": starts[-1] if starts else None,
        "airAlert_latest_end": ends[-1] if ends else None,
        "airAlertHistory_record_count": history_record_count,
        "airAlertHistory_state_counts": state_counts,
        "airAlertHistory_earliest_event": history_times[0] if history_times else None,
        "airAlertHistory_latest_event": history_times[-1] if history_times else None,
        "raw_responses_preserved": True,
        "sha256_sidecars": True,
    }
    (folder / "snapshot-manifest.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Complete: {folder.relative_to(ROOT)}; airAlertHistory event count: {history_record_count}.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (urllib.error.URLError, TimeoutError, RuntimeError, OSError) as exc:
        print(f"Kyiv city alert snapshot failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
