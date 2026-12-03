import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_upstream


class CheckUpstreamTests(unittest.TestCase):
    def test_source_file_filter_is_case_insensitive(self):
        self.assertTrue(check_upstream.is_source_file("chapter.qmd", [".qmd", ".rmd"]))
        self.assertTrue(check_upstream.is_source_file("chapter.Rmd", [".qmd", ".rmd"]))
        self.assertFalse(check_upstream.is_source_file("README.md", [".qmd", ".rmd"]))

    def test_tree_diff_reports_added_removed_and_modified_files(self):
        previous = {
            "chapter.qmd": "old-chapter",
            "removed.Rmd": "old-removed",
            "unchanged.qmd": "same",
        }
        current = {
            "chapter.qmd": "new-chapter",
            "added.Rmd": "new-added",
            "unchanged.qmd": "same",
        }

        changes = check_upstream.diff_source_trees(previous, current)

        self.assertEqual(
            changes,
            [
                {"filename": "added.Rmd", "status": "added"},
                {"filename": "chapter.qmd", "status": "modified"},
                {"filename": "removed.Rmd", "status": "removed"},
            ],
        )

    def test_report_explains_manual_review_and_links_comparison(self):
        report = {
            "translation": "advr-es",
            "repository": "hadley/adv-r",
            "files": [{"filename": "ch1.Rmd", "status": "modified"}],
            "compare_url": "https://github.com/hadley/adv-r/compare/old...new",
        }

        body = check_upstream.build_issue_body("2026-12", [report])

        self.assertIn("no sincroniza forks ni modifica", body)
        self.assertIn("https://github.com/hadley/adv-r/compare/old...new", body)
        self.assertIn("`ch1.Rmd` (modified)", body)

    def test_issue_title_is_stable_for_a_change_batch(self):
        report = {
            "repository": "hadley/adv-r",
            "previous_sha": "old",
            "latest_sha": "new",
        }

        title = check_upstream.build_issue_title("2026-12", [report])

        self.assertEqual(title, check_upstream.build_issue_title("2026-12", [report]))
        changed_report = {**report, "latest_sha": "newer"}
        self.assertNotEqual(
            title, check_upstream.build_issue_title("2026-12", [changed_report])
        )


if __name__ == "__main__":
    unittest.main()
