"""Contract of the check of deadlines and recurrences (`kb/recurrence.md`)."""

import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "o3" / "view"))

import sources

SPEC = importlib.util.spec_from_file_location("deadlines", ROOT / "o3" / "deadlines.py")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

PROFILE = MODULE.Profile()
TODAY = date(2026, 11, 8)


def recurrences(*rows):
    body = "\n".join(rows)
    return (
        "## Recurrences\n\n"
        "| Next | Cadence | Executor | Obj. | Recurrence |\n"
        "| ---- | ------- | -------- | ---- | ---------- |\n"
        f"{body}\n"
    )


class SharedGrammarTests(unittest.TestCase):
    def test_cadences_and_legend_match_the_views(self):
        self.assertEqual(set(MODULE.CADENCES), sources._CADENCES)
        self.assertEqual(MODULE.LEGEND.pattern, sources._LEGEND_ENTRY.pattern)

    def test_next_matches_the_views(self):
        for case in ["2027-11", "2026-12-01", "by 2027-08-10", "config", "2027-1", "~2027-01"]:
            with self.subTest(case):
                self.assertEqual(
                    bool(MODULE.NEXT.fullmatch(case)),
                    bool(sources._NEXT.fullmatch(case)),
                )


class DeadlineTests(unittest.TestCase):
    def test_every_entry_is_a_date_or_a_finding(self):
        text = (
            "## Deadlines\n\n"
            "Introduction in prose, which is not an entry.\n\n"
            "- **2026-11-01** — full date.\n"
            "- **by 2026-11-02** — with by.\n"
            "- **2 November 2026** — unreadable.\n"
            "- 2026-11-03 — without bold.\n"
            "- 2026-11-04 → with the arrow.\n"
            "- **~2026-11-05** — with the marker the canon excludes.\n"
            "- **2027-13** — impossible month.\n"
            "- **2028-03-1** — truncated day.\n"
            "- daily export without a date\n"
        )
        entries, findings = MODULE.read_deadlines(text, PROFILE)
        self.assertEqual(
            [entry.date for entry in entries],
            [date(2026, 11, 1), date(2026, 11, 2), date(2026, 11, 3), date(2026, 11, 4)],
        )
        self.assertEqual(len(entries) + len(findings), 9)
        self.assertTrue(all(kind == "UNRECOGNIZED_ROW" for kind, _ in findings))
        self.assertIn("- **2 November 2026** — unreadable.", [line for _, line in findings])

    def test_continuations_and_note_in_bold(self):
        text = "## Deadlines\n\n- **2027-08-02 (yearly)** — Renewal\n  of the policy.\n"
        entries, findings = MODULE.read_deadlines(text, PROFILE)
        self.assertEqual(entries[0].text, "Renewal of the policy.")
        self.assertEqual(findings, [])

    def test_month_only_counts_as_its_last_day(self):
        entries, _ = MODULE.read_deadlines("## Deadlines\n\n- **2028-02** — Tax.\n", PROFILE)
        self.assertEqual(entries[0].date, date(2028, 2, 29))
        self.assertEqual(entries[0].state(date(2028, 2, 15), 45), "14 days")
        self.assertFalse(entries[0].expired(date(2028, 2, 29), 45))
        self.assertTrue(entries[0].expired(date(2028, 3, 1), 45))

    def test_every_past_date_is_expired_even_without_by(self):
        entries, _ = MODULE.read_deadlines("## Deadlines\n\n- **2026-11-01** — Meeting.\n", PROFILE)
        self.assertEqual(entries[0].state(TODAY, 45), "EXPIRED")
        self.assertTrue(entries[0].expired(TODAY, 45))

    def test_out_of_order_is_a_finding_and_the_entry_stays(self):
        text = "## Deadlines\n\n- **2026-12-01** — After.\n- **2026-11-20** — Before.\n"
        entries, findings = MODULE.read_deadlines(text, PROFILE)
        self.assertEqual(len(entries), 2)
        self.assertEqual([kind for kind, _ in findings], ["OUT_OF_ORDER"])

    def test_closing_markers_of_the_profile(self):
        profile = MODULE.Profile(closing_markers=("done",))
        entries, _ = MODULE.read_deadlines(
            "## Deadlines\n\n- **2026-11-01** — Finished: **Done**.\n", profile
        )
        self.assertEqual(entries[0].state(TODAY, 45), "CLOSED_TO_ARCHIVE")


