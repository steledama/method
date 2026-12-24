"""Contracts of the skill guardian: permissions, commands, prohibitions and calls."""

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "skill_tools", Path(__file__).resolve().parents[1] / "o3" / "skill_tools.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class PermissionTests(unittest.TestCase):
    def test_patterns_follow_prefix_semantics(self):
        self.assertTrue(MODULE.matches("git add -u", "git add *"))
        self.assertTrue(MODULE.matches("git add", "git add *"))
        self.assertTrue(MODULE.matches("git status --short", "git status*"))
        self.assertTrue(MODULE.matches("npm run test", "npm run:*"))
        self.assertFalse(MODULE.matches("git push --force", "git push"))

    def test_composite_denied_by_any_part(self):
        deny = ["git reset*"]
        self.assertFalse(MODULE.denied("git status && ls i1/", deny))
        self.assertTrue(MODULE.denied("git status && git reset --hard", deny))

    def test_placeholders_and_scripts_without_interpreter(self):
        self.assertEqual(MODULE.parts("git -C <repo> log … | head"), ["git -C X log X", "head"])
        self.assertEqual(MODULE.parts("o3/kb_tools.py audit"), ["python3 o3/kb_tools.py audit"])

    def test_usage_forms_are_models_not_pipes(self):
        form = "python3 o3/commit_gate.py before|after [--scope]"
        self.assertEqual(MODULE.parts(form), ["python3 o3/commit_gate.py beforeXafter X"])
        self.assertEqual(MODULE.kind(form, f"`{form}`"), "model")
        self.assertEqual(MODULE.parts("git log | head"), ["git log", "head"])


