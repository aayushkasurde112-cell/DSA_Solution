import base64
import json
import unittest
from datetime import date, datetime, timezone
from unittest.mock import patch

import scripts.sync_codeforces as sync_codeforces


class CodeforcesSyncTests(unittest.TestCase):
    def test_collect_solved_uses_latest_accepted_source_and_skips_other_verdicts(self):
        submissions = [
            {
                "verdict": "OK",
                "creationTimeSeconds": 20,
                "problem": {
                    "contestId": 10,
                    "index": "A",
                    "name": "New Name",
                    "rating": 800,
                    "tags": ["math"],
                },
                "programmingLanguage": "GNU C++17",
                "sourceBase64": base64.b64encode(b"latest").decode(),
            },
            {
                "verdict": "OK",
                "creationTimeSeconds": 10,
                "problem": {
                    "contestId": 10,
                    "index": "A",
                    "name": "New Name",
                },
                "programmingLanguage": "GNU C++17",
                "sourceBase64": base64.b64encode(b"older").decode(),
            },
            {
                "verdict": "WRONG_ANSWER",
                "problem": {"contestId": 11, "index": "B", "name": "Ignored"},
            },
        ]

        solved = sync_codeforces.collect_solved(submissions)

        self.assertEqual(list(solved), ["10A"])
        self.assertEqual(solved["10A"]["source"], "latest")
        self.assertEqual(solved["10A"]["timestamp"], 20)
        self.assertEqual(solved["10A"]["file"].as_posix(), "Codeforces/10_A_New_Name.cpp")

    def test_render_readme_includes_solution_count_and_valid_problem_url(self):
        solved = {
            "10A": {
                "contest_id": 10,
                "index": "A",
                "name": "A | Problem",
                "rating": 800,
                "tags": ["math"],
                "timestamp": 20,
                "file": None,
                "language": "C++",
            }
        }
        submissions = [
            {
                "verdict": "OK",
                "creationTimeSeconds": int(
                    datetime(2024, 1, 1, 12, tzinfo=timezone.utc).timestamp()
                ),
            },
            {
                "verdict": "WRONG_ANSWER",
                "creationTimeSeconds": int(
                    datetime(2024, 1, 2, 12, tzinfo=timezone.utc).timestamp()
                ),
            },
        ]

        readme = sync_codeforces.render_readme(
            "handle", solved, submissions, today=date(2024, 1, 2)
        )

        self.assertIn("| 1 | 1 | 1 | 1 days |", readme)
        self.assertIn("[10A - A \\| Problem](https://codeforces.com/contest/10/problem/A)", readme)
        self.assertIn("| 800 | math | - |", readme)
        self.assertIn("assets/codeforces-activity.svg", readme)
        self.assertIn("assets/codeforces-stats.svg", readme)
        self.assertIn("<details><summary>Browse all 1 solved problems</summary>", readme)
        self.assertIn("**Languages:** C++ (1)", readme)

    def test_activity_heatmap_counts_accepted_submissions_by_local_day(self):
        submissions = [
            {
                "verdict": "OK",
                "creationTimeSeconds": int(
                    datetime(2024, 1, 1, 20, tzinfo=timezone.utc).timestamp()
                ),
            },
            {
                "verdict": "OK",
                "creationTimeSeconds": int(
                    datetime(2024, 1, 1, 22, tzinfo=timezone.utc).timestamp()
                ),
            },
            {
                "verdict": "WRONG_ANSWER",
                "creationTimeSeconds": int(
                    datetime(2024, 1, 1, 22, tzinfo=timezone.utc).timestamp()
                ),
            },
        ]

        activity = sync_codeforces.collect_activity(submissions)
        svg = sync_codeforces.render_activity_heatmap(
            activity, today=date(2024, 1, 3)
        )

        self.assertEqual(activity, {date(2024, 1, 2): 2})
        self.assertIn("2024-01-02: 2 accepted", svg)
        self.assertIn("http://www.w3.org/2000/svg", svg)

    @patch("scripts.sync_codeforces.urllib.request.urlopen")
    def test_fetch_all_submissions_reads_multiple_pages(self, mock_urlopen):
        full_page = [{"verdict": "OK"}] * sync_codeforces.PAGE_SIZE
        last_page = [{"verdict": "OK"}]
        responses = [full_page, last_page]

        class Response:
            def __init__(self, result):
                self.result = result

            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

            def read(self):
                return json.dumps({"status": "OK", "result": self.result}).encode()

        mock_urlopen.side_effect = [Response(page) for page in responses]

        result = sync_codeforces.fetch_all_submissions("handle", "key", "secret")

        self.assertEqual(len(result), sync_codeforces.PAGE_SIZE + 1)
        self.assertEqual(mock_urlopen.call_count, 2)


if __name__ == "__main__":
    unittest.main()