class RecurrenceTests(unittest.TestCase):
    def entry(self, row):
        entries, findings, _ = MODULE.read_recurrences(recurrences(row))
        self.assertEqual(findings, [])
        return entries[0]

    def test_config_counted_without_date(self):
        entries, findings, config = MODULE.read_recurrences(
            recurrences("| config | daily | scheduler | S | [Cycle](a) |")
        )
        self.assertEqual((entries, findings, config), ([], [], 1))

    def test_unreadable_rows_are_findings(self):
        _, findings, _ = MODULE.read_recurrences(
            recurrences(
                "| whenever | yearly | session | 4 | [Vague](a) |",
                "| 2027-05 | now and then | session | 4 | [Cadence](a) |",
                "| 2027-13 | yearly | session | 4 | [Month](a) |",
                "| 2027-05 | yearly | session |",
            )
        )
        self.assertEqual(len(findings), 4)

    def test_due_then_skipped_without_touching_the_exit(self):
        entry = self.entry("| 2026-12-05 | monthly | session | 3 | [Finances](a) |")
        self.assertEqual(entry.text, "Finances (monthly, session)")
        self.assertEqual(entry.state(date(2026, 12, 1), 45), "4 days")
        self.assertEqual(entry.state(date(2026, 12, 5), 45), "due")
        self.assertEqual(entry.state(date(2027, 1, 5), 45), "due")
        self.assertEqual(entry.state(date(2027, 1, 6), 45), "skipped (1)")
        self.assertEqual(entry.state(date(2027, 2, 6), 45), "skipped (2)")
        self.assertFalse(entry.expired(date(2027, 2, 6), 45))

    def test_past_by_is_expired(self):
        entry = self.entry("| by 2027-01 | yearly | session | 1 | [Tax](a) |")
        self.assertFalse(entry.expired(date(2027, 1, 31), 45))
        self.assertEqual(entry.state(date(2027, 2, 1), 45), "EXPIRED; due")
        self.assertTrue(entry.expired(date(2027, 2, 1), 45))

    def test_month_only_stays_at_month_end_along_the_cadence(self):
        entry = self.entry("| 2026-11 | monthly | session | 1 | [Round](a) |")
        self.assertEqual(entry.state(date(2026, 12, 31), 45), "due")
        self.assertEqual(entry.state(date(2027, 1, 1), 45), "skipped (1)")

    def test_day_capped_to_the_month_of_arrival(self):
        entry = self.entry("| 2027-01-31 | monthly | session | 1 | [Round](a) |")
        self.assertEqual(entry.state(date(2027, 2, 28), 45), "due")
        self.assertEqual(entry.state(date(2027, 3, 1), 45), "skipped (1)")