class PermissionListTests(unittest.TestCase):
    """Every rule written out, per file, list and group: a proposal cites them."""

    def test_groups_by_tool_and_command_root(self):
        self.assertEqual(MODULE.group_of("Bash(git push --force*)"), "Bash git")
        self.assertEqual(MODULE.group_of("Bash(gwscli gmail reply*)"), "Bash gwscli")
        self.assertEqual(MODULE.group_of("WebFetch(domain:example.org)"), "WebFetch")
        self.assertEqual(MODULE.group_of("Read"), "Read")

    def test_deny_and_allow_are_never_mixed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            settings = {
                "permissions": {
                    "deny": ["Bash(git reset*)", "Bash(gwscli gmail send_message*)"],
                    "allow": ["Bash(git push)"],
                }
            }
            write(root, ".claude/settings.json", json.dumps(settings))
            write(
                root,
                ".claude/settings.local.json",
                json.dumps({"permissions": {"allow": ["Read"]}}),
            )
            out = MODULE.permissions([root])
        deny = out.split("— deny:")[1].split("## ")[0]
        self.assertIn("- Bash git (1):", deny)
        self.assertIn("`Bash(gwscli gmail send_message*)`", deny)
        self.assertNotIn("git push", deny)
        self.assertIn(".claude/settings.local.json — allow: 1 rules", out)

    def test_missing_and_unreadable_files_are_said(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertIn("no permission file", MODULE.permissions([root]))
            write(root, ".claude/settings.json", "{broken")
            self.assertIn("unreadable", MODULE.permissions([root]))


class ExtractionTests(unittest.TestCase):
    def test_spans_with_arguments_and_code_blocks(self):
        lines = [
            "Leggi `kb/skill.md` e lancia `git status --short`.",
            "La parola `git` da sola non è un comando.",
            "```bash",
            "python3 o3/kb_tools.py audit",
            "```",
        ]
        self.assertEqual(
            MODULE.commands(lines),
            [(1, "git status --short"), (4, "python3 o3/kb_tools.py audit")],
        )


class ClassificationTests(unittest.TestCase):
    def test_declared_composition_in_frontmatter(self):
        lines = ["---", "name: cycle", "metadata:", "  composes: eval, exec commit", "---", "x"]
        self.assertEqual(MODULE.composition(lines), ["eval", "exec", "commit"])
        self.assertIsNone(MODULE.composition(["---", "composes: eval", "---"]))
        self.assertIsNone(MODULE.composition(["# no frontmatter"]))

    def test_english_announcement_prohibition_and_call(self):
        kind = MODULE.kind
        self.assertEqual(
            kind("git -C", "from the repo, without `git -C`: the permissions"), "announcement"
        )
        self.assertEqual(kind("git push --force", "do NOT `git push --force`"), "announcement")
        self.assertEqual(kind("echo rc=$?", "an `echo rc=$?` gets them all denied"), "announcement")
        line = "A round without changed files is committed with `git commit --allow-empty`"
        self.assertEqual(kind("git commit --allow-empty", line), "command")
        self.assertTrue(MODULE.PROHIBITION.search("- do NOT use `--no-verify`"))
        self.assertTrue(MODULE.PROHIBITION.search("- do NOT `push --force` without a request"))
        self.assertTrue(MODULE.PROHIBITION.search("`git -C` is not allowed by the patterns"))
        self.assertFalse(MODULE.PROHIBITION.search("Run `git status` and read the diff"))
        self.assertTrue(MODULE.CALL_VERB.search("then run "))
        self.assertTrue(MODULE.CALL_VERB.search("the round hands off to "))
        self.assertTrue(MODULE.CALL_VERB.search("poi esegui "))
        self.assertFalse(MODULE.CALL_VERB.search("the outcome is closed by "))
        self.assertFalse(MODULE.CALL_VERB.search("the trailers of the invoked scopes"))

    def test_announcement_model_and_command(self):
        self.assertEqual(
            MODULE.kind("git -C", "dal repo, senza `git -C`: i permessi"), "announcement"
        )
        line = "un `echo rc=$?` aggiunto le fa negare tutte"
        self.assertEqual(MODULE.kind("echo rc=$?", line), "announcement")
        line = "Un giro senza file cambiati si chiude con `git commit --allow-empty`"
        self.assertEqual(MODULE.kind("git commit --allow-empty", line), "command")
        line = "`git -C <repo> log`"
        self.assertEqual(MODULE.kind("git -C <repo> log", line), "model")
        line = '`git -C "$method_repo" status`'
        self.assertEqual(MODULE.kind('git -C "$method_repo" status', line), "model")


class AuditTests(unittest.TestCase):
    def test_next_task_examples_against_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            gate = Path(__file__).resolve().parents[1] / "o3" / "commit_gate.py"
            write(root, "o3/commit_gate.py", gate.read_text(encoding="utf-8"))
            write(
                root,
                ".claude/skills/exec/SKILL.md",
                "```\nNext: <task> (confirmed)\nNext: none (<reason>)\n```\n"
                "With `Next: <task> (confirmed; <review>)` in the commit.\n",
            )
            report = MODULE.audit(root)
        self.assertIn("exec:5 `Next: <task> (confirmed; <review>)` — the gate refuses", report)
        self.assertNotIn("exec:2", report)
        self.assertNotIn("exec:3", report)
        self.assertNotIn("exec:4", report)

    def test_prose_binding_confirmation_reason_to_trailer(self):
        lines = [
            "- prossimo task, con la causa del cambio o il motivo della conferma",
            "  (stesso valore del trailer `Next:`);",
            "- prossimo task nella forma del trailer; il motivo della conferma",
            "  sta nel corpo del commit, mai nel trailer;",
            "",
            "Il riesame di una conferma va nel corpo, non fra le parentesi del trailer.",
            "```",
            "motivo della conferma nel trailer",
            "```",
        ]
        self.assertEqual(MODULE.next_prose(lines), [1])

    def test_branches_beside_skill_are_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                ".claude/settings.json",
                json.dumps({"permissions": {"deny": ["Bash(git reset*)"]}}),
            )
            write(
                root,
                ".claude/skills/cycle/SKILL.md",
                "---\nmetadata:\n  composes: exec\n---\nEsegui `/exec all`.\n",
            )
            write(root, ".claude/skills/exec/SKILL.md", "Leggi `plan.md` se dovuto.\n")
            write(
                root,
                ".claude/skills/exec/plan.md",
                "Lancia `jq . x.json`.\n"
                "Non usare `git add -A`.\n"
                "Poi esegui `/commit`.\n"
                "```\nNext: <task>\n```\n",
            )
            write(root, ".claude/skills/commit/SKILL.md", "Committa.\n")
            report = MODULE.audit(root)
        self.assertIn("- exec: 1 lines; 6 in the files beside it", report)
        self.assertIn("exec/plan.md:2 — deny not found in the same spelling", report)
        self.assertIn("exec: base calling other skills → commit (exec/plan.md:3)", report)

    def test_profile_names_domain_skills_beside_composition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                ".claude/skills/cycle/SKILL.md",
                "---\nmetadata:\n  composes: eval commit\n---\nSegui il protocollo.\n",
            )
            for name in ("eval", "commit", "categorize", "match", "unnamed"):
                write(root, f".claude/skills/{name}/SKILL.md", "Fai.\n")
            write(
                root,
                "o3/skills/cycle.md",
                "## Domain procedure\n\nInvoca `/categorize` e usa `/match`, non `unnamed`.\n"
                "Il `/eval all` resta il primo.\n",
            )
            write(root, "o3/skills/eval.md", "## Perceive\n\nUn canale lancia `/match dry`.\n")
            write(root, "o3/skills/commit.md", "Lo `/match` scrive solo in perform.\n")
            report = MODULE.audit(root)
        section = report.split("### Composition")[1].split("### ")[0]
        self.assertIn("- cycle composes: eval, commit; via profile: categorize, match", section)
        self.assertIn("- eval via profile: match", section)
        self.assertIn("- commit: match (o3/skills/commit.md:1)", section)
        self.assertNotIn("unnamed", section)
        self.assertIn("no call with a verb outside the declared compositions", section)

    def test_calls_mentions_and_instruction_surfaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                ".claude/settings.json",
                json.dumps({"permissions": {"deny": ["Bash(git reset*)"]}}),
            )
            write(root, ".claude/skills/exec/SKILL.md", "Coda.\n")
            write(
                root,
                ".claude/skills/commit/SKILL.md",
                "Se cambia il plan, usare `/exec plan`.\n"
                "Per la coda si\n"
                "lancia `/exec plan`.\n"
                "Nuovi task — `/exec plan`.\n",
            )
            write(root, "CLAUDE.md", "Non usare `git push --force` né `git reset --hard`.\n")
            report = MODULE.audit(root)
        self.assertIn("commit: base calling other skills → exec (line 1), exec (line 3)", report)
        self.assertIn("- commit: exec (line 4)", report)
        self.assertIn("CLAUDE.md:1 — with deny", report)

    def test_rank_reads_method_and_adopters(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tools = Path(__file__).resolve().parents[1] / "o3" / "adopters.py"
            write(root, "o3/adopters.py", tools.read_text(encoding="utf-8"))
            write(root, "world.md", "# World\n\n## Members\n")
            write(root, ".claude/skills/exec/SKILL.md", "a\nb\n")
            write(root, ".claude/skills/commit/SKILL.md", "a\n")
            ranking = MODULE.rank(root)
        self.assertEqual(ranking, "## Skill ranking\n\n- method exec 2\n- method commit 1")


class RepeatTests(unittest.TestCase):
    RULE = "a review that does not move the hypothesis updates only its count"

    def test_sections_split_at_headings_and_numbered_steps(self):
        lines = [
            "intro words here for the preamble",
            "## `plan` — the queue",
            "",
            "**1. Gather the current context**",
            "read the plan and the goal register now",
        ]
        titles = [(t, start) for t, start, _ in MODULE.sections(lines)]
        self.assertEqual(titles, [("preamble", 1), ("1. Gather the current context", 4)])

    def test_shares_against_nodes_and_other_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "kb/interpret.md", f"# Interpret\n\n{self.RULE}.\n")
            write(
                root,
                ".claude/skills/eval/SKILL.md",
                f"## `interpret`\n\n{self.RULE}.\n\n## `compare`\n\nread every thread against the goal register first\n",
            )
            write(
                root,
                ".claude/skills/exec/SKILL.md",
                "## `plan`\n\nread every thread against the goal register first\n",
            )
            report = MODULE.repeat(root, "eval")
        self.assertIn(
            "- `interpret` (line 1, 4 lines): 87% in nodes, 0% in other skills; interpret.md 7",
            report,
        )
        self.assertIn("- `compare` (line 5, 3 lines): 0% in nodes, 75% in other skills", report)
        self.assertNotIn("### exec", report)

    def test_adopter_reads_the_canon_through_its_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            canon, adopter = Path(tmp) / "method", Path(tmp) / "repo"
            write(canon, "kb/interpret.md", f"{self.RULE}\n")
            write(adopter, "kb/local.md", "a local node about the domain only\n")
            (adopter / "method").symlink_to(canon / "kb")
            self.assertEqual(sorted(MODULE.nodes_of(adopter)), ["local.md", "method/interpret.md"])


if __name__ == "__main__":
    unittest.main()
