import csv
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
REVIEWED = ROOT / "fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv"
EVENT_DATES = ROOT / "fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv"
GAPS = ROOT / "fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv"


def compact_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def load_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def source_revision_index():
    raw = subprocess.check_output([
        "git", "-C", str(ROOT), "show",
        f"{SOURCE_COMMIT}:fatality-ledger/incidents.json",
    ])
    incidents = json.loads(raw.decode("utf-8"))
    result = {}
    for incident in incidents:
        for index, revision in enumerate(incident.get("revision_history") or []):
            result[revision["revision_id"]] = (incident, index, revision)
    return incidents, result


class RevisionCoverageGapRegisterTests(unittest.TestCase):
    def test_reviewed_date_and_gap_registers_partition_all_source_revisions(self):
        incidents, source = source_revision_index()
        reviewed = load_csv(REVIEWED)
        event_dates = load_csv(EVENT_DATES)
        gaps = load_csv(GAPS)
        reviewed_ids = [row["revision_id"] for row in reviewed]
        date_ids = [row["revision_id"] for row in event_dates]
        gap_ids = [row["revision_id"] for row in gaps]

        self.assertEqual(len(incidents), 291)
        self.assertEqual(len(source), 375)
        self.assertEqual(len(reviewed), 318)
        self.assertEqual(len(set(reviewed_ids)), 318)
        self.assertEqual(len(event_dates), 9)
        self.assertEqual(len(set(date_ids)), 9)
        self.assertEqual(len(gaps), 48)
        self.assertEqual(len(set(gap_ids)), 48)
        self.assertTrue(set(reviewed_ids).isdisjoint(date_ids))
        self.assertTrue(set(reviewed_ids).isdisjoint(gap_ids))
        self.assertTrue(set(date_ids).isdisjoint(gap_ids))
        self.assertEqual(set(reviewed_ids) | set(date_ids) | set(gap_ids), set(source))

    def test_gap_rows_are_lossless_captures_not_semantic_classifications(self):
        _, source = source_revision_index()
        for row in load_csv(GAPS):
            incident, index, revision = source[row["revision_id"]]
            self.assertEqual(row["incident_id"], incident["incident_id"])
            self.assertEqual(int(row["revision_index"]), index)
            self.assertEqual(row["recorded_at"], revision.get("recorded_at", ""))
            self.assertEqual(row["old_value_json"], compact_json(revision.get("old_value")))
            self.assertEqual(row["new_value_json"], compact_json(revision.get("new_value")))
            self.assertEqual(row["source_ids_json"], compact_json(revision.get("source_ids") or []))
            self.assertEqual(row["reason_json"], compact_json(revision.get("reason")))
            self.assertEqual(
                row["ledger_effective_at_presence"],
                "EXPLICIT_NULL" if "ledger_effective_at" in revision and revision["ledger_effective_at"] is None
                else "POPULATED" if "ledger_effective_at" in revision
                else "ABSENT",
            )
            self.assertEqual(row["ledger_effective_at_json"], compact_json(revision.get("ledger_effective_at")))
            self.assertEqual(row["ledger_effective_at_presence"], "POPULATED")
            self.assertEqual(row["review_status"], "NOT_REVIEWED")
            self.assertEqual(row["candidate_kind"], "UNASSIGNED")
            self.assertEqual(row["P_review_status"], "NOT_REVIEWED")
            self.assertEqual(row["disposition"], "PRESERVE_WITHOUT_CLASSIFICATION")

    def test_gap_inventory_spans_43_incidents_and_preserves_latest_rows(self):
        gaps = load_csv(GAPS)
        self.assertEqual(len(gaps), 48)
        self.assertEqual(len({row["incident_id"] for row in gaps}), 43)
        self.assertEqual(sum(int(row["revision_index"]) == 0 for row in gaps), 42)
        self.assertEqual(sum(int(row["revision_index"]) > 0 for row in gaps), 6)
        self.assertEqual(
            sorted(int(row["revision_index"]) for row in gaps if int(row["revision_index"]) > 0),
            [1, 1, 1, 1, 2, 3],
        )
        ids = {row["revision_id"] for row in gaps}
        self.assertIn("UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN-REV-001", ids)
        self.assertIn("UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK-REV-001", ids)
        self.assertIn("UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED-REV-001", ids)
        self.assertNotIn("UA-DON-KRAMATORSK-2026-10-26-ATTACK-REV-002", ids)


if __name__ == "__main__":
    unittest.main()
