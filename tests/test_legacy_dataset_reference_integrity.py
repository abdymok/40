import unittest

from scripts.check_legacy_dataset_reference_integrity import evaluate_dataset, run


def incident(incident_id, source_id, revision_id, referenced_source_ids=None):
    return {
        "incident_id": incident_id,
        "sources": [{"source_id": source_id}],
        "revision_history": [{
            "revision_id": revision_id,
            "source_ids": referenced_source_ids if referenced_source_ids is not None else [source_id],
        }],
    }


class LegacyDatasetReferenceIntegrityTests(unittest.TestCase):
    def test_canonical_dataset_source_and_revision_graph_is_complete(self):
        result, code = run()
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["incident_count"], 286)
        self.assertEqual(result["source_count"], 858)
        self.assertEqual(result["unique_source_id_count"], 858)
        self.assertEqual(result["revision_count"], 370)
        self.assertEqual(result["unique_revision_id_count"], 370)
        self.assertEqual(result["revision_source_reference_count"], 744)
        self.assertEqual(result["dangling_revision_source_references"], 0)
        self.assertEqual(result["state"], "PASS")

    def test_valid_local_revision_source_reference_passes(self):
        result = evaluate_dataset([incident("INC-1", "SRC-1", "REV-1")])
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["revision_source_reference_count"], 1)

    def test_duplicate_incident_ids_are_rejected(self):
        result = evaluate_dataset([
            incident("INC-1", "SRC-1", "REV-1"),
            incident("INC-1", "SRC-2", "REV-2"),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(result["duplicate_incident_ids"], 1)

    def test_duplicate_source_ids_are_rejected(self):
        result = evaluate_dataset([
            incident("INC-1", "SRC-1", "REV-1"),
            incident("INC-2", "SRC-1", "REV-2"),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(result["duplicate_source_ids"], 1)

    def test_dangling_revision_source_reference_is_rejected(self):
        result = evaluate_dataset([
            incident("INC-1", "SRC-1", "REV-1", ["SRC-MISSING"]),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(result["dangling_revision_source_references"], 1)

    def test_cross_incident_revision_source_reference_is_rejected(self):
        result = evaluate_dataset([
            incident("INC-1", "SRC-1", "REV-1", ["SRC-2"]),
            incident("INC-2", "SRC-2", "REV-2"),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(result["dangling_revision_source_references"], 1)

    def test_duplicate_revision_ids_are_rejected(self):
        result = evaluate_dataset([
            incident("INC-1", "SRC-1", "REV-1"),
            incident("INC-2", "SRC-2", "REV-1"),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(result["duplicate_revision_ids"], 1)


if __name__ == "__main__":
    unittest.main()
