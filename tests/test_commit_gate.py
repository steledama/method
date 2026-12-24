"""Contracts of the /commit gate: trailers and checks of the profile."""

import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "commit_gate", Path(__file__).resolve().parents[1] / "o3" / "commit_gate.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class TrailerTests(unittest.TestCase):
    def test_agreed_is_enough_and_impact_belongs_to_agent(self):
        self.assertEqual(MODULE.trailer_errors([("Autonomy", "agreed")]), [])
        self.assertTrue(MODULE.trailer_errors([]))
        self.assertTrue(MODULE.trailer_errors([("Autonomy", "agreed"), ("Impact", "medium")]))

    def test_agent_needs_impact_and_reason(self):
        ok = [("Autonomy", "agent"), ("Impact", "medium"), ("Impact-reason", "x")]
        self.assertEqual(MODULE.trailer_errors(ok), [])
        self.assertTrue(MODULE.trailer_errors(ok[:2]))
        self.assertTrue(MODULE.trailer_errors([("Autonomy", "agent"), ("Impact", "strong")]))

    def test_outcomes_next_task_and_attribution(self):
        base = [("Autonomy", "agreed")]
        self.assertEqual(
            MODULE.trailer_errors([*base, ("Outcomes", "plan=matter perform=empty")]), []
        )
        self.assertTrue(MODULE.trailer_errors([*base, ("Outcomes", "plan=done")]))
        self.assertTrue(MODULE.trailer_errors([*base, ("Next", "Task")]))
        self.assertEqual(
            MODULE.trailer_errors([*base, ("Next", "Task (changed, was Other; source)")]), []
        )
        self.assertEqual(MODULE.trailer_errors([*base, ("Next", "none (empty queue)")]), [])
        for reasoned in ("Task (confirmed; review)", "Task (confirmed: review)"):
            self.assertIn(
                "(confirmed) takes no reason",
                MODULE.trailer_errors([*base, ("Next", reasoned)])[0],
            )
        self.assertTrue(MODULE.trailer_errors([*base, ("Co-Authored-By", "Someone")]))


class NextTests(unittest.TestCase):
    PLAN = """# Plan

| Cycle | Obj. | Task    | Dep.    |
| ----- | ---- | ------- | ------- |
| dev   | 1    | Waiting | w1      |
| dev   | S    | First   | —       |
| dev   | S    | Other   | —       |
| dev   | S    | After   | ↳ First |

`w1` = wait.
"""

    def warnings(self, next_, plan=PLAN):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            if plan is not None:
                (root / "o1").mkdir()
                (root / "o1" / "plan.md").write_text(plan, encoding="utf-8")
            return MODULE.next_warnings([("Next", next_)], root)

    def test_first_ready_row_is_the_head(self):
        self.assertEqual(MODULE.first_ready(self.PLAN), "First")
        self.assertEqual(self.warnings("First (confirmed)"), [])
        self.assertEqual(self.warnings("First (changed, was Other; closed)"), [])

    def test_linked_task_cell_counts_as_its_text(self):
        plan = self.PLAN.replace("| First   |", "| [First](../o2/first.md) |", 1)
        self.assertEqual(MODULE.first_ready(plan), "First")
        self.assertEqual(self.warnings("First (confirmed)", plan=plan), [])

    def test_skipping_the_head_warns(self):
        self.assertIn("skips", self.warnings("Other (confirmed)")[0])
        self.assertTrue(
            self.warnings(
                "First (confirmed)", plan=self.PLAN.replace("| —       |", "| p1      |", 1)
            )
        )

    def test_none_and_missing_plan_are_silent(self):
        self.assertEqual(self.warnings("none (empty queue)"), [])
        self.assertEqual(self.warnings("Other (confirmed)", plan=None), [])

    def test_none_mixed_with_other_forms_warns(self):
        for mixed in ("none (confirmed; review)", "none (changed, was First; source)"):
            self.assertIn("mixes the forms", self.warnings(mixed)[0])
            self.assertIn("mixes the forms", self.warnings(mixed, plan=None)[0])

    def test_next_task_outside_the_plan_warns(self):
        self.assertIn("none (<reason>)", self.warnings("no open task (confirmed)")[0])


