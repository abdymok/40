import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


EXPECTED_GIT_BLOBS = {
    "index.html": "a0baa13b6ff43a0626aa0e10585329ec7af49c6b",
    "articles/critical-infrastructure-damage.html": "440d22c719ecee69ad4e7be74840677d4c5e07cf",
    "articles/critical-infrastructure-archive.html": "bd31d3fd4e014dfe1dc58558bd7da6018a37cd47",
    "method/index.html": "aaff31049923104d0550030ee1cbf4bb678ad3aa",
    "fatality-ledger/incidents.json": "f3a17c958a1265c94e7848706a2428b5197d1ac7",
    "fatality-ledger/incident-ledger.csv": "392fb40e260955c85e3c509472a0ee72895cdafd",
}


def git_blob_sha(path):
    data = (ROOT / path).read_bytes()
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


class TestLegacyConsumerCompatibilityPreflight(unittest.TestCase):
    def test_public_html_and_export_blobs_are_unchanged(self):
        for path, expected in EXPECTED_GIT_BLOBS.items():
            with self.subTest(path=path):
                self.assertEqual(git_blob_sha(path), expected)

    def test_method_page_keeps_legacy_csv_link(self):
        content = (ROOT / "method" / "index.html").read_text(encoding="utf-8")
        self.assertIn("incident-ledger.csv", content)

    def test_static_chronology_pages_do_not_directly_fetch_legacy_exports(self):
        for path in (
            "articles/critical-infrastructure-damage.html",
            "articles/critical-infrastructure-archive.html",
        ):
            content = (ROOT / path).read_text(encoding="utf-8")
            self.assertNotIn("incidents.json", content)
            self.assertNotIn("incident-ledger.csv", content)


if __name__ == "__main__":
    unittest.main()
