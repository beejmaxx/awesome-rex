import importlib.util
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("maintain", SCRIPTS / "maintain-links.py")
maintain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maintain)

BADGE = "![Stars](https://img.shields.io/github/stars/{}?style=social)"
LINES = [
    "## Tools",
    "",
    "- [kept](https://github.com/a/kept) " + BADGE.format("a/kept") + " - Stays.",
    "- [moved](https://github.com/old/name) " + BADGE.format("old/name") + " - Renamed. ([demo](https://github.com/old/name/blob/main/d.gif))",
    "- [gone](https://github.com/b/gone) " + BADGE.format("b/gone") + " - Deleted.",
    "- [sub](https://github.com/c/dots/tree/main/tool) - In a subdirectory.",
    "- [unknown](https://github.com/d/flaky) " + BADGE.format("d/flaky") + " - Lookup errored.",
    "- [site](https://example.com) - Elsewhere.",
]
CURRENT = {"a/kept": "a/kept", "old/name": "new/place", "b/gone": None, "c/dots": "c/dots"}


class MaintainTests(unittest.TestCase):
    def test_renames_update_every_github_url_and_deletions_are_removed(self):
        lines, renamed, removed, held = maintain.repair(list(LINES), CURRENT, max_removals=3)
        moved = next(l for l in lines if l.startswith("- [moved]"))
        self.assertIn("(https://github.com/new/place)", moved)
        self.assertIn("github.com/new/place/blob/main/d.gif", moved)
        self.assertIn(") " + BADGE.format("new/place") + " - Renamed.", moved)
        self.assertNotIn("old/name", moved)
        self.assertFalse(any(l.startswith("- [gone]") for l in lines))
        self.assertEqual((renamed, removed, held), (["moved: old/name -> new/place"], ["gone"], []))
        self.assertIn(LINES[6], lines, "entries whose lookup errored are untouched")
        self.assertIn(LINES[5], lines)

    def test_safety_limit_holds_mass_deletions(self):
        current = {"a/kept": None, "old/name": None, "b/gone": None}
        lines, _, removed, held = maintain.repair(list(LINES), current, max_removals=2)
        self.assertEqual(removed, [])
        self.assertEqual(held, ["kept", "moved", "gone"])
        self.assertEqual(len(lines), len(LINES))

    def test_lookup_separates_not_found_from_errors(self):
        class Result:
            stdout = ('{"data": {"r0": {"nameWithOwner": "new/place", "isArchived": true}, "r1": null, "r2": null},'
                      ' "errors": [{"type": "NOT_FOUND", "path": ["r1"]}, {"type": "RATE_LIMITED", "path": ["r2"]}]}')
            stderr = ""
        with patch.object(maintain.subprocess, "run", return_value=Result()):
            self.assertEqual(maintain.lookup(["old/name", "b/gone", "d/flaky"]),
                             ({"old/name": "new/place", "b/gone": None}, {"new/place"}))

    def test_archived_repo_with_section_link_is_reported_and_kept(self):
        with TemporaryDirectory() as tmp:
            readme = Path(tmp, "README.md")
            entry = "- [tool](https://github.com/a/tool#rex) - Opens a Rex pane.\n"
            readme.write_text(entry)
            output = StringIO()
            with patch.object(maintain.sys, "argv", ["maintain-links", "--readme", str(readme)]), \
                 patch.object(maintain, "lookup", return_value=({"a/tool": "a/tool"}, {"a/tool"})) as lookup, \
                 patch.dict(maintain.os.environ, {"GITHUB_STEP_SUMMARY": str(Path(tmp, "summary"))}), \
                 redirect_stdout(output):
                self.assertEqual(maintain.main(), 0)
            lookup.assert_called_once_with(["a/tool"])
            self.assertIn("Archived (review): https://github.com/a/tool", Path(tmp, "summary").read_text())
            self.assertEqual(readme.read_text(), entry)


if __name__ == "__main__":
    unittest.main()
