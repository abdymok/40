#!/usr/bin/env python3
"""Validate the chronology pages before the GitHub Pages build."""

from datetime import datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
import json
import posixpath
import re
from urllib.parse import unquote, urlsplit

PAGES = (
    "articles/critical-infrastructure-damage.html",
    "articles/critical-infrastructure-archive.html",
    "articles/critical-infrastructure-archive-2026-10.html",
    "articles/critical-infrastructure-archive-2026-11.html",
    "articles/critical-infrastructure-archive-2026-12.html",
    "method/index.html",
    "articles/changes.html",
)
ENTRY_PATTERN = re.compile(
    r'<article id="(\d{4}-\d{2}-\d{2})-[^"]+" class="chronology-entry"'
)
PERIOD_PATTERN = re.compile(
    r"(?:September|Sept\.?) 30–([A-Za-z]+)\.?(?:&nbsp;| )(\d{1,2}), (\d{4})"
)
UPDATED_PATTERN = re.compile(
    r'Updated <time datetime="(\d{4}-\d{2}-\d{2})(?:T[^"]+)?"'
)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.entry_dates = []
        self.meta = {}
        self.title_parts = []
        self.jsonld_parts = []
        self.archive_days = []
        self.in_title = False
        self.in_jsonld = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "h2" and "day-heading" in attrs.get("class", "").split():
            self.archive_days.append({
                "id": attrs.get("id"),
                "archive_day": attrs.get("data-archive-day"),
                "archive_count": int(attrs["data-archive-count"]) if attrs.get("data-archive-count", "").isdigit() else 0,
                "archive_index": attrs.get("data-archive-index"),
            })
        if tag == "article":
            classes = attrs.get("class", "").split()
            match = re.match(r"(\d{4}-\d{2}-\d{2})-", attrs.get("id", ""))
            if "chronology-entry" in classes and match:
                self.entry_dates.append(match.group(1))
        if tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            if key and attrs.get("content") is not None:
                self.meta[key.lower()] = attrs["content"]
        if tag == "title":
            self.in_title = True
        if tag == "script" and attrs.get("type", "").lower() == "application/ld+json":
            self.in_jsonld = True
            self.jsonld_parts.append([])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "script" and self.in_jsonld:
            self.in_jsonld = False

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        if self.in_jsonld and self.jsonld_parts:
            self.jsonld_parts[-1].append(data)


def fail(message):
    raise SystemExit(f"Chronology validation failed: {message}")


parsers = {}
for filename in PAGES:
    path = Path(filename)
    if not path.is_file():
        fail(f"required page is missing: {filename}")
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    duplicates = sorted({value for value in parser.ids if parser.ids.count(value) > 1})
    if duplicates:
        fail(f"duplicate IDs in {filename}: {', '.join(duplicates[:10])}")
    parsers[filename] = parser

# Resolve local fragment links when their destination is one of the pages above.
known_ids = {name: set(parser.ids) for name, parser in parsers.items()}
for source, parser in parsers.items():
    for href in parser.links:
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.fragment:
            continue
        raw_path = unquote(parsed.path)
        if raw_path.startswith("/"):
            target = raw_path.lstrip("/")
        elif raw_path:
            target = posixpath.normpath(
                posixpath.join(posixpath.dirname(source), raw_path)
            )
        else:
            target = source
        if target.endswith("/"):
            target += "index.html"
        if target in known_ids and unquote(parsed.fragment) not in known_ids[target]:
            fail(f"broken fragment in {source}: {href}")

main_path = Path(PAGES[0])
main_html = main_path.read_text(encoding="utf-8")
parser = parsers[PAGES[0]]
matched_entries = ENTRY_PATTERN.findall(main_html)
if len(matched_entries) != len(parser.entry_dates):
    fail(
        "pages.yml cutoff matcher sees "
        f"{len(matched_entries)} entries but HTML contains "
        f"{len(parser.entry_dates)} chronology entries; update the workflow matcher"
    )
if not parser.entry_dates:
    fail("no dated chronology entries found")

main_bytes = len(main_html.encode("utf-8"))
# Maintain headroom for urgent updates. Archive older eligible days at the
# warning threshold rather than waiting for the hard publication ceiling.
if main_bytes > 160_000:
    fail(f"main chronology exceeds 160,000-byte hard limit: {main_bytes:,} bytes")
if main_bytes > 145_000:
    print(
        "Chronology size warning: "
        f"{main_bytes:,} bytes (145,000-byte early-warning threshold). "
        "Archive the oldest eligible full day or days before adding more material."
    )

