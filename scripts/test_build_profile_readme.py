#!/usr/bin/env python3
"""Tests of the page that build_profile_readme.py writes, and of the one that is committed.

The script runs in a copy, with made-up answers in place of GitHub's and GitLab's, so nothing is
sent and no file here changes. Run: python3 scripts/test_build_profile_readme.py
"""
import contextlib
import importlib.util
import io
import pathlib
import shutil
import tempfile
import unittest
import urllib.error
import urllib.parse
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent

# The two lines that every XNS page gives for Claude Code.
INSTALL = ["claude plugin marketplace add xns-cloud/xns-plugin", "claude plugin install xns-relayer@xns"]
INSTALL_CELL = "<br>".join(f"`{line}`" for line in INSTALL)

# The public repos in no order of use, and if GitLab has each of them. `.github` has no description.
REPOS = {".github": False, "langchain-xns": False, "relayer-mcp": True, "relayer-quickstart": True,
         "xns-agent-plugin": True, "xns-ai-cookbooks": False, "xns-cli": True, "xns-plugin": False,
         "xns-storage-plugin": True}


def made_up_json(url, token=None):
    parts = urllib.parse.urlsplit(url)
    if parts.hostname == "api.github.com":
        if urllib.parse.parse_qs(parts.query)["page"] != ["1"]:
            return []
        return [{"name": name, "private": False, "archived": False,
                 "description": None if name == ".github" else f"What {name} is."} for name in REPOS]
    name = urllib.parse.unquote(parts.path).rsplit("/", 1)[1]
    if not REPOS[name]:
        raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
    return {"visibility": "public", "web_url": f"https://gitlab.com/scpcorp/{name}"}


def built_page():
    """The page the script writes in a copy of this repo. A request to anywhere fails the test."""
    with tempfile.TemporaryDirectory() as folder:
        copy = pathlib.Path(folder)
        for part in ("profile", "scripts"):
            shutil.copytree(ROOT / part, copy / part)
        spec = importlib.util.spec_from_file_location("built", copy / "scripts" / "build_profile_readme.py")
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        with mock.patch.object(script, "get_json", made_up_json), \
             mock.patch("urllib.request.urlopen", side_effect=AssertionError("a request was sent")), \
             contextlib.redirect_stdout(io.StringIO()):
            script.main()
        return (copy / "profile" / "README.md").read_text(encoding="utf-8")


def repo_rows(page):
    """The cells of each row of the repository table: name, what it is, install, source."""
    table = page.split("| Repository |", 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    return [[cell.strip() for cell in row.strip("|").split("|")] for row in table]


class ProfilePage(unittest.TestCase):
    def check(self, page):
        rows = repo_rows(page)
        self.assertTrue(rows[1][0].startswith("[xns-plugin]("), f"the second row is {rows[1][0]}")
        self.assertEqual(rows[1][2], INSTALL_CELL)
        self.assertNotIn("xns-storage", page)
        self.assertNotIn("_no description", page)

    def test_the_script_lists_the_new_plugin_second_and_the_older_one_nowhere(self):
        page = built_page()
        self.check(page)
        self.assertEqual(len(repo_rows(page)), len(REPOS) - 2)

    def test_the_committed_page_is_rebuilt(self):
        self.check((ROOT / "profile" / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
