"""The exit from the deck: shared fragment, rendering and build check."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "o3" / "view"))

import project
import sources

URL = "https://cdn.jsdelivr.net/npm/reveal.js@5.1.0"


class FragmentTests(unittest.TestCase):
    def test_relative_link_and_alt_left_to_the_browser(self):
        fragment = sources.deck_exit()
        self.assertIn('href="index.html"', fragment)
        self.assertIn("keyboardCondition: (event) => !event.altKey", fragment)

    def test_label_in_the_repo_language(self):
        language = project.LANGUAGE
        self.addCleanup(setattr, project, "LANGUAGE", language)
        project.LANGUAGE = "it"
        self.assertIn("← viste", sources.deck_exit())
        project.LANGUAGE = "en"
        self.assertIn("← views", sources.deck_exit())

    def test_build_breaks_without_the_fragment(self):
        with self.assertRaises(SystemExit):
            sources.check_deck_exit("<html><body>domain builder</body></html>")
        sources.check_deck_exit(f"<html><body>{sources.deck_exit()}</body></html>")


@unittest.skipUnless(shutil.which("pandoc"), "pandoc missing")
class RevealPageTests(unittest.TestCase):
    def test_fragment_follows_initialization(self):
        with tempfile.TemporaryDirectory() as folder:
            page = sources.reveal_page(
                "# Title\n\n## Slide\n\nText.\n", "deck.md", "Deck", URL, Path(folder)
            )
        sources.check_deck_exit(page)
        self.assertLess(page.index("Reveal.initialize"), page.index(sources.deck_exit()))


if __name__ == "__main__":
    unittest.main()
