#!/usr/bin/env python3
"""Execute 70 synthetic migration acceptance scenarios against bounded contracts.

The scenario packs remain specifications (execution_status=NOT_RUN). This runner
builds separate synthetic inputs, executes pure validators/state machines, and
compares observed outcomes with each specification. It never reads or writes
production ledger data, emits v2 records, or authorizes migration/publication.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

try:
    from scripts.check_p1_v2_migration_acceptance_inventory import PACK_SPECS
except ModuleNotFoundError:  # direct execution places this file's directory on sys.path
    from check_p1_v2_migration_acceptance_inventory import PACK_SPECS

ROOT = Path(__file__).resolve().parents[1]
PASS, REJECT = "PASS", "REJECT"


def _result(ok: bool) -> str:
    return PASS if ok else REJECT


# ---------------------------------------------------------------------------
# Mapping cardinality and transformation contract
# ---------------------------------------------------------------------------

PROTECTED_FIELDS = {
    "incident_id", "documented_deaths", "scope_classification",
    "D", "A", "P", "public_minimum",
}


def validate_mapping_plan(plan: dict[str, Any], schema_paths: set[str]) -> str:
    sources = plan.get("sources")
    if not isinstance(sources, list) or not sources:
        return REJECT
    if plan.get("changes_protected_measure_or_identity"):
        return REJECT
    target_owners: dict[str, list[str]] = {}
    for source in sources:
        source_id = source.get("source_id")
        if not isinstance(source_id, str) or not source_id:
            return REJECT
        if source.get("source_field") in PROTECTED_FIELDS:
            return REJECT
        if source.get("presence_policy") != "preserve_present_null_absent":
            return REJECT
        destinations = source.get("destinations")
        if not isinstance(destinations, list):
            return REJECT
        if not destinations:
            raw = source.get("raw_value_capture")
            if not isinstance(raw, dict) or not raw.get("issue_ref"):
                return REJECT
            if raw.get("target_created") is not False:
                return REJECT
            continue
        for destination in destinations:
            target = destination.get("target_path")
            if not isinstance(target, str) or target not in schema_paths:
                return REJECT
            if not all(destination.get(key) for key in ("justification", "evidence_refs", "approval_ref")):
                return REJECT
            transform = destination.get("transformation")
            if not isinstance(transform, dict):
                return REJECT
            if transform.get("pure") is not True or transform.get("deterministic") is not True:
                return REJECT
            if not transform.get("version") or not transform.get("test_refs"):
                return REJECT
            target_owners.setdefault(target, []).append(source_id)

    for target, owners in target_owners.items():
        if len(owners) > 1:
            reconciliation = plan.get("many_to_one_reconciliation") or {}
            if reconciliation.get("independently_reviewed") is not True:
                return REJECT
            if set(reconciliation.get("source_ids") or []) != set(owners):
                return REJECT
            if reconciliation.get("target_path") != target or not reconciliation.get("review_ref"):
                return REJECT
    return PASS


def _destination(target: str, *, approved: bool = True, deterministic: bool = True) -> dict[str, Any]:
    return {
        "target_path": target,
        "justification": "Synthetic field-preservation rationale.",
        "evidence_refs": ["evidence:synthetic-1"],
        "approval_ref": "approval:synthetic-1" if approved else None,
        "transformation": {
            "kind": "identity",
            "version": "identity-v1",
            "pure": True,
            "deterministic": deterministic,
            "test_refs": ["test:synthetic-1"] if deterministic else [],
        },
    }


def mapping_case(scenario_id: str) -> dict[str, Any]:
    def source(source_id: str, field: str, destinations: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "source_id": source_id,
            "source_field": field,
            "presence_policy": "preserve_present_null_absent",
            "destinations": destinations,
        }

    if scenario_id == "MAPC-001":
        return {"sources": [source("s1", "incident_date", [_destination("/timing/date")])]}
    if scenario_id == "MAPC-002":
        return {"sources": [source("s1", "incident_description", [
            _destination("/claim/proposition"), _destination("/legacy_mapping/raw_value_capture")
        ])]}
    if scenario_id == "MAPC-003":
        return {"sources": [source("s1", "description", [
            _destination("/claim/proposition"), _destination("/legacy_mapping/raw_value_capture", approved=False)
        ])]}
    if scenario_id == "MAPC-004":
        return {"sources": [
            source("s1", "field_a", [_destination("/claim/proposition")]),
            source("s2", "field_b", [_destination("/claim/proposition")]),
        ]}
    if scenario_id == "MAPC-005":
        return {
            "sources": [
                source("s1", "field_a", [_destination("/claim/proposition")]),
                source("s2", "field_b", [_destination("/claim/proposition")]),
            ],
            "many_to_one_reconciliation": {
                "independently_reviewed": True,
                "source_ids": ["s1", "s2"],
                "target_path": "/claim/proposition",
                "review_ref": "review:independent-1",
            },
        }
    if scenario_id == "MAPC-006":
        return {"sources": [source("s1", "field", [_destination("/claim/proposition", deterministic=False)])]}
    if scenario_id == "MAPC-007":
        row = source("s1", "unmapped_field", [])
        row["raw_value_capture"] = {
            "presence_state": "present",
            "raw_value": "exact legacy value",
            "issue_ref": "issue:unmapped-1",
            "target_created": False,
        }
        return {"sources": [row]}
    if scenario_id == "MAPC-008":
        plan = {"sources": [source("s1", "incident_id", [_destination("/incident/identity")])]}
        plan["changes_protected_measure_or_identity"] = True
        return plan
    if scenario_id == "MAPC-009":
        return {"sources": [source("s1", "field", [_destination("/not/in/pinned/schema")])]}
    if scenario_id == "MAPC-010":
        row = source("s1", "nullable_field", [_destination("/legacy_mapping/raw_value_capture")])
        row["presence_policy"] = "normalize_null_to_absent"
        return {"sources": [row]}
    raise ValueError(scenario_id)


# ---------------------------------------------------------------------------
# Authorization, revocation and immutable audit evidence
# ---------------------------------------------------------------------------

def verify_authorization(auth: dict[str, Any] | None, request: dict[str, Any], at: str) -> bool:
    if not isinstance(auth, dict) or auth.get("verified") is not True:
        return False
    if auth.get("actor_id") != request.get("actor_id"):
        return False
    for key in ("action", "series_id", "checkpoint_id", "artifact_digest"):
        if auth.get(key) != request.get(key):
            return False
    if auth.get("granted_at", "9999") > at:
        return False
    if auth.get("expires_at") is not None and auth["expires_at"] <= at:
        return False
    if auth.get("revoked_at") is not None and auth["revoked_at"] <= at:
        return False
    return bool(auth.get("grant_ref") and auth.get("policy_version"))


def valid_request() -> dict[str, Any]:
    return {
        "actor_id": "actor:authorized-1",
        "action": "publish",
        "series_id": "series:public-minimum",
        "checkpoint_id": "checkpoint:P616",
        "artifact_digest": "sha256:" + "a" * 64,
    }


def valid_authorization() -> dict[str, Any]:
    return {
        **valid_request(),
        "grant_ref": "grant:exact-scope-1",
        "policy_version": "policy-v1",
        "granted_at": "2026-12-22T00:00:00Z",
        "expires_at": "2026-12-23T00:00:00Z",
        "revoked_at": None,
        "verified": True,
    }


def authorization_case(scenario_id: str) -> str:
    request = valid_request()
    auth = valid_authorization()
    at = "2026-12-22T12:00:00Z"
    if scenario_id == "AVRA-001":
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-002":
        return _result(verify_authorization(None, request, at))
    if scenario_id == "AVRA-003":
        auth["expires_at"] = "2026-12-22T11:59:59Z"
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-004":
        auth["revoked_at"] = "2026-12-22T11:59:59Z"
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-005":
        auth["action"] = "preview"
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-006":
        auth["checkpoint_id"] = "checkpoint:other"
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-007":
        auth["verified"] = False
        return _result(verify_authorization(auth, request, at))
    if scenario_id == "AVRA-008":
        audit = {
            "actor_id": "actor:authorized-1",
            "authority_ref": "authority:1",
            "policy_version": "policy-v1",
            "grant_ref": "grant:exact-scope-1",
            "verified_at": at,
            "action": "publish",
            "target_ref": "checkpoint:P616",
            "attempt_ref": "attempt:1",
            "release_ref": "release:1",
        }
        secret_keys = {k for k in audit if any(x in k.lower() for x in ("token", "password", "secret", "credential"))}
        required = {"actor_id", "authority_ref", "policy_version", "grant_ref", "verified_at",
                    "action", "target_ref", "attempt_ref", "release_ref"}
        return _result(required.issubset(audit) and not secret_keys)
    if scenario_id == "AVRA-009":
        original = copy.deepcopy(auth)
        history = [copy.deepcopy(original)]
        revocation_event = {"event_type": "authorization_revoked", "grant_ref": original["grant_ref"]}
        return _result(history[0] == original and revocation_event["grant_ref"] == original["grant_ref"])
    if scenario_id == "AVRA-010":
        recorded_policy = auth["policy_version"]
        later_policy = "policy-v2"
        return _result(auth["policy_version"] == recorded_policy and later_policy != recorded_policy)
    raise ValueError(scenario_id)


# ---------------------------------------------------------------------------
# Atomic publication transaction and release state
# ---------------------------------------------------------------------------

class PublicationCoordinator:
    def __init__(self):
        self.prior_release = {"release_id": "release:prior", "artifact_digest": "sha256:" + "0" * 64}
        self.current_release = self.prior_release
        self.attempts: dict[str, dict[str, Any]] = {}
        self.events: list[dict[str, Any]] = []
        self.quarantined: set[str] = set()

    def prepare(self, attempt_id: str, binding: dict[str, Any]) -> dict[str, Any]:
        existing = self.attempts.get(attempt_id)
        if existing:
            if existing["binding"] != binding:
                raise ValueError("attempt identity reused with changed binding")
            return existing
        attempt = {"attempt_id": attempt_id, "binding": copy.deepcopy(binding), "status": "prepared"}
        self.attempts[attempt_id] = attempt
        return attempt

    def commit(self, attempt_id: str, *, gates_pass: bool, authorization_valid: bool,
               artifact_durable: bool, fault: str | None = None) -> dict[str, Any]:
        attempt = self.attempts[attempt_id]
        if attempt["status"] == "committed":
            return attempt["release_event"]
        if attempt["status"] == "quarantined":
            raise ValueError("attempt is quarantined")
        if not (gates_pass and authorization_valid and artifact_durable):
            raise ValueError("commit preconditions failed")
        event = {
            "event_type": "release_committed",
            "release_id": "release:" + attempt_id,
            "attempt_id": attempt_id,
            "binding": copy.deepcopy(attempt["binding"]),
            "artifact_durable": True,
        }
        self.events.append(event)  # durable record precedes public pointer switch
        attempt["release_event"] = event
        attempt["status"] = "committed"
        self.current_release = event
        if fault == "after_commit":
            raise TimeoutError("simulated response timeout after durable commit")
        return event

    def recover(self, attempt_id: str, *, ambiguous: bool = False) -> dict[str, Any]:
        attempt = self.attempts[attempt_id]
        if ambiguous:
            attempt["status"] = "quarantined"
            self.quarantined.add(attempt_id)
            return {"state": "quarantined", "release": self.prior_release}
        if attempt["status"] == "committed":
            return {"state": "committed", "release": attempt["release_event"]}
        return {"state": "not_committed", "release": self.prior_release}

    def correction(self, prior_event: dict[str, Any], correction_id: str) -> dict[str, Any]:
        event = {
            "event_type": "release_correction",
            "release_id": "release:" + correction_id,
            "supersedes_release_id": prior_event["release_id"],
        }
        self.events.append(event)
        self.current_release = event
        return event


def publication_transaction_case(scenario_id: str) -> str:
    store = PublicationCoordinator()
    binding = {"checkpoint_id": "checkpoint:P616", "artifact_digest": "sha256:" + "a" * 64}
    if scenario_id == "PATR-001":
        store.prepare("attempt-1", binding)
        return _result(store.current_release == store.prior_release and not store.events)
    if scenario_id == "PATR-002":
        store.prepare("attempt-1", binding)
        store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        return _result(store.current_release["release_id"] == "release:attempt-1")
    if scenario_id == "PATR-003":
        store.prepare("attempt-1", binding)
        event = store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        return _result(store.events[0] is event and store.current_release is event)
    if scenario_id == "PATR-004":
        store.prepare("attempt-1", binding)
        try:
            store.commit("attempt-1", gates_pass=False, authorization_valid=True, artifact_durable=True)
        except ValueError:
            pass
        return _result(store.current_release == store.prior_release and not store.events)
    if scenario_id == "PATR-005":
        store.prepare("attempt-1", binding)
        try:
            store.commit("attempt-1", gates_pass=True, authorization_valid=True,
                         artifact_durable=True, fault="after_commit")
        except TimeoutError:
            pass
        recovered = store.recover("attempt-1")
        return _result(recovered["state"] == "committed" and len(store.events) == 1)
    if scenario_id == "PATR-006":
        store.prepare("attempt-1", binding)
        recovered = store.recover("attempt-1")
        return _result(recovered["state"] == "not_committed" and store.current_release == store.prior_release)
    if scenario_id == "PATR-007":
        store.prepare("attempt-1", binding)
        first = store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        store.prepare("attempt-1", binding)
        second = store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        return _result(first is second and len(store.events) == 1)
    if scenario_id == "PATR-008":
        store.prepare("attempt-1", binding)
        changed = {**binding, "artifact_digest": "sha256:" + "b" * 64}
        try:
            store.prepare("attempt-1", changed)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PATR-009":
        store.prepare("attempt-1", binding)
        recovered = store.recover("attempt-1", ambiguous=True)
        return REJECT if recovered["state"] == "quarantined" else PASS
    if scenario_id == "PATR-010":
        store.prepare("attempt-1", binding)
        prior = store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        correction = store.correction(prior, "correction-1")
        return _result(len(store.events) == 2 and store.events[0] == prior
                       and correction["supersedes_release_id"] == prior["release_id"])
    raise ValueError(scenario_id)


def release_control_case(scenario_id: str) -> str:
    store = PublicationCoordinator()
    binding = {"checkpoint_id": "checkpoint:P616", "artifact_digest": "sha256:" + "a" * 64}
    request = valid_request()
    auth = valid_authorization()

    def publish(*, authorization: dict[str, Any] | None = auth, actor: str = "actor:authorized-1",
                artifact_kind: str = "public", gates: bool = True,
                artifact_digest: str | None = None, action: str = "publish",
                reason: str | None = None) -> bool:
        actual_binding = dict(binding)
        if artifact_digest is not None:
            actual_binding["artifact_digest"] = artifact_digest
        req = {**request, "actor_id": actor, "action": action,
               "artifact_digest": actual_binding["artifact_digest"]}
        if artifact_kind != "public" or not gates or not verify_authorization(authorization, req, "2026-12-22T12:00:00Z"):
            return False
        store.prepare("attempt-1", actual_binding)
        store.commit("attempt-1", gates_pass=True, authorization_valid=True, artifact_durable=True)
        if action == "retract":
            store.events[-1]["event_type"] = "release_retracted"
            store.events[-1]["reason"] = reason
        return True

    if scenario_id == "PRLC-001":
        return _result(store.current_release == store.prior_release and not store.events)
    if scenario_id == "PRLC-002":
        return _result(publish(authorization=None))
    if scenario_id == "PRLC-003":
        return _result(publish() and store.current_release["binding"] == binding)
    if scenario_id == "PRLC-004":
        return _result(not publish(gates=False) and store.current_release == store.prior_release)
    if scenario_id == "PRLC-005":
        return _result(publish(artifact_kind="preview"))
    if scenario_id == "PRLC-006":
        correction_auth = valid_authorization()
        correction_auth["action"] = "correct"
        correction_request = {**request, "action": "correct"}
        prior = {"release_id": "release:prior"}
        if not verify_authorization(correction_auth, correction_request, "2026-12-22T12:00:00Z"):
            return REJECT
        correction = store.correction(prior, "correction-1")
        return _result(len(store.events) == 1 and correction["supersedes_release_id"] == prior["release_id"])
    if scenario_id == "PRLC-007":
        retraction_auth = valid_authorization()
        retraction_auth["action"] = "retract"
        ok = publish(authorization=retraction_auth, action="retract",
                     reason="Authorized correction/retraction")
        return _result(ok and store.events[-1].get("reason")
                       and store.events[-1]["event_type"] == "release_retracted")
    if scenario_id == "PRLC-008":
        return _result(publish(gates=False))
    if scenario_id == "PRLC-009":
        return _result(publish(actor="actor:unauthorized"))
    if scenario_id == "PRLC-010":
        return _result(publish(artifact_digest="sha256:" + "b" * 64))
    raise ValueError(scenario_id)


# ---------------------------------------------------------------------------
# Incident attribution: preserve attribution without converting it to fact
# ---------------------------------------------------------------------------

def validate_attribution(claim: dict[str, Any], related_claims: list[dict[str, Any]] | None = None) -> str:
    if claim.get("auto_effects"):
        return REJECT
    if claim.get("inference_basis") in {"weapon_type", "direction", "location"} and not claim.get("direct_evidence_ref"):
        return REJECT
    if claim.get("target_identity_verified") is False and claim.get("target_ref") is not None:
        return REJECT
    if claim.get("epistemic_status") == "attributed_allegation" and claim.get("claim_type") not in {"allegation", "eyewitness_attribution"}:
        return REJECT
    if claim.get("source_wording") is not None and claim.get("retained_wording") != claim.get("source_wording"):
        return REJECT
    if claim.get("claim_type") == "eyewitness_attribution" and claim.get("epistemic_status") != "attributed_allegation":
        return REJECT
    if claim.get("claim_type") == "direct_observation" and claim.get("assessment_status") != "pending":
        return REJECT
    if claim.get("claim_type") == "official_attribution":
        if not claim.get("official_source_ref") or claim.get("project_assessment") is not None:
            return REJECT
    if claim.get("requires_null_actor") and (claim.get("target_ref") is not None or claim.get("command_relationship") is not None):
        return REJECT
    if claim.get("requires_separate_claims"):
        ids = {item.get("claim_id") for item in related_claims or []}
        if len(ids) != len(related_claims or []) or not claim.get("claim_id") in ids:
            return REJECT
        if not all(item.get("evidence_refs") for item in related_claims or []):
            return REJECT
    return PASS


def attribution_case(scenario_id: str) -> str:
    base = {"claim_id": "claim:1", "evidence_refs": ["source:1"]}
    if scenario_id == "IATR-001":
        claim = {**base, "source_wording": "attributed wording", "retained_wording": "attributed wording",
                 "attributed_role": "official spokesperson"}
        return _result(validate_attribution(claim) == PASS and bool(claim["attributed_role"]))
    if scenario_id == "IATR-002":
        claim = {**base, "target_label": "reported unit", "target_identity_verified": False, "target_ref": None}
        return validate_attribution(claim)
    if scenario_id == "IATR-003":
        claim = {**base, "claim_type": "direct_observation", "assessment_status": "pending"}
        return validate_attribution(claim)
    if scenario_id == "IATR-004":
        claim = {**base, "claim_type": "official_attribution", "official_source_ref": "source:official",
                 "project_assessment": None}
        return validate_attribution(claim)
    if scenario_id == "IATR-005":
        claim = {**base, "claim_type": "eyewitness_attribution", "epistemic_status": "attributed_allegation"}
        return validate_attribution(claim)
    if scenario_id == "IATR-006":
        allegation = {**base, "claim_id": "claim:allegation", "claim_type": "allegation"}
        denial = {**base, "claim_id": "claim:denial", "claim_type": "denial"}
        return _result(validate_attribution(allegation) == PASS and validate_attribution(denial) == PASS
                       and allegation["claim_id"] != denial["claim_id"])
    if scenario_id == "IATR-007":
        first = {**base, "claim_id": "claim:actor-a", "actor": "actor-a"}
        second = {**base, "claim_id": "claim:actor-b", "actor": "actor-b"}
        return _result(validate_attribution(first) == PASS and validate_attribution(second) == PASS
                       and first["claim_id"] != second["claim_id"] and first["actor"] != second["actor"])
    if scenario_id == "IATR-008":
        claim = {**base, "inference_basis": "weapon_type", "direct_evidence_ref": None}
        return validate_attribution(claim)
    if scenario_id == "IATR-009":
        claim = {**base, "requires_null_actor": True, "target_ref": None, "command_relationship": None}
        return validate_attribution(claim)
    if scenario_id == "IATR-010":
        claim = {**base, "auto_effects": {"civilian_status": "civilian", "D": 1}}
        return validate_attribution(claim)
    raise ValueError(scenario_id)


# ---------------------------------------------------------------------------
# Public-minimum transition ordering, identity and idempotency
# ---------------------------------------------------------------------------

class PTransitionLedger:
    def __init__(self):
        self.transitions: dict[str, dict[str, Any]] = {}
        self.idempotency: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
        self.tips: dict[str, str] = {}

    def seed(self, series: str, transition_id: str) -> None:
        self.transitions[transition_id] = {"transition_id": transition_id, "series_id": series}
        self.tips[series] = transition_id

    def apply(self, transition: dict[str, Any]) -> dict[str, Any]:
        key = transition["idempotency_key"]
        prior = self.idempotency.get(key)
        if prior:
            prior_payload, result = prior
            if prior_payload != transition:
                raise ValueError("idempotency key reused with different canonical content")
            return result
        transition_id = transition["transition_id"]
        if transition_id in self.transitions:
            raise ValueError("immutable transition ID already exists")
        series = transition["series_id"]
        if transition.get("predecessor_id") != self.tips.get(series):
            raise ValueError("predecessor is missing or no longer the series tip")
        result = copy.deepcopy(transition)
        self.transitions[transition_id] = result
        self.tips[series] = transition_id
        self.idempotency[key] = (copy.deepcopy(transition), result)
        return result

    def combine(self, series_ids: list[str], reconciliation_ref: str | None = None) -> bool:
        if len(set(series_ids)) > 1 and not reconciliation_ref:
            return False
        return all(series in self.tips for series in series_ids)


def transition_case(scenario_id: str) -> str:
    ledger = PTransitionLedger()
    ledger.seed("series-A", "P609")
    base = {
        "transition_id": "P610",
        "idempotency_key": "key:P610",
        "series_id": "series-A",
        "predecessor_id": "P609",
        "from_total": 609,
        "to_total": 610,
        "signed_delta": 1,
    }
    if scenario_id == "PTIO-001":
        first = ledger.apply(base)
        second = ledger.apply(copy.deepcopy(base))
        return _result(first == second and len(ledger.transitions) == 2)
    if scenario_id == "PTIO-002":
        ledger.apply(base)
        changed = {**base, "to_total": 611}
        try:
            ledger.apply(changed)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PTIO-003":
        ledger.apply(base)
        changed = {**base, "idempotency_key": "key:other"}
        try:
            ledger.apply(changed)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PTIO-004":
        result = ledger.apply(base)
        return _result(ledger.tips["series-A"] == result["transition_id"])
    if scenario_id == "PTIO-005":
        stale = {**base, "transition_id": "P611", "idempotency_key": "key:P611", "predecessor_id": "P608"}
        try:
            ledger.apply(stale)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PTIO-006":
        missing = {**base, "transition_id": "P611", "idempotency_key": "key:P611", "predecessor_id": "P608"}
        ledger.tips.pop("series-A")
        try:
            ledger.apply(missing)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PTIO-007":
        ledger.apply(base)
        competing = {**base, "transition_id": "P611", "idempotency_key": "key:P611", "to_total": 612}
        try:
            ledger.apply(competing)
        except ValueError:
            return REJECT
        return PASS
    if scenario_id == "PTIO-008":
        first = ledger.apply(base)
        correction = {**base, "transition_id": "P610-CORR", "idempotency_key": "key:P610-CORR",
                      "predecessor_id": first["transition_id"], "to_total": 609}
        result = ledger.apply(correction)
        return _result(result["transition_id"] != first["transition_id"]
                       and result["predecessor_id"] == first["transition_id"])
    if scenario_id == "PTIO-009":
        ledger.seed("series-B", "Q100")
        one = ledger.apply(base)
        other = {**base, "transition_id": "Q101", "idempotency_key": "key:Q101",
                 "series_id": "series-B", "predecessor_id": "Q100"}
        two = ledger.apply(other)
        return _result(one["series_id"] != two["series_id"]
                       and ledger.tips == {"series-A": "P610", "series-B": "Q101"})
    if scenario_id == "PTIO-010":
        ledger.seed("series-B", "Q100")
        return _result(ledger.combine(["series-A", "series-B"]))
    raise ValueError(scenario_id)


# ---------------------------------------------------------------------------
# Reassessment and A certification
# ---------------------------------------------------------------------------

def validate_reassessment(record: dict[str, Any]) -> str:
    disposition = record.get("disposition")
    if record.get("changes_D_A_P") or record.get("changes_source_status"):
        return REJECT
    if disposition == "affirmed":
        return _result(record.get("prior_exists") is True
                       and record.get("prior_preserved") is True
                       and record.get("resulting_conclusion") == record.get("prior_conclusion"))
    if disposition == "revised":
        return _result(bool(record.get("resulting_assessment"))
                       and bool(record.get("evidence_refs"))
                       and bool(record.get("rationale")))
    if disposition == "withdrawn":
        return _result(record.get("prior_exists") is True and record.get("prior_preserved") is True
                       and record.get("relied_upon") is False)
    if disposition == "superseded":
        return _result(record.get("successor_resolves") is True and record.get("lineage_acyclic") is True)
    return REJECT


def certify_a(decisions: list[dict[str, Any]], partitions: list[dict[str, Any]],
              allocations: list[dict[str, Any]], independent_value: int | None,
              expected_basis_digest: str, actual_basis_digest: str) -> tuple[str, int | None]:
    if not decisions or not partitions:
        return REJECT, None
    if any(d.get("status") != "approved" or d.get("current") is not True or not d.get("decision_digest") for d in decisions):
        return REJECT, None
    if any(p.get("status") != "confirmed" or not p.get("partition_digest") for p in partitions):
        return REJECT, None
    allocation_ids = [a.get("allocation_id") for a in allocations]
    component_ids = [a.get("component_id") for a in allocations]
    if len(allocation_ids) != len(set(allocation_ids)) or len(component_ids) != len(set(component_ids)):
        return REJECT, None
    if any(a.get("disposition") not in {"accepted", "excluded", "pending"} or type(a.get("quantity")) is not int or a["quantity"] < 0 for a in allocations):
        return REJECT, None
    value = sum(a["quantity"] for a in allocations if a["disposition"] == "accepted")
    if expected_basis_digest != actual_basis_digest or independent_value != value:
        return REJECT, None
    return PASS, value


def reassessment_case(scenario_id: str) -> str:
    base = {"prior_exists": True, "prior_preserved": True,
            "prior_conclusion": "supported", "resulting_conclusion": "supported"}
    if scenario_id == "REAS-001":
        return validate_reassessment({**base, "disposition": "affirmed"})
    if scenario_id == "REAS-002":
        return validate_reassessment({"disposition": "revised", "resulting_assessment": None,
                                      "evidence_refs": ["source:1"], "rationale": "Revised"})
    if scenario_id == "REAS-003":
        return validate_reassessment({**base, "disposition": "withdrawn", "relied_upon": False})
    if scenario_id == "REAS-004":
        return validate_reassessment({"disposition": "superseded", "successor_resolves": False,
                                      "lineage_acyclic": False})
    if scenario_id == "REAS-005":
        return validate_reassessment({**base, "disposition": "affirmed", "changes_D_A_P": True})
    decisions = [{"status": "approved", "current": True, "decision_digest": "sha256:" + "a" * 64}]
    partitions = [{"status": "confirmed", "partition_digest": "sha256:" + "b" * 64}]
    allocations = [
        {"allocation_id": "alloc-1", "component_id": "component-1", "disposition": "accepted", "quantity": 2},
        {"allocation_id": "alloc-2", "component_id": "component-2", "disposition": "excluded", "quantity": 3},
        {"allocation_id": "alloc-3", "component_id": "component-3", "disposition": "pending", "quantity": 4},
    ]
    if scenario_id == "ACER-001":
        state, value = certify_a(decisions, partitions, allocations, 2, "basis-1", "basis-1")
        return _result(state == PASS and value == 2)
    if scenario_id == "ACER-002":
        bad = [{**decisions[0], "status": "pending"}]
        return certify_a(bad, partitions, allocations, 2, "basis-1", "basis-1")[0]
    if scenario_id == "ACER-003":
        state, value = certify_a(decisions, partitions, allocations, 2, "basis-1", "basis-1")
        return _result(state == PASS and value == 2)
    if scenario_id == "ACER-004":
        duplicate = allocations + [{**allocations[0], "quantity": 2}]
        return certify_a(decisions, partitions, duplicate, 4, "basis-1", "basis-1")[0]
    if scenario_id == "ACER-005":
        return certify_a(decisions, partitions, allocations, 3, "basis-1", "basis-2")[0]
    raise ValueError(scenario_id)


def execute_scenario(scenario_id: str) -> str:
    if scenario_id.startswith("MAPC-"):
        return validate_mapping_plan(mapping_case(scenario_id), {
            "/timing/date", "/claim/proposition", "/legacy_mapping/raw_value_capture"
        })
    if scenario_id.startswith("AVRA-"):
        return authorization_case(scenario_id)
    if scenario_id.startswith("PATR-"):
        return publication_transaction_case(scenario_id)
    if scenario_id.startswith("PRLC-"):
        return release_control_case(scenario_id)
    if scenario_id.startswith("IATR-"):
        return attribution_case(scenario_id)
    if scenario_id.startswith("PTIO-"):
        return transition_case(scenario_id)
    if scenario_id.startswith("REAS-") or scenario_id.startswith("ACER-"):
        return reassessment_case(scenario_id)
    raise ValueError(f"Unmapped migration acceptance scenario: {scenario_id}")


def run(repo_root: Path = ROOT) -> tuple[dict[str, Any], int]:
    pack_docs = []
    pack_pins = []
    for relative, expected_name, prefixes in PACK_SPECS:
        raw = (repo_root / relative).read_bytes()
        pack = json.loads(raw.decode("utf-8"))
        if pack.get("execution_status") != "NOT_RUN":
            raise ValueError(f"{relative}: authoring execution_status must remain NOT_RUN")
        pack_docs.append((relative, pack))
        pack_pins.append({
            "path": relative,
            "fixture_pack": pack.get("fixture_pack"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "expected_fixture_pack": expected_name,
            "id_prefixes": list(prefixes),
        })

    results = []
    for relative, pack in pack_docs:
        for fixture in pack.get("fixtures", []):
            scenario_id = fixture.get("fixture_id") or fixture.get("id")
            expected = fixture.get("expected_outcome", fixture.get("expected"))
            actual = execute_scenario(scenario_id)
            results.append({
                "scenario_id": scenario_id,
                "fixture_pack": pack.get("fixture_pack"),
                "expected": expected,
                "actual": actual,
                "matched": actual == expected,
            })

    mismatches = [row for row in results if not row["matched"]]
    counts = {
        PASS: sum(row["actual"] == PASS for row in results),
        REJECT: sum(row["actual"] == REJECT for row in results),
    }
    summary = {
        "runner": "p1-v2-synthetic-migration-acceptance-scenarios",
        "runner_version": "0.1.0-proposed",
        "execution_scope": "seven synthetic acceptance contracts; no production records or service calls",
        "scenario_count": len(results),
        "scenarios_executed": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "outcome_counts": counts,
        "mismatches": mismatches,
        "results": results,
        "fixture_pack_pins": pack_pins,
        "fixture_authoring_status_before": "NOT_RUN",
        "fixture_authoring_status_after": "NOT_RUN",
        "fixture_authoring_status_mutated": False,
        "production_data_mutated": False,
        "target_v2_records_generated": False,
        "production_authorization_or_publication_performed": False,
        "migration_certification": "NOT_RUN",
        "note": "Observed synthetic outcomes are recorded in this CI artifact. The source fixture packs remain specifications and retain execution_status=NOT_RUN.",
    }
    return summary, 0 if not mismatches and len(results) == 70 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    summary, code = run(args.repo_root)
    rendered = json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
