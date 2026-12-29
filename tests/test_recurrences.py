"""Contract of the `## Recurrences` section of the plan (`kb/recurrence.md`)."""

import sys
import tempfile
import unittest
from pathlib import Path

BUILDERS = Path(__file__).resolve().parents[1] / "o3" / "view"
sys.path.insert(0, str(BUILDERS))

import sources

TASKS = """# Plan

## Tasks

| Cycle | Obj. | Task | Dep. |
| ----- | ---- | ---- | ---- |
| dev | 1 | First | — |

## Recurrences

| Next | Cadence | Executor | Obj. | Recurrence |
| ---- | ------- | -------- | ---- | ---------- |
"""


class RecurrenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "o1").mkdir()
        (self.root / "o3").mkdir()
        (self.root / "o3" / "p.md").write_text("procedure\n", encoding="utf-8")
        (self.root / "goal.md").write_text("### 1. An objective\n", encoding="utf-8")

    def write(self, *rows):
        text = TASKS + "".join(f"| {row} |\n" for row in rows)
        (self.root / "o1" / "plan.md").write_text(text, encoding="utf-8")

    def errors(self, *rows):
        self.write(*rows)
        return sources._check_recurrences(self.root)

    def test_task_table_ignores_the_recurrence_table(self):
        self.write("2027-11 | yearly | session | 1 | [Seed](../o3/p.md)")
        self.assertEqual([row.task for row in sources.parse_plan(self.root)], ["First"])

    def test_valid_forms(self):
        self.assertEqual(
            self.errors(
                "2027-11 | yearly | session | 1 | [Seed](../o3/p.md)",
                "2027-03 | yearly | task | 1 | [Taxes](../o3/p.md#steps)",
                "by 2027-08-10 | yearly | session | 1 | [Insurance](../o3/p.md)",
                "config | daily | scheduler | 1 | [Cycle](../o3/p.md)",
            ),
            [],
        )

    def test_indicative_tilde_is_refused(self):
        errors = self.errors("~2027-11 | yearly | session | 1 | [Seed](../o3/p.md)")
        self.assertIn("not recognized", errors[0])

    def test_unknown_cadence_and_executor(self):
        errors = self.errors("2027-11 | now and then | custodian | 1 | [Seed](../o3/p.md)")
        self.assertEqual(len(errors), 2)

    def test_config_only_with_scheduler(self):
        self.assertIn(
            "go together", self.errors("config | yearly | session | 1 | [Seed](../o3/p.md)")[0]
        )
        self.assertIn(
            "go together", self.errors("2027-11 | yearly | scheduler | 1 | [Seed](../o3/p.md)")[0]
        )

    def test_task_row_refuses_by(self):
        errors = self.errors("by 2027-03 | yearly | task | 1 | [R](../o3/p.md)")
        self.assertIn("does not carry `by`", errors[0])

    def test_objective_is_required(self):
        self.assertIn("empty", self.errors("2027-11 | yearly | session |  | [Seed](../o3/p.md)")[0])
        self.assertIn(
            "missing", self.errors("2027-11 | yearly | session | 9 | [Seed](../o3/p.md)")[0]
        )

    def test_procedure_is_required_and_must_exist(self):
        self.assertIn("without a link", self.errors("2027-11 | yearly | session | 1 | Seed")[0])
        self.assertIn(
            "does not exist", self.errors("2027-11 | yearly | session | 1 | [S](../o3/no.md)")[0]
        )


if __name__ == "__main__":
    unittest.main()