# Validate lazy-loaded archive pointer indexes and their destinations.
index_files = (
    "articles/critical-infrastructure-archive-index-2026-10.json",
    "articles/critical-infrastructure-archive-index-2026-11.json",
    "articles/critical-infrastructure-archive-index-2026-12.json",
)
archive_headings = {item["archive_day"]: item for item in parser.archive_days if item.get("archive_day")}
indexed_pointer_ids = set()
indexed_pointer_count = 0
index_days = set()
for index_filename in index_files:
    index_path = Path(index_filename)
    if not index_path.is_file():
        fail(f"required archive index is missing: {index_filename}")
    try:
        index_data = json.loads(index_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {index_filename}: {exc}")
    if not isinstance(index_data, dict):
        fail(f"archive index must be an object: {index_filename}")
    for archive_day, items in index_data.items():
        index_days.add(archive_day)
        heading = archive_headings.get(archive_day)
        if not heading:
            fail(f"archive index date has no main-page heading: {archive_day}")
        if heading.get("archive_index") != Path(index_filename).name:
            fail(f"wrong index filename on heading {archive_day}")
        if not isinstance(items, list) or not items or len(items) != heading.get("archive_count"):
            fail(f"archive pointer count mismatch for {archive_day}")
        for item in items:
            if not isinstance(item, dict) or not all(item.get(key) for key in ("id", "href", "title_html", "day")):
                fail(f"malformed archive pointer in {index_filename}: {archive_day}")
            pointer_id = item["id"]
            if item["day"] != archive_day or pointer_id in indexed_pointer_ids or pointer_id in known_ids[PAGES[0]]:
                fail(f"duplicate or incorrectly indexed archive pointer ID: {pointer_id}")
            indexed_pointer_ids.add(pointer_id)
            parsed_href = urlsplit(item["href"])
            if parsed_href.scheme or parsed_href.netloc or not parsed_href.fragment:
                fail(f"archive pointer must use a local fragment URL: {item['href']}")
            target_path = posixpath.normpath(posixpath.join("articles", unquote(parsed_href.path)))
            if target_path not in known_ids or unquote(parsed_href.fragment) not in known_ids[target_path]:
                fail(f"archive pointer destination does not resolve: {item['href']}")
            indexed_pointer_count += 1
if index_days != set(archive_headings):
    fail("main-page lazy archive headings and JSON index dates do not match")

latest = max(parser.entry_dates)
entry_date = datetime.strptime(latest, "%Y-%m-%d").date()
periods = PERIOD_PATTERN.findall(main_html)
if len(periods) != 1:
    fail(f"expected one reporting-period subtitle, found {periods}")
period_date = None
for month_format in ("%b %d %Y", "%B %d %Y"):
    try:
        period_date = datetime.strptime(
            f"{periods[0][0]} {periods[0][1]} {periods[0][2]}",
            month_format,
        ).date()
        break
    except ValueError:
        continue
if period_date is None:
    fail(f"invalid reporting-period subtitle date: {periods[0]}")
if period_date < entry_date:
    fail(
        "reporting-period cutoff is earlier than latest chronology entry: "
        f"{period_date} < {entry_date}"
    )

# The page modification date may be later than the reporting cutoff.
# Titles and the reporting-period subtitle must match the explicit cutoff.
jsonld_objects = []
for parts in parser.jsonld_parts:
    try:
        value = json.loads("".join(parts))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON-LD in main chronology: {exc}")
    if isinstance(value, dict):
        jsonld_objects.append(value)

modified_values = [obj.get("dateModified") for obj in jsonld_objects if "dateModified" in obj]
valid_modified_values = []
for value in modified_values:
    try:
        modified_datetime = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, TypeError, ValueError):
        continue
    if modified_datetime.tzinfo is None:
        continue
    if modified_datetime.utcoffset() not in (
        timedelta(hours=2),
        timedelta(hours=3),
    ):
        continue
    if modified_datetime.date() >= period_date:
        valid_modified_values.append(modified_datetime)
if not valid_modified_values:
    fail(
        "JSON-LD dateModified must be an ISO 8601 timestamp with a Kyiv UTC offset "
        f"on or after reporting cutoff {period_date}"
    )

modified_datetime = max(valid_modified_values)
modified_date = modified_datetime.date()
updated_dates = UPDATED_PATTERN.findall(main_html)
if len(updated_dates) != 1 or updated_dates[0] != modified_date.isoformat():
    fail(
        "Updated stamp date must match JSON-LD dateModified: "
        f"found {updated_dates}, expected {modified_date.isoformat()}"
    )

stable_title = "Kyiv infrastructure chronology · ukraine@war"
required_titles = {
    "<title>": " ".join(parser.title_parts).strip(),
    "og:title": parser.meta.get("og:title", ""),
    "twitter:title": parser.meta.get("twitter:title", ""),
}
for label, value in required_titles.items():
    if value != stable_title:
        fail(f"{label} must be the stable title {stable_title!r}")

headlines = [obj.get("headline", "") for obj in jsonld_objects if "headline" in obj]
if not any(headline == stable_title for headline in headlines):
    fail(f"JSON-LD headline must be the stable title {stable_title!r}")

print(
    "Chronology validation passed: "
    f"{sum(len(parser.ids) for parser in parsers.values())} unique page IDs, "
    f"{sum(len(parser.links) for parser in parsers.values())} links inspected, "
    f"{len(parser.entry_dates)} main-page entries, {indexed_pointer_count} lazy archive pointers, latest {latest}, "
    f"{main_bytes:,} main-page bytes."
)
