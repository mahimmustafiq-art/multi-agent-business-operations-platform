import tempfile
import unittest
from pathlib import Path

from scripts.validate_repository import REQUIRED_DOCS, validate_repository


class RepositoryValidatorTests(unittest.TestCase):

    def make_repository(self, root):
        for name in REQUIRED_DOCS:
            (root / name).write_text("# Documentation\n", encoding="utf-8")

    def test_valid_repository_passes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            self.assertEqual(validate_repository(root), [])

    def test_missing_documentation_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            (root / "README.md").unlink()
            errors = validate_repository(root)
            self.assertTrue(any("Missing required documentation" in e for e in errors))

    def test_broken_markdown_link_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            (root / "README.md").write_text(
                "[Missing](not-here.md)\n", encoding="utf-8"
            )
            errors = validate_repository(root)
            self.assertTrue(any("Broken Markdown link" in e for e in errors))

    def test_unclosed_code_fence_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            (root / "README.md").write_text(
                "```python\nprint('hello')\n", encoding="utf-8"
            )
            errors = validate_repository(root)
            self.assertTrue(any("Unclosed Markdown code fence" in e for e in errors))

    def test_trailing_whitespace_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            (root / "README.md").write_text(
                "# Heading  \n", encoding="utf-8"
            )
            errors = validate_repository(root)
            self.assertTrue(any("Trailing whitespace" in e for e in errors))

    def test_excluded_sql_file_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repository(root)
            (root / "functions.sql").write_text("-- SQL\n", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("Excluded implementation" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
