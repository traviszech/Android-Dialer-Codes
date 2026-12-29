"""Offline consistency checks for the published catalog and its index."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
CATALOG = (ROOT / "ANDROID_SECRET_CODES_MASTER_LIST.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
ENTRIES = re.findall(r"^\| `([^`\n]+)` \|", CATALOG, re.MULTILINE)


class CatalogTests(unittest.TestCase):
    def test_literal_index(self):
        index = (ROOT / "KNOWN_CODES.txt").read_text(encoding="utf-8").splitlines()
        self.assertTrue(ENTRIES)
        self.assertCountEqual(ENTRIES, index)

    def test_unique_entries(self):
        self.assertEqual(len(ENTRIES), len(set(ENTRIES)))
        self.assertIn("duplicate_entries-0-", README)

    def test_reference_links(self):
        definitions = re.findall(r"^\[([^\]]+)\]: (https?://\S+)", CATALOG, re.MULTILINE)
        labels = [label.casefold() for label, _ in definitions]
        urls = [url for _, url in definitions]
        self.assertEqual(len(labels), len(set(labels)))
        self.assertEqual(len(urls), len(set(urls)))
        cited = re.findall(r"\]\[([^\]\n]+)\]", CATALOG)
        self.assertSetEqual(set(labels), {label.casefold() for label in cited})

    def test_published_counts(self):
        sources = re.findall(r"^\[([^\]]+)\]: https?://", CATALOG, re.MULTILINE)
        self.assertTrue(sources)
        self.assertEqual(len(sources), len(set(sources)))
        for count, label, badge in (
            (len(ENTRIES), "catalog entries", "catalog-{}_entries-"),
            (len(sources), "research references", "research-{}_sources-"),
        ):
            with self.subTest(label=label):
                self.assertRegex(CATALOG, rf"\b{count} {label}\b")
                self.assertIn(badge.format(count), README)


if __name__ == "__main__":
    unittest.main()