class WaitTests(unittest.TestCase):
    PLAN = (
        "## Tasks\n\n"
        "| Cycle | Obj. | Task   | Dep. |\n"
        "| ----- | ---- | ------ | ---- |\n"
        "| dev   | S    | First  | w1!  |\n"
        "| dev   | S    | Second | p2   |\n"
        "| dev   | S    | Third  | —    |\n\n"
        "- `w<n>` — wait of the world, definition of the legend.\n"
        "- `w1` — cause. Wake-up: arrival: outcome, via email; by:\n"
        "  2026-11-07.\n"
        "- **p2 · Second** — pause; by: 2026-11.\n"
        "- `w3` — without wake-up; by: 2027-01.\n"
        "- `p4` — without term.\n"
        "- `p5` — broken term; by: 2026-13.\n"
    )

    def test_windows_read_the_columns_by_name(self):
        self.assertEqual(MODULE.windows(self.PLAN), [("w1!", "First")])

    def test_both_legend_forms_and_continuations(self):
        found = {wait.index: wait for wait in MODULE.waits(self.PLAN)}
        self.assertEqual(set(found), {"w1", "p2", "w3", "p4", "p5"})
        self.assertEqual(found["w1"].by, date(2026, 11, 7))
        self.assertEqual(found["w1"].task, "First")

    def test_by_in_bold_is_valid(self):
        found = MODULE.waits("- p1 → cause. **by:**\n  2026-11-12 → `o2/a.md`.\n")
        self.assertEqual(found[0].by, date(2026, 11, 12))
        self.assertIsNone(found[0].finding())

    def test_by_with_month_only_counts_as_the_last_day(self):
        found = {wait.index: wait for wait in MODULE.waits(self.PLAN)}
        self.assertEqual(found["p2"].by, date(2026, 11, 30))

    def test_gloss_findings(self):
        found = {wait.index: wait for wait in MODULE.waits(self.PLAN)}
        self.assertEqual(found["w3"].finding(), "NO_PROBE_OR_ARRIVAL")
        self.assertEqual(found["p4"].finding(), "NO_BY")
        self.assertEqual(found["p5"].finding(), "INVALID_BY")

    def test_review_only_past_the_term_and_never_expired(self):
        output, expired = MODULE.report(self.PLAN, PROFILE, date(2026, 11, 7), 45)
        self.assertNotIn("REVIEW", output)
        output, expired = MODULE.report(self.PLAN, PROFILE, TODAY, 45)
        self.assertIn("REVIEW — w1 — by 2026-11-07 — First", output)
        self.assertNotIn("REVIEW — p2", output)
        self.assertFalse(expired)

    def test_upcoming_by_enters_the_chain_without_expiring(self):
        output, expired = MODULE.report(self.PLAN, PROFILE, date(2026, 11, 5), 45)
        self.assertIn("- review in 2 days — 2026-11-07 — w1 · First", output)
        self.assertIn("- review in 25 days — 2026-11-30 — p2 · Second", output)
        self.assertNotIn("2027-01-31", output)
        self.assertFalse(expired)

    def test_by_of_today_is_in_the_chain_and_not_yet_a_past_review(self):
        output, _ = MODULE.report(self.PLAN, PROFILE, date(2026, 11, 7), 45)
        self.assertIn("- review today — 2026-11-07 — w1 · First", output)
        self.assertNotIn("REVIEW — w1", output)

    def test_upcoming_by_follows_the_chronological_order(self):
        plan = self.PLAN + "\n## Deadlines\n\n- **2026-11-20** — World.\n"
        output, _ = MODULE.report(plan, PROFILE, date(2026, 11, 5), 45)
        self.assertLess(output.index("w1 · First"), output.index("World"))
        self.assertLess(output.index("World"), output.index("p2 · Second"))

    def test_windows_printed_without_a_distance_condition(self):
        output, _ = MODULE.report(self.PLAN, PROFILE, date(2030, 1, 1), 1)
        self.assertIn("- w1! — First", output)


