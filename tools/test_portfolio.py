import tempfile
import unittest
import xml.dom.minidom
from pathlib import Path
from unittest import mock

import portfolio as p


def repo(**over):
    return {"name": "sample-api", "html_url": "https://github.com/x/sample-api", "description": None, "language": "Python", "homepage": "",
            "license": None, "pushed_at": "2025-01-02T00:00:00Z", "fork": False, "stargazers_count": 0, **over}


class Analysis(unittest.TestCase):
    def test_template_readme_does_not_count_as_documentation(self):
        row = p.analyse(repo(), ["README.md", "a.py"], "This template provides a minimal setup " * 40, "")
        self.assertIn("README is an unedited template", row["gaps"])
        self.assertNotIn("own README", row["score_parts"])

    def test_committed_env_and_packages_are_flagged_and_cost_points(self):
        row = p.analyse(repo(), ["config/config.env", "venv/x.py", "app.py"], "", "fastapi==0.1")
        self.assertIn("environment file committed", row["gaps"])
        self.assertIn("installed packages committed", row["gaps"])
        self.assertLess(row["score"], 0)

    def test_example_env_is_not_a_secret(self):
        self.assertNotIn("environment file committed", p.analyse(repo(), [".env.example", "app.py"], "", "")["gaps"])

    def test_stack_matches_whole_names_only(self):
        self.assertEqual(p.stack_of("fastapi==0.1\nsqlalchemy\n"), ["fastapi", "sqlalchemy"])
        self.assertNotIn("react", p.stack_of('"react-scripts-x": 1'.replace("react-", "preact-")))


class Drafts(unittest.TestCase):
    def test_missing_description_is_asked_for_not_invented(self):
        row = p.analyse(repo(), ["app.py"], "", "")
        self.assertIn("[Write one sentence", p.plain_summary(row))


class Rendering(unittest.TestCase):
    def test_graphics_are_valid_xml_with_the_real_numbers(self):
        out = p.stats_svg({"public_repos": 3, "followers": 2}, [repo(), repo(language="C<>&")], 59, "01 Jan 2026")
        xml.dom.minidom.parseString(out)
        self.assertIn(">59<", out)

    def test_changed_contribution_page_is_refused(self):
        with mock.patch.object(p, "fetch", return_value="<html></html>"), self.assertRaises(ValueError):
            p.contributions()

    def test_nothing_is_written_without_a_yes(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(p, "ROOT", Path(d)), mock.patch("builtins.input", return_value=""):
            target = Path(d) / "x.svg"
            p.confirm_write(target, "new", yes=False)
            self.assertFalse(target.exists())

    def test_activity_lists_featured_repositories_only(self):
        with mock.patch.object(p, "FEATURED", ["sample-api"]):
            self.assertNotIn("private-thing", p.activity([repo(), repo(name="private-thing")]))


if __name__ == "__main__":
    unittest.main()
