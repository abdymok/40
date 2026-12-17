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
    save_snapshot(
        folder,
        "airAlert.json",
        raw,
        {**common, "source_url": AIR_ALERT_URL, "dataset": "airAlert", **headers},
    )
    print(f"Saved airAlert.json ({len(raw)} bytes).")

    # Preserve every public CKAN datastore response page as returned.
    all_records = 0
    expected_total = None
    page = 0
    while page < MAX_PAGES:
        offset = page * PAGE_SIZE
        query = urllib.parse.urlencode({
            "resource_id": HISTORY_RESOURCE_ID,
            "limit": PAGE_SIZE,
            "offset": offset,
        })
        url = f"{HISTORY_API}?{query}"
        page_raw, page_headers = request_bytes(url)
        try:
            page_payload = json.loads(page_raw)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"airAlertHistory page {page} was not valid JSON: {exc}") from exc
        if not isinstance(page_payload, dict) or page_payload.get("success") is not True:
            raise RuntimeError(f"airAlertHistory datastore request failed on page {page}.")
        result = page_payload.get("result")
        records = result.get("records") if isinstance(result, dict) else None
        total = result.get("total") if isinstance(result, dict) else None
        if not isinstance(records, list) or not isinstance(total, int):
            raise RuntimeError(f"Unexpected airAlertHistory response schema on page {page}.")
        if expected_total is None:
            expected_total = total
        elif total != expected_total:
            raise RuntimeError("airAlertHistory total changed during pagination; retry required.")
        if page == 0 and total == 0:
            raise RuntimeError("airAlertHistory returned zero records; refusing an empty snapshot.")
        if len(records) == 0 and offset < total:
            raise RuntimeError(f"airAlertHistory pagination stopped early at offset {offset}.")
        save_snapshot(
            folder,
            f"airAlertHistory-page-{page:03d}.json",
            page_raw,
            {
                **common,
                "source_url": url,
                "dataset": "airAlertHistory",
                "resource_id": HISTORY_RESOURCE_ID,
                "page": page,
                "offset": offset,
                "page_size": PAGE_SIZE,
                "dataset_total": total,
                **page_headers,
            },
        )
        all_records += len(records)
        print(f"Saved airAlertHistory page {page}: {len(records)} records (total {total}).")
        if offset + len(records) >= total:
            break
        page += 1
    else:
        raise RuntimeError(f"airAlertHistory exceeded the {MAX_PAGES}-page safety limit.")

    if expected_total is None or all_records != expected_total:
        raise RuntimeError(
            f"airAlertHistory pagination incomplete: saved {all_records}, expected {expected_total}."
        )

    summary = {
        **common,
        "snapshot_id": stamp,
        "airAlert_source_url": AIR_ALERT_URL,
        "airAlertHistory_resource_id": HISTORY_RESOURCE_ID,
        "airAlertHistory_source_api": HISTORY_API,
        "airAlertHistory_records_saved": all_records,
        "airAlertHistory_pages_saved": page + 1,
        "raw_responses_preserved": True,
        "sha256_sidecars": True,
    }
    (folder / "snapshot-manifest.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Complete: {folder.relative_to(ROOT)}; {all_records} history records.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (urllib.error.URLError, TimeoutError, RuntimeError, OSError) as exc:
        print(f"Kyiv city alert snapshot failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
