"""Decision 158 structured-JSON digest profile helpers."""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Iterable

import rfc8785

PROFILE_ID = "RFC8785-JCS-SHA256-v1"
MAX_SAFE_INTEGER = 9_007_199_254_740_991

_DIGEST_FIELDS = {
    "issue_event": ("event_hash", "event_hash_profile"),
    "vocabulary_release_manifest": ("content_hash", "content_hash_profile"),
    "validation_run_report": ("result_digest", "result_digest_profile"),
}


class DigestProfileError(ValueError):
    """Input cannot be processed under the approved P1 v2 digest profile."""


def _reject_duplicate_members(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DigestProfileError(f"Duplicate JSON object member: {key!r}")
        result[key] = value
    return result


def _reject_non_json_constant(value: str) -> None:
    raise DigestProfileError(f"Non-JSON numeric constant is forbidden: {value}")


def strict_json_loads(raw: bytes | str) -> Any:
    """Parse UTF-8 JSON while rejecting duplicate keys and NaN/Infinity."""
    try:
        source = raw.decode("utf-8", errors="strict") if isinstance(raw, bytes) else raw
        return json.loads(
            source,
            object_pairs_hook=_reject_duplicate_members,
            parse_constant=_reject_non_json_constant,
        )
    except DigestProfileError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
        raise DigestProfileError(f"Strict JSON parsing failed: {exc}") from exc


def canonical_json_bytes(value: Any) -> bytes:
    """Return RFC 8785 canonical UTF-8 bytes; no Unicode normalization is applied."""
    try:
        return rfc8785.dumps(value)
    except Exception as exc:
        raise DigestProfileError(f"RFC 8785 canonicalization failed: {exc}") from exc


def _pointer_tokens(pointer: str) -> list[str]:
    if not isinstance(pointer, str) or not pointer.startswith("/"):
        raise DigestProfileError(f"Expected a non-root JSON Pointer, got {pointer!r}")
    tokens = []
    for raw_token in pointer[1:].split("/"):
        token = ""
        index = 0
        while index < len(raw_token):
            char = raw_token[index]
            if char != "~":
                token += char
                index += 1
                continue
            if index + 1 >= len(raw_token) or raw_token[index + 1] not in "01":
                raise DigestProfileError(f"Invalid JSON Pointer escape in {pointer!r}")
            token += "/" if raw_token[index + 1] == "1" else "~"
            index += 2
        tokens.append(token)
    return tokens


def _resolve_pointer(value: Any, pointer: str) -> Any:
    current = value
    for token in _pointer_tokens(pointer):
        if isinstance(current, dict):
            if token not in current:
                raise DigestProfileError(f"Integer-semantic path does not exist: {pointer}")
            current = current[token]
        elif isinstance(current, list):
            if not token.isdigit() or (len(token) > 1 and token.startswith("0")):
                raise DigestProfileError(f"Invalid array index in JSON Pointer: {pointer}")
            index = int(token)
            if index >= len(current):
                raise DigestProfileError(f"Array index is out of range: {pointer}")
            current = current[index]
        else:
            raise DigestProfileError(f"JSON Pointer traverses a scalar: {pointer}")
    return current


def assert_safe_integer_paths(value: Any, paths: Iterable[str]) -> None:
    """Reject unsafe integer-semantic values at schema-declared JSON Pointers."""
    for pointer in paths:
        number = _resolve_pointer(value, pointer)
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise DigestProfileError(f"Integer-semantic field is not numeric: {pointer}")
        if isinstance(number, float) and not math.isfinite(number):
            raise DigestProfileError(f"Integer-semantic field is not finite: {pointer}")
        if isinstance(number, float) and not number.is_integer():
            raise DigestProfileError(f"Integer-semantic field is not an integer: {pointer}")
        if abs(number) > MAX_SAFE_INTEGER:
            raise DigestProfileError(
                f"Integer-semantic value exceeds the interoperable safe-integer range: {pointer}"
            )


def domain_prefix(record_type: str) -> bytes:
    if record_type not in _DIGEST_FIELDS:
        raise DigestProfileError(f"Unsupported digest record domain: {record_type!r}")
    return f"P1V2:{record_type}:{PROFILE_ID}:\n".encode("utf-8")


def digest_canonical_bytes(record_type: str, canonical_bytes: bytes) -> str:
    """Hash canonical bytes with the exact Decision 158 domain separator."""
    if not isinstance(canonical_bytes, bytes):
        raise DigestProfileError("Canonical preimage must be bytes")
    return hashlib.sha256(domain_prefix(record_type) + canonical_bytes).hexdigest()


def compute_record_digest(
    record: dict[str, Any],
    integer_semantic_paths: Iterable[str] = (),
) -> str:
    """Compute a record digest, excluding only that record type's own digest field."""
    if not isinstance(record, dict):
        raise DigestProfileError("Digest input must be a JSON object")
    record_type = record.get("record_type")
    if record_type not in _DIGEST_FIELDS:
        raise DigestProfileError(f"Unsupported digest record type: {record_type!r}")
    digest_field, profile_field = _DIGEST_FIELDS[record_type]
    if profile_field not in record or record[profile_field] != PROFILE_ID:
        raise DigestProfileError(f"{profile_field} must equal {PROFILE_ID}")
    if digest_field not in record:
        raise DigestProfileError(f"Record is missing its digest property {digest_field!r}")
    payload = dict(record)
    payload.pop(digest_field)
    assert_safe_integer_paths(payload, integer_semantic_paths)
    return digest_canonical_bytes(record_type, canonical_json_bytes(payload))


def verify_record_digest(
    record: dict[str, Any],
    integer_semantic_paths: Iterable[str] = (),
) -> bool:
    digest_field, _ = _DIGEST_FIELDS.get(record.get("record_type"), (None, None))
    if digest_field is None:
        raise DigestProfileError(f"Unsupported digest record type: {record.get('record_type')!r}")
    supplied = record.get(digest_field)
    if not isinstance(supplied, str) or len(supplied) != 64:
        return False
    return supplied == compute_record_digest(record, integer_semantic_paths)


def source_bytes_sha256(raw: bytes) -> str:
    """Hash exact source bytes; this is deliberately not JCS canonicalization."""
    if not isinstance(raw, bytes):
        raise DigestProfileError("Source-byte digest input must be bytes")
    return hashlib.sha256(raw).hexdigest()
