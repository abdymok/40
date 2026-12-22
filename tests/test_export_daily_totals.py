import json
import unittest

from scripts.export_daily_totals import OUTPUT, SOURCE, build_csv


class DailyTotalsExportTests(unittest.TestCase):
    def test_groups_by_incident_date_and_sums_records_and_deaths(self):
        records = [
            {"incident_date": "2026-12-02", "documented_deaths": 3},
            {"incident_date": "2026-12-01", "documented_deaths": 2},
            {"incident_date": "2026-12-02", "documented_deaths": 4},
        ]
        self.assertEqual(
            build_csv(records),
            "incident_date,incident_records,documented_deaths\n"
            "2026-12-01,1,2\n"
            "2026-12-02,2,7\n",
        )

    def test_empty_ledger_emits_header_only(self):
        self.assertEqual(
            build_csv([]),
            "incident_date,incident_records,documented_deaths\n",
        )

    def test_rejects_missing_or_invalid_death_quantity(self):
        for record in (
            {"incident_date": "2026-12-01"},
            {"incident_date": "2026-12-01", "documented_deaths": -1},
            {"incident_date": "2026-12-01", "documented_deaths": True},
            {"incident_date": "not-a-date", "documented_deaths": 1},
        ):
            with self.subTest(record=record):
                with self.assertRaises((KeyError, ValueError)):
                    build_csv([record])

    def test_committed_daily_totals_exactly_match_canonical_ledger(self):
        records = json.loads(SOURCE.read_text(encoding="utf-8"))
        self.assertEqual(OUTPUT.read_text(encoding="utf-8"), build_csv(records))


if __name__ == "__main__":
    unittest.main()