class BeforeTests(unittest.TestCase):
    def test_checks_run_when_due_and_fail_on_declared_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "o3").mkdir()
            (root / "o3" / "commit_gate.toml").write_text(
                "[[check]]\n"
                'command = ["python3", "-c", "print(\'- 2 structural problems\')"]\n'
                "fails_if = '^- [1-9]\\d* structural'\n"
                "[[check]]\n"
                'when = "kb/*"\n'
                'command = ["python3", "-c", "raise SystemExit(1)"]\n',
                encoding="utf-8",
            )
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = MODULE.before(root)
        self.assertEqual(result, 1)
        self.assertIn("FAILED", output.getvalue())
        self.assertIn("not due (kb/* unchanged)", output.getvalue())

    def test_missing_check_command_fails_without_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "o3").mkdir()
            (root / "o3" / "commit_gate.toml").write_text(
                '[[check]]\ncommand = ["command-that-does-not-exist-xyz"]\n', encoding="utf-8"
            )
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = MODULE.before(root)
        self.assertEqual(result, 1)
        self.assertIn("not available, FAILED", output.getvalue())


FORMATTER = (
    "[[formatter]]\n"
    'glob = "*.md"\n'
    'command = ["python3", "-c", '
    "\"import sys; [open(f, 'a').write('F') for f in sys.argv[1:]]\"]\n"
)


