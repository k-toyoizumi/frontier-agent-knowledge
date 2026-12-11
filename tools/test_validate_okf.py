import datetime as dt
import tempfile
import unittest
from pathlib import Path

from validate_okf import CATEGORIES, parse_frontmatter, resolve, timestamp, validate


class ValidatorTests(unittest.TestCase):
    def test_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_frontmatter("---\ntype: A\ntype: B\n---\n")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_frontmatter("---\ntype: A\ngenerated: {by: a, by: b}\n---\n")

    def test_malformed_blocks(self):
        for sample in ("---\ntype: Test", "---\n- list\n---\n"):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                parse_frontmatter(sample)

    def test_timestamps(self):
        instant = dt.datetime(2026, 12, 12, tzinfo=dt.timezone.utc)
        self.assertEqual(timestamp("2026-12-12"), instant)
        self.assertEqual(timestamp("2026-12-12T09:00:00+09:00"), instant)
        for value in ("2026-02-31", "2026-12-12T00:00:00", "next month"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                timestamp(value)

    def test_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "alignment/summary.md"
            self.assertEqual(resolve(root, p, "../index.md#overview"), root / "index.md")
            self.assertEqual(resolve(root, p, "/log.md"), root / "log.md")
            with self.assertRaises(ValueError):
                resolve(root, p, "../../outside.md")
            self.assertIsNone(resolve(root, p, "https://example.com"))

    def test_navigation_lifecycle_and_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.md").write_text('---\nokf_version: "0.3"\n---\n[missing](missing.md)\n')
            concept = ('---\ntype: Summary\ntitle: Title\ndescription: Note\n'
                       'generated: {by: "process:test", at: "2026-12-12T00:00:00Z"}\n'
                       'verified: {by: "human:reviewer", at: "2026-12-11T00:00:00Z"}\n'
                       'sources: [{resource: "https://example.com"}]\n')
            for cat in CATEGORIES:
                directory = root / cat
                directory.mkdir()
                (directory / "index.md").write_text("# Index\n")
                (directory / "summary.md").write_text(concept + "---\n")
            (root / "alignment/summary.md").write_text(
                concept + 'status: deprecated\nsuperseded_by: summary.md\n---\n'
            )
            errors, warnings = validate(root)
            self.assertTrue(any("missing navigation target" in e for e in errors))
            self.assertTrue(any("superseded_by" in e for e in errors))
            self.assertTrue(any("historical only" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
