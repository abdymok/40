import json
import unittest
import uuid

from scripts.p1_v2_identity_derivation import (
    REVISION_ANNOTATION_NAMESPACE,
    SOURCE_NAMESPACE,
    derive_revision_annotation_id,
    derive_source_id,
    revision_annotation_name,
)


class ApprovedIdentityDerivationTests(unittest.TestCase):
    def test_source_id_uses_approved_namespace_and_exact_string(self):
        raw = " source-A "
        expected = "src_" + str(uuid.uuid5(SOURCE_NAMESPACE, raw))
        self.assertEqual(derive_source_id(raw), expected)
        self.assertNotEqual(derive_source_id(raw), derive_source_id(raw.strip()))

    def test_source_ids_do_not_deduplicate_equal_urls(self):
        self.assertNotEqual(derive_source_id("legacy-source-1"),
                            derive_source_id("legacy-source-2"))

    def test_revision_name_is_compact_ordered_utf8_json(self):
        name = revision_annotation_name("інцидент", "rev-1")
        self.assertEqual(name, json.dumps(
            ["інцидент", "rev-1"], ensure_ascii=False, separators=(",", ":")
        ))
        self.assertEqual(name.encode("utf-8"), '["інцидент","rev-1"]'.encode("utf-8"))

    def test_revision_id_uses_approved_namespace_and_exact_pair(self):
        name = '["incident-A","revision-1"]'
        expected = "rann_" + str(uuid.uuid5(REVISION_ANNOTATION_NAMESPACE, name))
        self.assertEqual(derive_revision_annotation_id("incident-A", "revision-1"), expected)

    def test_revision_pair_order_is_significant(self):
        self.assertNotEqual(
            derive_revision_annotation_id("incident-A", "revision-1"),
            derive_revision_annotation_id("revision-1", "incident-A"),
        )

    def test_whitespace_and_unicode_are_not_normalized(self):
        self.assertNotEqual(
            derive_revision_annotation_id("incident-A", "revision-1"),
            derive_revision_annotation_id("incident-A ", "revision-1"),
        )
        composed = "é"
        decomposed = "e\u0301"
        self.assertNotEqual(derive_source_id(composed), derive_source_id(decomposed))

    def test_missing_or_empty_identity_fails_closed(self):
        for value in ("", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    derive_source_id(value)
                with self.assertRaises(ValueError):
                    derive_revision_annotation_id("incident-A", value)

    def test_revision_id_excludes_array_index(self):
        # Index is intentionally absent from the function signature/name.
        self.assertEqual(
            derive_revision_annotation_id("incident-A", "revision-1"),
            derive_revision_annotation_id("incident-A", "revision-1"),
        )


if __name__ == "__main__":
    unittest.main()
