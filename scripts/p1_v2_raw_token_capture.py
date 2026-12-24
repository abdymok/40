#!/usr/bin/env python3
"""Presence-aware extraction and hashing of exact JSON value tokens.

This helper is read-only. It hashes the exact UTF-8 token bytes from a supplied
source snapshot; parsed values are supplementary and never replace raw-token
provenance. It does not verify repository commit/blob pins or create v2 records.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any


class RawTokenCaptureError(ValueError):
    """The source JSON or requested JSON Pointer cannot be processed safely."""


def _pointer_tokens(pointer: str) -> list[str]:
    if not isinstance(pointer, str) or not pointer.startswith("/") or pointer == "/":
        raise RawTokenCaptureError("a non-root absolute JSON Pointer is required")
    tokens: list[str] = []
    for raw in pointer[1:].split("/"):
        token = ""
        i = 0
        while i < len(raw):
            if raw[i] != "~":
                token += raw[i]
                i += 1
                continue
            if i + 1 >= len(raw) or raw[i + 1] not in "01":
                raise RawTokenCaptureError(f"invalid JSON Pointer escape in {pointer!r}")
            token += "/" if raw[i + 1] == "1" else "~"
            i += 2
        tokens.append(token)
    return tokens


def _parse_with_spans(text: str) -> tuple[Any, dict[str, tuple[Any, bytes]]]:
    def reject_constant(value: str):
        raise RawTokenCaptureError(f"non-JSON numeric constant is forbidden: {value}")

    decoder = json.JSONDecoder(parse_constant=reject_constant)
    spans: dict[str, tuple[Any, bytes]] = {}

    def whitespace(pos: int) -> int:
        while pos < len(text) and text[pos] in " \t\r\n":
            pos += 1
        return pos

    def child_pointer(parent: str, token: str) -> str:
        escaped = token.replace("~", "~0").replace("/", "~1")
        return parent + "/" + escaped

    def parse_value(pos: int, pointer: str) -> tuple[Any, int]:
        pos = whitespace(pos)
        if pos >= len(text):
            raise RawTokenCaptureError("unexpected end of JSON input")
        start = pos
        char = text[pos]

        if char == "{":
            result: dict[str, Any] = {}
            pos = whitespace(pos + 1)
            if pos < len(text) and text[pos] == "}":
                end = pos + 1
                spans[pointer] = (result, text[start:end].encode("utf-8"))
                return result, end
            while True:
                pos = whitespace(pos)
                try:
                    key, key_end = decoder.raw_decode(text, pos)
                except json.JSONDecodeError as exc:
                    raise RawTokenCaptureError(f"invalid object key at character {pos}: {exc}") from exc
                if not isinstance(key, str):
                    raise RawTokenCaptureError("JSON object member name must be a string")
                if key in result:
                    raise RawTokenCaptureError(f"duplicate JSON object member: {key!r}")
                pos = whitespace(key_end)
                if pos >= len(text) or text[pos] != ":":
                    raise RawTokenCaptureError("missing colon after JSON object member")
                value, pos = parse_value(pos + 1, child_pointer(pointer, key))
                result[key] = value
                pos = whitespace(pos)
                if pos < len(text) and text[pos] == ",":
                    pos += 1
                    continue
                if pos < len(text) and text[pos] == "}":
                    end = pos + 1
                    spans[pointer] = (result, text[start:end].encode("utf-8"))
                    return result, end
                raise RawTokenCaptureError("expected comma or closing brace in JSON object")

        if char == "[":
            result_list: list[Any] = []
            pos = whitespace(pos + 1)
            if pos < len(text) and text[pos] == "]":
                end = pos + 1
                spans[pointer] = (result_list, text[start:end].encode("utf-8"))
                return result_list, end
            index = 0
            while True:
                value, pos = parse_value(pos, child_pointer(pointer, str(index)))
                result_list.append(value)
                index += 1
                pos = whitespace(pos)
                if pos < len(text) and text[pos] == ",":
                    pos += 1
                    continue
                if pos < len(text) and text[pos] == "]":
                    end = pos + 1
                    spans[pointer] = (result_list, text[start:end].encode("utf-8"))
                    return result_list, end
                raise RawTokenCaptureError("expected comma or closing bracket in JSON array")

        try:
            value, end = decoder.raw_decode(text, pos)
        except json.JSONDecodeError as exc:
            raise RawTokenCaptureError(f"invalid JSON value at character {pos}: {exc}") from exc
        spans[pointer] = (value, text[start:end].encode("utf-8"))
        return value, end

    value, end = parse_value(0, "")
    if whitespace(end) != len(text):
        raise RawTokenCaptureError("trailing non-whitespace content after JSON value")
    return value, spans


def _capture_from_parsed(
    root: Any,
    spans: dict[str, tuple[Any, bytes]],
    pointer: str,
    *,
    source_commit: str,
    source_file_path: str,
    source_record_id: str,
) -> dict[str, Any]:
    tokens = _pointer_tokens(pointer)
    current = root
    present = True
    for token in tokens:
        if isinstance(current, dict):
            if token not in current:
                present = False
                break
            current = current[token]
        elif isinstance(current, list):
            if not token.isdigit() or (len(token) > 1 and token.startswith("0")):
                raise RawTokenCaptureError(f"invalid array index in JSON Pointer: {pointer!r}")
            index = int(token)
            if index >= len(current):
                present = False
                break
            current = current[index]
        else:
            present = False
            break

    base = {
        "source_commit": source_commit,
        "source_file_path": source_file_path,
        "source_record_id": source_record_id,
        "source_field_path": pointer,
    }
    if not present:
        return {**base, "presence_state": "absent", "raw_token_sha256": None}
    if pointer not in spans:
        raise RawTokenCaptureError(f"exact raw token span was not captured for {pointer!r}")
    parsed_value, token_bytes = spans[pointer]
    digest = hashlib.sha256(token_bytes).hexdigest()
    if parsed_value is None:
        return {
            **base, "presence_state": "explicit_null",
            "parsed_value": None, "raw_token_sha256": digest,
        }
    return {
        **base, "presence_state": "present",
        "parsed_value": parsed_value, "raw_token_sha256": digest,
    }


def capture_json_pointers(
    raw_source_bytes: bytes,
    requests: list[dict[str, str]],
    *,
    source_commit: str,
    source_file_path: str,
) -> list[dict[str, Any]]:
    """Capture many pointers from one exact source snapshot with one parse."""
    if not isinstance(raw_source_bytes, bytes):
        raise RawTokenCaptureError("source snapshot must be supplied as exact bytes")
    for label, value in (("source_commit", source_commit), ("source_file_path", source_file_path)):
        if not isinstance(value, str) or not value.strip():
            raise RawTokenCaptureError(f"{label} must be a non-empty string")
    try:
        text = raw_source_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise RawTokenCaptureError(f"source snapshot is not valid UTF-8: {exc}") from exc
    root, spans = _parse_with_spans(text)

    results = []
    for i, request in enumerate(requests):
        if not isinstance(request, dict):
            raise RawTokenCaptureError(f"request {i} must be an object")
        pointer = request.get("pointer")
        source_record_id = request.get("source_record_id")
        if not isinstance(source_record_id, str) or not source_record_id.strip():
            raise RawTokenCaptureError(f"request {i} source_record_id must be a non-empty string")
        _pointer_tokens(pointer)
        results.append(_capture_from_parsed(
            root, spans, pointer,
            source_commit=source_commit,
            source_file_path=source_file_path,
            source_record_id=source_record_id,
        ))
    return results


def capture_json_pointer(
    raw_source_bytes: bytes,
    pointer: str,
    *,
    source_commit: str,
    source_file_path: str,
    source_record_id: str,
) -> dict[str, Any]:
    """Capture one source field while preserving present/null/absent distinctions."""
    return capture_json_pointers(
        raw_source_bytes,
        [{"pointer": pointer, "source_record_id": source_record_id}],
        source_commit=source_commit,
        source_file_path=source_file_path,
    )[0]
