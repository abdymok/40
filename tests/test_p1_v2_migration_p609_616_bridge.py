import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "fatality-ledger" / "p1-audit"


def read_csv(name):
    with (AUDIT / name).open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


class TestP609ToP616Bridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.crosswalk = read_csv("P-609-616-CROSSWALK-2026-12-22.csv")
        cls.inventory = read_csv("P-CHECKPOINT-INVENTORY-2026-12-22.csv")
        cls.bridge = (AUDIT / "P-609-616-BRIDGE-2026-12-22.md").read_text(encoding="utf-8")

    def test_six_crosswalk_rows_itemize_seven_accepted_deaths(self):
        self.assertEqual(len(self.crosswalk), 6)
        accepted = [r for r in self.crosswalk if r["public_minimum_included"] == "true"]
        excluded = [r for r in self.crosswalk if r["public_minimum_included"] == "false"]
        self.assertEqual(len(accepted), 5)
        self.assertEqual(sum(int(r["component_deaths"]) for r in accepted), 7)
        self.assertEqual(len({r["incident_id"] for r in accepted}), 5)
        self.assertEqual(len(excluded), 1)
        self.assertEqual(excluded[0]["component_deaths"], "1")
        self.assertEqual(excluded[0]["decision"], "excluded_pending_corroboration")
        self.assertEqual(
            excluded[0]["incident_id"],
            "UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK",
        )

    def test_sloviansk_two_are_accepted_and_third_is_excluded(self):
        rows = [
            r for r in self.crosswalk
            if r["incident_id"] == "UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK"
        ]
        accepted = [r for r in rows if r["public_minimum_included"] == "true"]
        excluded = [r for r in rows if r["public_minimum_included"] == "false"]
        self.assertEqual(len(accepted), 1)
        self.assertEqual(accepted[0]["component_deaths"], "2")
        self.assertEqual(accepted[0]["decision"], "accepted_two; third_disputed_excluded")
        self.assertEqual(len(excluded), 1)
        self.assertTrue(excluded[0]["conflicting_source_ids"])
        self.assertEqual(excluded[0]["component_deaths"], "1")

    def test_inventory_contains_itemized_609_to_610_and_610_to_616_transitions(self):
        first = [
            r for r in self.inventory
            if r["row_type"] == "transition"
            and r["from_total"] == "609" and r["to_total"] == "610"
        ]
        second = [
            r for r in self.inventory
            if r["row_type"] == "transition"
            and r["from_total"] == "610" and r["to_total"] == "616"
        ]
        self.assertEqual(len(first), 1)
        self.assertEqual((first[0]["increment"], first[0]["reconciliation_status"]), ("1", "itemized_increment"))
        self.assertEqual(
            first[0]["incident_ids"],
            "UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN",
        )
        self.assertEqual(len(second), 1)
        self.assertEqual((second[0]["increment"], second[0]["reconciliation_status"]), ("6", "itemized_increment"))
        self.assertEqual(
            set(second[0]["incident_ids"].split("; ")),
            {
                "UA-ZAP-ZAPORIZHIA-2026-12-21-VOZNESENIVSKY-TWO-KILLED",
                "UA-VIN-ZHMERYNKA-2026-12-21-DRONE-BOY-KILLED",
                "UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK",
                "UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED",
            },
        )

    def test_inventory_anchors_preserve_cumulative_partial_status(self):
        anchors = {
            r["to_total"]: r
            for r in self.inventory
            if r["row_type"] == "checkpoint_anchor" and r["to_total"] in {"610", "616"}
        }
        self.assertEqual(set(anchors), {"610", "616"})
        self.assertEqual(anchors["610"]["reconciliation_status"], "partially_reconciled")
        self.assertEqual(anchors["616"]["reconciliation_status"], "partially_reconciled")
        self.assertEqual(len(self.inventory), 227)

    def test_temporal_fields_do_not_conflate_event_and_death_time(self):
        by_id = {r["incident_id"]: r for r in self.crosswalk if r["public_minimum_included"] == "true"}
        artur = by_id["UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN"]
        self.assertEqual(artur["incident_date"], "2026-12-20")
        self.assertEqual(artur["death_date"], "2026-12-21")
        self.assertEqual(artur["death_time"], "01:45")
        self.assertEqual(artur["death_time_precision"], "exact local time")

        zhmerynka = by_id["UA-VIN-ZHMERYNKA-2026-12-21-DRONE-BOY-KILLED"]
        self.assertEqual(zhmerynka["death_date"], "")
        self.assertEqual(zhmerynka["death_time"], "")
        self.assertEqual(zhmerynka["death_time_precision"], "unknown")

        yashnohirka = by_id["UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED"]
        self.assertEqual(yashnohirka["death_time"], "")
        self.assertEqual(yashnohirka["death_time_precision"], "unknown")
        self.assertIn("event time", yashnohirka["notes"].lower())
        self.assertIn("13:20", yashnohirka["notes"])

    def test_every_accepted_component_has_source_and_publication_evidence(self):
        accepted = [r for r in self.crosswalk if r["public_minimum_included"] == "true"]
        for row in accepted:
            with self.subTest(incident=row["incident_id"]):
                self.assertTrue(row["source_ids"].strip())
                self.assertTrue(row["source_urls"].strip())
                self.assertTrue(row["source_publication_at"].strip())
                self.assertTrue(row["decision"].startswith("accepted"))

    def test_bridge_preserves_incremental_and_cumulative_statuses(self):
        self.assertIn("P609", self.bridge)
        self.assertIn("P610", self.bridge)
        self.assertIn("P616", self.bridge)
        self.assertIn("sums exactly +7", self.bridge)
        self.assertIn("cumulative P history remains partially reconciled", self.bridge)
        self.assertIn("independent review pending", self.bridge.lower())


if __name__ == "__main__":
    unittest.main()
