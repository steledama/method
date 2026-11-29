"""The canon's builders launched on another repo with `--root`.

The test repo has only `project.py` in `o3/view/`: the shape of an adopter
that does not copy the builders. It uses Pandoc and Prettier like the build.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CANON = Path(__file__).resolve().parents[1]
BUILD = CANON / "o3" / "view" / "build.py"

PROJECT = """CODE = "Prova"
LANGUAGE = "it"
ACCENT = "#123456"
DESCRIPTIONS = {"i1": "Catture del dominio di prova."}
DECK = None
DECK_BUILDER = None
LOCAL_CSS = []
EXCLUDED = []
"""

FILES = {
    "README.md": "# Repo di prova\n",
    "goal.md": "# Goal\n\nIntro.\n\n## Obiettivi runtime\n\n### 1. Primo\n\nTesto.\n",
    "world.md": "# World\n\nIntro.\n",
    "o1/plan.md": "# Plan\n\n## Direction\n\nToward the goal.\n\n## Tasks\n\n| Cycle | Obj. | Task | Dep. |\n| --- | --- | --- | --- |\n",
    "o2/tasks.md": "# Task\n",
    "o3/prescriptions.md": "# Prescriptions\n",
    "o3/view/project.py": PROJECT,
    "i1/perceptions.md": "# Perceptions\n",
    "i2/interpretations.md": "# Interpretazioni\n",
    "i3/verdicts.md": "# Verdetti\n",
}


def build(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(BUILD), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


@unittest.skipUnless(shutil.which("pandoc") and shutil.which("prettier"), "needs the toolchain")
class RootTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        for relative, text in FILES.items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_renders_the_given_repo_with_its_identity(self) -> None:
        result = build("--root", str(self.root))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        home = (self.root / "view" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Prova · Repo di prova", home)
        self.assertIn("Catture del dominio di prova.", home)
        theme = (self.root / "view" / "assets" / "theme.css").read_text(encoding="utf-8")
        self.assertIn("#123456", theme)
        self.assertTrue((self.root / "view" / "assets" / "page.css").exists())

    def test_provenance_declares_the_canon(self) -> None:
        out = Path(self.tmp.name) / "out"
        result = build(
            "--root", str(self.root), "--out", str(out), "--commit", "c" * 40, "--canon", "d" * 40
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('"canon": "' + "d" * 40, (out / "provenance.json").read_text("utf-8"))
        self.assertIn("method dddddddddddd", (out / "index.html").read_text("utf-8"))

    def test_stops_without_identity(self) -> None:
        (self.root / "o3" / "view" / "project.py").unlink()
        result = build("--root", str(self.root), "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("project.py", result.stderr)

    def test_a_copy_of_the_builders_beside_stops_the_build(self) -> None:
        (self.root / "o3" / "view" / "sources.py").write_text("", encoding="utf-8")
        result = build("--root", str(self.root), "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("sources.py", result.stderr)


if __name__ == "__main__":
    unittest.main()