class SourceAndArrivalTests(unittest.TestCase):
    """`from:` names what an arrival depends on; arrivals are listed for perceive."""

    PLAN = (
        "## Tasks\n\n"
        "| Cycle | Obj. | Task   | Dep. |\n"
        "| ----- | ---- | ------ | ---- |\n"
        "| dev   | S    | First  | w1   |\n"
        "| dev   | S    | Second | w2   |\n"
        "| dev   | S    | Third  | p3   |\n\n"
        "- `w1` — cause. arrival: a reply in the thread, via email; from:\n"
        "  `tt-sviluppo`, issue; by: 2027-01-31\n"
        "- `w2` — cause. probe: nixpkgs tuios >= 0.13.4; from: nixpkgs; by: 2027-02\n"
        "- `p3` — held by the custodian; by: 2027-02-28\n"
    )

    def test_from_reads_names_across_continuations(self):
        found = {wait.index: wait for wait in MODULE.waits(self.PLAN)}
        self.assertEqual(found["w1"].sources, ("tt-sviluppo", "issue"))
        self.assertEqual(found["w2"].sources, ("nixpkgs",))
        self.assertEqual(found["p3"].sources, ())

    def test_arrival_text_stops_at_the_next_field(self):
        found = {wait.index: wait for wait in MODULE.waits(self.PLAN)}
        self.assertEqual(found["w1"].arrival, "a reply in the thread, via email")
        self.assertIsNone(found["w2"].arrival)
        self.assertIsNone(found["w1"].finding())

    def test_only_arrivals_without_probe_are_listed(self):
        output, _ = MODULE.report(self.PLAN, PROFILE, date(2026, 12, 24), 45)
        listed = output.split("Arrivals to read in perceive")[1]
        self.assertIn("- w1 — First — a reply in the thread, via email", listed)
        self.assertNotIn("w2", listed)
        self.assertNotIn("p3", listed)


class MainTests(unittest.TestCase):
    def run_main(self, plan, profile=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "plan.md").write_text(plan, encoding="utf-8")
            (root / "deadlines.toml").write_text(profile or "", encoding="utf-8")
            output, errors = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                code = MODULE.main(
                    [
                        "--plan",
                        str(root / "plan.md"),
                        "--profile",
                        str(root / "deadlines.toml"),
                        "--today",
                        "2026-11-08",
                    ]
                )
            return code, output.getvalue()

    def test_exit_zero_and_count_even_without_entries_in_the_window(self):
        code, output = self.run_main(recurrences("| 2027-11 | yearly | session | 2 | [Seed](a) |"))
        self.assertEqual(code, 0)
        self.assertIn("No entry within 45 days", output)
        self.assertIn("Read: 1 dated entries, 0 config, 0 unrecognized.", output)

    def test_exit_one_only_for_the_expired(self):
        code, _ = self.run_main("## Deadlines\n\n- **2026-11-01** — Past.\n")
        self.assertEqual(code, 1)
        code, output = self.run_main("## Deadlines\n\n- what — unreadable.\n")
        self.assertEqual(code, 0)
        self.assertIn("UNRECOGNIZED_ROW — - what — unreadable.", output)

    def test_chronological_chain_merges_the_sections(self):
        plan = "## Deadlines\n\n- **2026-11-20** — World.\n\n" + recurrences(
            "| 2026-11-10 | monthly | session | 1 | [Ours](a) |"
        )
        _, output = self.run_main(plan)
        self.assertLess(output.index("Ours"), output.index("World"))

    def test_output_with_arrows_survives_a_non_utf8_stdout(self):
        with tempfile.TemporaryDirectory() as folder:
            plan = Path(folder) / "plan.md"
            plan.write_text("## Deadlines\n\n- what → text.\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "o3" / "deadlines.py"), "--plan", str(plan)],
                capture_output=True,
                env={**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"},
                cwd=folder,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("what → text.", result.stdout.decode("utf-8"))

    def test_exit_two_for_invalid_profile_or_missing_plan(self):
        for profile in ["unknown = 1\n", "= broken"]:
            with self.subTest(profile):
                self.assertEqual(self.run_main("## Deadlines\n", profile)[0], 2)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(MODULE.main(["--plan", "/missing/plan.md"]), 2)

    def test_root_reads_another_repository(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "o1").mkdir()
            (Path(folder) / "o1" / "plan.md").write_text("## Deadlines\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(MODULE.main(["--root", folder, "--today", "2026-12-03"]), 0)


if __name__ == "__main__":
    unittest.main()
