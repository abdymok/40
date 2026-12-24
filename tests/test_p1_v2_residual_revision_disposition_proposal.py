import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROPOSAL = ROOT / "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv"


class ResidualRevisionDispositionProposalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with PROPOSAL.open(encoding="utf-8", newline="") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_all_48_residual_rows_are_covered_once(self):
        self.assertEqual(len(self.rows), 48)
        keys = [(row["incident_id"], row["revision_id"]) for row in self.rows]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(sum(row["revision_index"] == "0" for row in self.rows), 42)
        self.assertEqual(sum(row["revision_index"] != "0" for row in self.rows), 6)

    def test_five_bridge_identities_account_for_seven_without_guessing_interim_values(self):
        bridge = [row for row in self.rows if row["P_membership_disposition"] == "ACCEPTED_IN_P609_TO_P616_BRIDGE"]
        self.assertEqual(len(bridge), 5)
        self.assertEqual(sum(int(row["P_increment_quantity"]) for row in bridge), 7)
        through_609 = [row for row in self.rows if row["P_membership_disposition"] == "ALREADY_REPRESENTED_THROUGH_P609"]
        self.assertEqual(len(through_609), 37)
        self.assertTrue(all(row["P_increment_quantity"] == "" for row in through_609))

    def test_p609_p616_bridge_identity_and_quantity_map_is_exact(self):
        bridge = {
            row["incident_id"]: int(row["P_increment_quantity"])
            for row in self.rows
            if row["P_membership_disposition"] == "ACCEPTED_IN_P609_TO_P616_BRIDGE"
        }
        self.assertEqual(
            bridge,
            {
                "UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN": 1,
                "UA-ZAP-ZAPORIZHIA-2026-12-21-VOZNESENIVSKY-TWO-KILLED": 2,
                "UA-VIN-ZHMERYNKA-2026-12-21-DRONE-BOY-KILLED": 1,
                "UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK": 2,
                "UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED": 1,
            },
        )

    def test_six_later_revision_classifications_match_evidence_review(self):
        later = {
            row["revision_id"]: row["proposed_revision_kind"]
            for row in self.rows
            if row["revision_index"] != "0"
        }
        self.assertEqual(
            later,
            {
                "UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE-REV-002": "fatality_count_increase_candidate",
                "UA-SUM-RICHKY-2026-12-14-RESIDENTIAL-DRONE-STRIKE-REV-002": "delayed_death_candidate",
                "UA-KHA-KHARKIV-2026-12-16-KYIVSKYI-MISSILE-STRIKE-REV-002": "fatality_count_increase_candidate",
                "UA-KHA-KHARKIV-2026-12-16-KYIVSKYI-MISSILE-STRIKE-REV-003": "manual_type_review",
                "UA-KHA-KHARKIV-2026-12-16-KYIVSKYI-MISSILE-STRIKE-REV-004": "delayed_death_candidate",
                "UA-KIR-KROPYVNYTSKY-2026-12-16-RESIDENTIAL-AND-INDUSTRIAL-STRIKE-REV-002": "fatality_count_increase_candidate",
            },
        )

    def test_six_later_revisions_are_evidence_reviewed_and_review_register_approved(self):
        later = [row for row in self.rows if row["revision_index"] != "0"]
        self.assertEqual(len(later), 6)
        self.assertTrue(all(row["source_evidence_review"] == "EVIDENCE_REVIEWED_SUPPORTED" for row in later))
        self.assertEqual(sum(int(row["P_increment_quantity"]) for row in later), 7)

    def test_maintainer_approval_is_limited_to_review_register(self):
        self.assertTrue(all(row["source_register_status"] == "NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION" for row in self.rows))
        self.assertTrue(all(row["disposition_state"] == "MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY" for row in self.rows))
        self.assertTrue(all(row["review_evidence_ref"] for row in self.rows))


if __name__ == "__main__":
    unittest.main()
