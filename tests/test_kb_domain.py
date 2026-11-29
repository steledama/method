"""`method`'s domain check: every `o3/` tool is in the index."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("kb_domain", ROOT / "o3" / "kb_domain.py")
kb_domain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kb_domain)


class RegisteredTools(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "o3" / "view").mkdir(parents=True)
        (self.root / "o3" / "__pycache__").mkdir()
        for name in ("one.py", "two.py", "kb_domain.py", "view/build.py"):
            (self.root / "o3" / name).write_text("", encoding="utf-8")

    def index(self, text: str) -> list[str]:
        (self.root / "o3" / "prescriptions.md").write_text(text, encoding="utf-8")
        return kb_domain.unregistered(self.root)

    def test_all_registered(self) -> None:
        self.assertEqual(self.index("`one.py` `two.py check` `view/` `build.py`"), [])

    def test_missing_script_and_folder(self) -> None:
        self.assertEqual(self.index("`one.py` and build.py"), ["two.py", "view/build.py", "view/"])

    def test_a_longer_name_does_not_count(self) -> None:
        self.assertEqual(self.index("`one.py` `two.pyc` `view/` `build.py`"), ["two.py"])

    def test_the_repo_has_no_tools_outside_the_index(self) -> None:
        self.assertEqual(kb_domain.audit(ROOT, None), {next(iter(kb_domain.audit(ROOT, None))): []})


if __name__ == "__main__":
    unittest.main()
