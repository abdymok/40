import unittest
from pathlib import Path

from scripts.extract_p1_v2_chronology_entries import extract_dataset


ROOT = Path(__file__).resolve().parents[1]


class ChronologySourceExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dataset = extract_dataset(ROOT, "test-source-commit")

    def test_all_source_articles_are_extracted_and_indexed(self):
        counts = self.dataset["counts"]
        self.assertEqual(counts["total_entries"], 687)
        self.assertEqual(counts["monthly_archive_entries"], 635)
        self.assertEqual(counts["monthly_archive_index_entries"], 629)
        self.assertEqual(counts["archive_articles_not_in_index"], 6)
        self.assertEqual(counts["current_page_entries"], 52)
        self.assertEqual(counts["in_scope_date_candidates"], 682)
        self.assertEqual(counts["outside_scope_date_candidates"], 5)
        self.assertEqual(counts["unresolved_date_candidates"], 0)

    def test_archive_index_gaps_are_preserved_not_dropped(self):
        self.assertEqual(len(self.dataset["unindexed_archive_articles"]), 6)
        unindexed = {row["chronology_entry_id"] for row in self.dataset["unindexed_archive_articles"]}
        self.assertEqual(unindexed, {
            "2026-12-13-zhytomyr-city-power-outage",
            "2026-12-13-chernihiv-region-power-outage-67000",
            "2026-12-13-ivano-frankivsk-warehouse-fire",
            "2026-12-12-bridge-status-kyiv-kaniv-zaporizhia",
            "2026-12-12-zaporizhia-voznesenivskyi-strike-one-injured",
            "2026-12-12-dnipro-parking-lot-drone-strike",
        })

    def test_article_ids_are_unique_and_date_candidates_are_preserved(self):
        entries = self.dataset["entries"]
        ids = [row["chronology_entry_id"] for row in entries]
        self.assertEqual(len(ids), len(set(ids)))
        by_id = {row["chronology_entry_id"]: row for row in entries}
        self.assertEqual(
            by_id["2026-12-20-zaporizhia-substation-outage"]["slug_date_candidate"],
            "2026-12-20",
        )
        self.assertEqual(
            by_id["2026-12-20-zaporizhia-substation-outage"]["scope_candidate_status"],
            "IN_SCOPE_DATE_CANDIDATE",
        )
        self.assertEqual(
            by_id["2026-12-21-zaporizhia-dnipro-crossings"]["scope_candidate_status"],
            "OUTSIDE_SCOPE_DATE_CANDIDATE",
        )

    def test_tracker_entries_without_h3_titles_are_preserved(self):
        by_id = {row["chronology_entry_id"]: row for row in self.dataset["entries"]}
        row = by_id["2026-10-27-kyiv-air-alert-1257"]
        self.assertEqual(row["title_source"], "tracker_row")
        self.assertIn("ended 13:20", row["title"])
        self.assertIn("is-tracker", row["article_classes"])
        self.assertTrue(row["source_links"])

    def test_source_text_and_primary_urls_are_preserved(self):
        by_id = {row["chronology_entry_id"]: row for row in self.dataset["entries"]}
        row = by_id["2026-12-20-zaporizhia-substation-outage"]
        self.assertIn("more than 40,000 households", row["body_text"])
        self.assertEqual(row["location"], "Zaporizhia")
        self.assertTrue(any(
            link["url"] == "https://t.me/V_Zelenskiy_official/22317"
            for link in row["source_links"]
        ))
        self.assertTrue(row["raw_html_sha256"])
        self.assertIn("<article", row["raw_html"])

    def test_out_of_scope_and_date_disagreement_are_not_discarded(self):
        by_id = {row["chronology_entry_id"]: row for row in self.dataset["entries"]}
        self.assertIn("2026-09-30-nuclear-institute", by_id)
        self.assertEqual(
            by_id["2026-09-30-nuclear-institute"]["scope_candidate_status"],
            "OUTSIDE_SCOPE_DATE_CANDIDATE",
        )
        self.assertTrue(any(
            row["date_relation"] == "SLUG_DATE_DIFFERS_FROM_SECTION_DATE"
            for row in self.dataset["entries"]
        ))

    def test_extraction_does_not_claim_damage_classification_or_incident_identity(self):
        self.assertEqual(
            self.dataset["generation_state"],
            "SOURCE_EXTRACTION_ONLY_NOT_CANONICAL",
        )
        self.assertTrue(any(
            "does not classify every entry" in item
            for item in self.dataset["limitations"]
        ))


if __name__ == "__main__":
    unittest.main()
