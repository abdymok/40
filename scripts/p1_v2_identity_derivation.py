"""Deterministic, design-approved P1 v2 identity derivation helpers.

These helpers define identity strings only. Calling them does not allocate IDs,
write target records, or authorize migration.
"""
from __future__ import annotations

import json
import uuid

SOURCE_NAMESPACE = uuid.UUID("d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc")
REVISION_ANNOTATION_NAMESPACE = uuid.UUID("6c400ff2-2e7d-4883-ada4-d7b78e7b95bb")


def _require_exact_string(value: str, field: str) -> str:
    if not isinstance(value, str) or value == "":
        raise ValueError(f"{field} must be a non-empty exact string")
    # Encode/decode validates UTF-8 without trimming or normalizing.
    value.encode("utf-8", errors="strict")
    return value


def derive_source_id(legacy_source_id: str) -> str:
    """Return src_<UUIDv5> from the exact legacy source_id string."""
    value = _require_exact_string(legacy_source_id, "legacy_source_id")
    return "src_" + str(uuid.uuid5(SOURCE_NAMESPACE, value))


def revision_annotation_name(legacy_incident_id: str, legacy_revision_id: str) -> str:
    """Return the exact compact JSON name bytes decoded as UTF-8 for UUIDv5."""
    incident_id = _require_exact_string(legacy_incident_id, "legacy_incident_id")
    revision_id = _require_exact_string(legacy_revision_id, "legacy_revision_id")
    encoded = json.dumps(
        [incident_id, revision_id],
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8", errors="strict")
    return encoded.decode("utf-8")


def derive_revision_annotation_id(
    legacy_incident_id: str, legacy_revision_id: str
) -> str:
    """Return rann_<UUIDv5> from the exact ordered legacy identity pair."""
    name = revision_annotation_name(legacy_incident_id, legacy_revision_id)
    return "rann_" + str(uuid.uuid5(REVISION_ANNOTATION_NAMESPACE, name))
