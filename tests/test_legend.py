"""Contract of the plan legend: `w`/`p` indexes of `Dep.` against the glosses."""

import sys
import tempfile
import unittest
from pathlib import Path

BUILDERS = Path(__file__).resolve().parents[1] / "o3" / "view"
sys.path.insert(0, str(BUILDERS))

import sources

TABLE = """# Plan

| Cycle | Obj. | Task | Dep. |
| ----- | ---- | ---- | ---- |
| dev | 1 | First | w1 |
| dev | 1 | Second | p2, #1 |
| dev | 1 | Third | — |

"""


class LegendTests(unittest.TestCase):
    def errors(self, legend):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "o1").mkdir()
            (root / "o1" / "plan.md").write_text(TABLE + legend, encoding="utf-8")
            return sources._check_legenda(root, sources.parse_plan(root))

    def test_spellings_in_use_are_read(self):
        self.assertEqual(self.errors("- `w1` — cause\n- p2 → pause\n"), [])
        self.assertEqual(self.errors("- **w1 · First** — cause\n- p2! — pause\n"), [])

    def test_gloss_without_row_is_an_orphan(self):
        errors = self.errors("- w1 — cause\n- p2 — pause\n- w3 — closed task\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("w3 without a row", errors[0])

    def test_index_without_gloss_is_reported(self):
        errors = self.errors("- w1 — cause\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("p2 in Dep. of «Second» without gloss", errors[0])


if __name__ == "__main__":
    unittest.main()
