#!/usr/bin/env python3
"""Extract exact chronology article blocks and source links for the scoped historical dataset.

This is a lossless source-extraction step, not an incident classifier or canonical migration.
Article slug dates are retained as date candidates; they are not silently promoted to event dates.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

DATE_FROM = "2026-10-01"
DATE_THROUGH = "2026-12-20"
ARCHIVE_SOURCES = (
    ("articles/critical-infrastructure-archive-2026-10.html",
     "articles/critical-infrastructure-archive-index-2026-10.json"),
    ("articles/critical-infrastructure-archive-2026-11.html",
     "articles/critical-infrastructure-archive-index-2026-11.json"),
    ("articles/critical-infrastructure-archive-2026-12.html",
     "articles/critical-infrastructure-archive-index-2026-12.json"),
)
CURRENT_SOURCE = "articles/critical-infrastructure-damage.html"
MONTHS = {
    "jan": "01", "feb": "02", "mar": "03", "apr": "04",
    "may": "05", "jun": "06", "jul": "07", "aug": "08",
    "sep": "09", "oct": "10", "nov": "11", "dec": "12",
}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "param", "source", "track", "wbr"}


class _AttributeParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.attrs: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.attrs = {key.lower(): (value or "") for key, value in attrs}


def _attrs(tag_text: str) -> dict[str, str]:
    parser = _AttributeParser()
    parser.feed(tag_text)
    return parser.attrs


def _clean(parts: list[str]) -> str:
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def _git_blob_sha1(raw: bytes) -> str:
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    return hashlib.sha1(header + raw).hexdigest()


def _day_headings(document: str) -> list[tuple[int, str]]:
    headings: list[tuple[int, str]] = []
    for match in re.finditer(r"<h2\b[^>]*>", document, flags=re.I):
        attrs = _attrs(match.group(0))
        classes = set(attrs.get("class", "").split())
        day_id = attrs.get("id", "")
        if "day-heading" not in classes or not day_id.startswith("day-"):
            continue
        parts = day_id.split("-")
        if len(parts) != 3 or parts[1] not in MONTHS or not parts[2].isdigit():
            continue
        date_value = f"2026-{MONTHS[parts[1]]}-{int(parts[2]):02d}"
        headings.append((match.start(), date_value))
    return headings


def _article_blocks(document: str) -> list[tuple[int, str, dict[str, str]]]:
    output: list[tuple[int, str, dict[str, str]]] = []
    for match in re.finditer(r"<article\b[^>]*>", document, flags=re.I):
        attrs = _attrs(match.group(0))
        if "chronology-entry" not in set(attrs.get("class", "").split()):
            continue
        close = re.search(r"</article\s*>", document[match.end():], flags=re.I)
        if close is None:
            raise ValueError(f"unclosed chronology article at byte offset {match.start()}")
        end = match.end() + close.end()
        output.append((match.start(), document[match.start():end], attrs))
    return output


class _ArticleContentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, set[str]]] = []
        self.title_parts: list[str] = []
        self.location_parts: list[str] = []
        self.evidence_parts: list[str] = []
        self.time_parts: list[str] = []
        self.tracker_parts: list[str] = []
        self.paragraphs: list[dict[str, Any]] = []
        self.current_paragraph: dict[str, Any] | None = None
        self.current_anchor: dict[str, Any] | None = None
        self.links: list[dict[str, str]] = []

    def _classes(self) -> set[str]:
        result: set[str] = set()
        for _, classes in self.stack:
            result.update(classes)
        return result

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key.lower(): (value or "") for key, value in attrs}
        classes = set(values.get("class", "").split())
        self.stack.append((tag, classes))
        if tag == "p":
            self.current_paragraph = {"classes": sorted(classes), "parts": []}
        elif tag == "a":
            self.current_anchor = {
                "href": values.get("href", ""),
                "parts": [],
                "source": "entry-source" in self._classes(),
            }
        elif tag == "br":
            self._append_text(" ")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def _append_text(self, data: str) -> None:
        classes = self._classes()
        tags = {tag for tag, _ in self.stack}
        if "h3" in tags:
            self.title_parts.append(data)
        if "meta-location" in classes:
            self.location_parts.append(data)
        if "evidence-category" in classes:
            self.evidence_parts.append(data)
        if "entry-time" in classes:
            self.time_parts.append(data)
        if "tracker-row" in classes:
            self.tracker_parts.append(data)
        if self.current_paragraph is not None:
            self.current_paragraph["parts"].append(data)
        if self.current_anchor is not None:
            self.current_anchor["parts"].append(data)

    def handle_data(self, data: str) -> None:
        self._append_text(data)

    def handle_entityref(self, name: str) -> None:
        self._append_text(f"&{name};")

    def handle_charref(self, name: str) -> None:
        self._append_text(f"&#{name};")

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self.current_anchor is not None:
            href = str(self.current_anchor["href"])
            if href.startswith(("https://", "http://")):
                self.links.append({
                    "url": href,
                    "text": _clean(self.current_anchor["parts"]),
                    "is_source_attribution": bool(self.current_anchor["source"]),
                })
            self.current_anchor = None
        if tag == "p" and self.current_paragraph is not None:
            classes = self.current_paragraph["classes"]
            text = _clean(self.current_paragraph["parts"])
            if text:
                self.paragraphs.append({"classes": classes, "text": text})
            self.current_paragraph = None
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break


def _parse_article(raw_html: str) -> dict[str, Any]:
    parser = _ArticleContentParser()
    parser.feed(raw_html)
    parser.close()
    body = [
        row["text"] for row in parser.paragraphs
        if not ({"entry-meta", "entry-source"} & set(row["classes"]))
    ]
    source_paragraphs = [
        row["text"] for row in parser.paragraphs
        if "entry-source" in row["classes"]
    ]
    title = _clean(parser.title_parts)
    heading_source = "h3" if title else "tracker_row"
    if not title:
        title = _clean(parser.tracker_parts)
    return {
        "title": title,
        "title_source": heading_source,
        "location": _clean(parser.location_parts) or None,
        "evidence_label": _clean(parser.evidence_parts) or None,
        "displayed_time": _clean(parser.time_parts) or None,
        "body_paragraphs": body,
        "body_text": "\n".join(body),
        "source_attribution_text": source_paragraphs,
        "source_links": [link for link in parser.links if link["is_source_attribution"]],
        "external_links": parser.links,
    }


def extract_dataset(
    repo_root: Path,
    source_commit: str,
    *,
    date_from: str = DATE_FROM,
    date_through: str = DATE_THROUGH,
) -> dict[str, Any]:
    if date_from > date_through:
        raise ValueError("date_from must not be later than date_through")

    source_files: list[dict[str, Any]] = []
    entries: list[dict[str, Any]] = []
    archive_ids: dict[str, set[str]] = {}
    archive_index_count = 0
    unindexed_archive_articles: list[dict[str, str]] = []

    page_specs = [(path, index, "monthly_archive") for path, index in ARCHIVE_SOURCES]
    page_specs.append((CURRENT_SOURCE, None, "current_page"))

    for page_path, index_path, page_role in page_specs:
        raw_bytes = (repo_root / page_path).read_bytes()
        document = raw_bytes.decode("utf-8")
        source_files.append({
            "path": page_path,
            "role": page_role,
            "git_blob_sha1": _git_blob_sha1(raw_bytes),
            "byte_sha256": hashlib.sha256(raw_bytes).hexdigest(),
            "byte_length": len(raw_bytes),
        })
        headings = _day_headings(document)
        page_entries = []
        for offset, raw_html, attrs in _article_blocks(document):
            article_id = attrs.get("id", "")
            if not article_id:
                raise ValueError(f"chronology article without id in {page_path}")
            slug_match = re.search(r"20\d{2}-\d{2}-\d{2}", article_id)
            slug_date = slug_match.group(0) if slug_match else None
            section_date = None
            for heading_offset, heading_date in headings:
                if heading_offset > offset:
                    break
                section_date = heading_date
            parsed = _parse_article(raw_html)
            if not parsed["title"]:
                raise ValueError(f"chronology article {article_id} has no title")
            if not parsed["body_paragraphs"]:
                raise ValueError(f"chronology article {article_id} has no body paragraphs")
            if slug_date is None:
                scope_status = "UNRESOLVED_DATE"
            elif date_from <= slug_date <= date_through:
                scope_status = "IN_SCOPE_DATE_CANDIDATE"
            else:
                scope_status = "OUTSIDE_SCOPE_DATE_CANDIDATE"
            if slug_date and section_date and slug_date != section_date:
                date_relation = "SLUG_DATE_DIFFERS_FROM_SECTION_DATE"
            elif slug_date and section_date:
                date_relation = "SLUG_DATE_MATCHES_SECTION_DATE"
            else:
                date_relation = "DATE_RELATION_UNRESOLVED"
            page_entries.append({
                "chronology_entry_id": article_id,
                "source_commit": source_commit,
                "source_file_path": page_path,
                "source_record_id": article_id,
                "source_anchor": "#" + article_id,
                "slug_date_candidate": slug_date,
                "section_date": section_date,
                "date_relation": date_relation,
                "scope_candidate_status": scope_status,
                "national_scope": attrs.get("data-national-scope", "").lower() == "true",
                "article_classes": attrs.get("class", "").split(),
                "raw_html": raw_html,
                "raw_html_sha256": hashlib.sha256(raw_html.encode("utf-8")).hexdigest(),
                **parsed,
            })
        if index_path:
            index_raw = (repo_root / index_path).read_bytes()
            index_doc = json.loads(index_raw.decode("utf-8"))
            index_rows = [item for items in index_doc.values() for item in items]
            index_by_id = {item["id"]: item for item in index_rows}
            expected_ids = set(index_by_id)
            actual_ids = {item["chronology_entry_id"] for item in page_entries}
            missing = sorted(expected_ids - actual_ids)
            if missing:
                raise ValueError(
                    f"archive index references missing articles in {page_path}: {missing[:10]}"
                )
            extras = sorted(actual_ids - expected_ids)
            for item in page_entries:
                index_item = index_by_id.get(item["chronology_entry_id"])
                item["archive_index_status"] = "INDEXED" if index_item else "ARTICLE_PRESENT_NOT_INDEXED"
                item["archive_index_entry"] = index_item
                if index_item is None:
                    unindexed_archive_articles.append({
                        "source_file_path": page_path,
                        "chronology_entry_id": item["chronology_entry_id"],
                    })
            archive_index_count += len(index_rows)
            source_files.append({
                "path": index_path,
                "role": "monthly_archive_index",
                "git_blob_sha1": _git_blob_sha1(index_raw),
                "byte_sha256": hashlib.sha256(index_raw).hexdigest(),
                "byte_length": len(index_raw),
            })
            archive_ids[page_path] = actual_ids
        entries.extend(page_entries)

    ids = [entry["chronology_entry_id"] for entry in entries]
    if len(ids) != len(set(ids)):
        duplicates = sorted({value for value in ids if ids.count(value) > 1})
        raise ValueError(f"duplicate chronology entry identities: {duplicates[:10]}")

    in_scope = [entry for entry in entries if entry["scope_candidate_status"] == "IN_SCOPE_DATE_CANDIDATE"]
    out_scope = [entry for entry in entries if entry["scope_candidate_status"] == "OUTSIDE_SCOPE_DATE_CANDIDATE"]
    unresolved = [entry for entry in entries if entry["scope_candidate_status"] == "UNRESOLVED_DATE"]
    generated_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    return {
        "dataset_kind": "chronology_source_extraction",
        "dataset_version": "0.1.0",
        "status": "PASS",
        "generation_state": "SOURCE_EXTRACTION_ONLY_NOT_CANONICAL",
        "scope": {
            "date_from": date_from,
            "date_through": date_through,
            "date_basis": "article_id_slug_date_candidate",
            "warning": "Slug date and chronology section date are preserved separately; neither is silently asserted as the event date.",
        },
        "source_commit": source_commit,
        "generated_at": generated_at,
        "source_files": source_files,
        "counts": {
            "total_entries": len(entries),
            "monthly_archive_entries": sum(len(ids) for ids in archive_ids.values()),
            "monthly_archive_index_entries": archive_index_count,
            "archive_articles_not_in_index": len(unindexed_archive_articles),
            "current_page_entries": len(entries) - sum(len(ids) for ids in archive_ids.values()),
            "in_scope_date_candidates": len(in_scope),
            "outside_scope_date_candidates": len(out_scope),
            "unresolved_date_candidates": len(unresolved),
            "entries_with_source_links": sum(bool(entry["source_links"]) for entry in entries),
        },
        "unindexed_archive_articles": unindexed_archive_articles,
        "entries": entries,
        "limitations": [
            "Monthly archive HTML is treated as the article source of record for extraction; its JSON index is an auxiliary navigation index and may omit article entries. Missing index entries are retained and explicitly listed.",
            "This extraction preserves chronology entries and their linked URLs; it does not classify every entry as infrastructure damage.",
            "Article IDs are stable source-entry identities, not canonical incident identities.",
            "A chronology entry may describe multiple incidents or a multi-location summary; no one-to-one incident mapping is inferred.",
            "External source content is not captured by this extraction. Original source URLs and the exact chronology text are preserved.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--date-from", default=DATE_FROM)
    parser.add_argument("--date-through", default=DATE_THROUGH)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = extract_dataset(
        args.repo_root.resolve(),
        args.source_commit,
        date_from=args.date_from,
        date_through=args.date_through,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": result["status"], "counts": result["counts"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