class ScopeTests(unittest.TestCase):
    """The gate does not write on the files of another session."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / "o3").mkdir()
        (self.root / "o3" / "commit_gate.toml").write_text(FORMATTER, encoding="utf-8")
        git = ["git", "-C", str(self.root), "-c", "user.name=P", "-c", "user.email=p@example.org"]
        subprocess.run([*git, "add", "-A"], check=True)
        subprocess.run([*git, "commit", "-q", "-m", "profile"], check=True)
        (self.root / "mine.md").write_bytes(b"mine\n")
        environment = patch.dict(os.environ)
        environment.start()
        self.addCleanup(environment.stop)
        os.environ.pop("GIT_REFLOG_ACTION", None)

    def before(self, scope=None):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = MODULE.before(self.root, scope)
        return result, output.getvalue()

    def check(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return MODULE.check(self.root)

    def test_foreign_file_stops_without_writing(self):
        (self.root / "theirs.md").write_bytes(b"theirs\n")
        result, output = self.before(["mine.md"])
        self.assertEqual(result, MODULE.OUT_OF_SCOPE)
        self.assertIn("theirs.md", output)
        self.assertEqual((self.root / "theirs.md").read_bytes(), b"theirs\n")
        self.assertEqual((self.root / "mine.md").read_bytes(), b"mine\n")

    def test_scope_only_behaves_as_before(self):
        result, _ = self.before(["./mine.md"])
        self.assertEqual(result, 0)
        self.assertEqual((self.root / "mine.md").read_text(), "mine\nF")

    def test_scope_accepts_globs(self):
        (self.root / "i1").mkdir()
        (self.root / "i1" / "note.md").write_text("n\n", encoding="utf-8")
        self.assertEqual(self.before(["mine.md", "i1/*"])[0], 0)

    def test_without_scope_everything_is_formatted(self):
        (self.root / "other.md").write_text("a\n", encoding="utf-8")
        self.assertEqual(self.before()[0], 0)
        self.assertEqual((self.root / "other.md").read_text(), "a\nF")

    def test_fingerprint_sees_a_file_changed_or_appeared_after_the_gate(self):
        self.assertEqual(self.before(["mine.md"])[0], 0)
        self.assertEqual(self.check(), 0)
        (self.root / "theirs.md").write_text("theirs\n", encoding="utf-8")
        self.assertEqual(self.check(), MODULE.OUT_OF_SCOPE)
        (self.root / "theirs.md").unlink()
        self.assertEqual(self.check(), 0)
        (self.root / "mine.md").write_text("changed\n", encoding="utf-8")
        self.assertEqual(self.check(), MODULE.OUT_OF_SCOPE)

    def test_check_without_fingerprint(self):
        self.assertEqual(self.check(), MODULE.OUT_OF_SCOPE)


class ScopeEntryTests(unittest.TestCase):
    def test_directory_glob_and_exact_path(self):
        self.assertTrue(MODULE.in_scope("o3/skills/eval.md", ["o3/skills"]))
        self.assertTrue(MODULE.in_scope("o3/skills/eval.md", ["o3/skills/"]))
        self.assertTrue(MODULE.in_scope("o3/skills/eval.md", ["o3/skills/*.md"]))
        self.assertTrue(MODULE.in_scope("goal.md", ["goal.md"]))
        self.assertFalse(MODULE.in_scope("o3/skillsx/a.md", ["o3/skills"]))
        self.assertFalse(MODULE.in_scope("o3/view/build.py", ["o3/skills"]))


if __name__ == "__main__":
    unittest.main()


class TouchedWaitTests(unittest.TestCase):
    """A change that names what a wait's arrival depends on is shown at the gate."""

    PLAN = (
        "## Tasks\n\n"
        "| Cycle | Obj. | Task    | Dep. |\n"
        "| ----- | ---- | ------- | ---- |\n"
        "| dev   | S    | Channel | w1   |\n\n"
        "- `w1` — cause. arrival: an issue; from: tt-sviluppo; by: 2027-01-31\n"
    )

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / "o1").mkdir()
        (self.root / "o1" / "plan.md").write_text(self.PLAN, encoding="utf-8")
        (self.root / "world.md").write_text("Work adopters open issues.\n", encoding="utf-8")
        self.git = ["git", "-C", str(self.root), "-c", "user.name=P", "-c", "user.email=p@e.org"]
        subprocess.run([*self.git, "add", "-A"], check=True)
        subprocess.run([*self.git, "commit", "-q", "-m", "plan"], check=True)

    def test_a_decision_naming_the_source_is_shown(self):
        (self.root / "world.md").write_text(
            "Work adopters open issues.\ntt-sviluppo writes to main directly.\n",
            encoding="utf-8",
        )
        found = MODULE.touched_waits(self.root)
        self.assertEqual(len(found), 1)
        self.assertIn("w1 (Channel) depends on tt-sviluppo", found[0])
        self.assertIn("world.md", found[0])

    def test_a_removed_line_counts_and_case_is_ignored(self):
        (self.root / "world.md").write_text("Nobody.\n", encoding="utf-8")
        subprocess.run([*self.git, "commit", "-qam", "x"], check=True)
        (self.root / "world.md").write_text("TT-Sviluppo is gone.\n", encoding="utf-8")
        subprocess.run([*self.git, "commit", "-qam", "y"], check=True)
        (self.root / "world.md").write_text("Nobody.\n", encoding="utf-8")
        self.assertEqual(len(MODULE.touched_waits(self.root)), 1)

    def test_untracked_file_counts_and_the_plan_does_not(self):
        (self.root / "o1" / "plan.md").write_text(
            self.PLAN + "- note on tt-sviluppo\n", encoding="utf-8"
        )
        self.assertEqual(MODULE.touched_waits(self.root), [])
        (self.root / "decision.md").write_text("tt-sviluppo moves.\n", encoding="utf-8")
        self.assertIn("decision.md", MODULE.touched_waits(self.root)[0])

    def test_a_longer_word_is_not_a_match(self):
        (self.root / "world.md").write_text("tt-sviluppo-old repo.\n", encoding="utf-8")
        self.assertEqual(MODULE.touched_waits(self.root), [])
