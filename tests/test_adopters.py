"""Contracts of the reading of the adopters: list from world.md or from the members of a group."""

import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "adopters", Path(__file__).resolve().parents[1] / "o3" / "adopters.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class AdopterTests(unittest.TestCase):
    def test_world_entries_with_checkout_on_continuation_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            world = Path(tmp) / "world.md"
            world.write_text(
                "- **[uno](https://x/uno)** — Domain — checkout `~/uno` on `deck`\n"
                "- **[due](https://x/due)** — Long domain\n"
                "  still — checkout `~/due` on `svezia`; accent `#000`\n"
                "- **[tre](https://x/tre)** — without checkout\n"
                "- `gdrive/` — checkout `~/fuori` is not an adopter\n",
                encoding="utf-8",
            )
            declared = MODULE.declared(world)
        self.assertEqual(list(declared), ["uno", "due"])
        self.assertEqual(declared["due"], (None, "due", "svezia"))

    def test_host_on_the_line_after_the_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            world = Path(tmp) / "world.md"
            world.write_text(
                "- **[lavoro](https://github.com/org/lavoro)** — Domain — checkout `~/nixos`\n"
                "  on `svezia`; accent `#a16207`\n"
                "- **[capo](https://github.com/org/capo)** — Domain — checkout\n"
                "  `~/capo` on `deck`\n",
                encoding="utf-8",
            )
            declared = MODULE.declared(world)
        self.assertEqual(declared["lavoro"], ("org/lavoro", "nixos", "svezia"))
        self.assertEqual(declared["capo"], ("org/capo", "capo", "deck"))

    def test_checkout_found_by_origin_not_by_folder_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            for folder, url in (
                ("nixos", "git@github.com:org/lavoro.git"),
                ("nixos-casa", "https://github.com/io/casa"),
            ):
                subprocess.run(["git", "init", "-q", str(home / folder)], check=True)
                subprocess.run(
                    ["git", "-C", str(home / folder), "remote", "add", "origin", url], check=True
                )
            world = home / "world.md"
            world.write_text(
                "- **[casa](https://github.com/io/casa)** — checkout `~/nixos` on `deck`\n"
                "- **[lavoro](https://github.com/org/lavoro)** — checkout `~/nixos-lavoro` on `svezia`\n"
                "- **[altro](https://github.com/io/altro)** — checkout `~/altro` on `deck`\n",
                encoding="utf-8",
            )
            found = MODULE.adopters(world, home)
            self.assertEqual(found, {"casa": home / "nixos-casa", "lavoro": home / "nixos"})
            self.assertEqual(MODULE.unreadable(world, home, "deck"), {"altro": MODULE.MISSING})

    def test_declared_on_another_host_is_outside_not_absent(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            world = home / "world.md"
            world.write_text(
                "- **[lavoro](https://github.com/org/lavoro)** — checkout `~/nixos` on `svezia`\n"
                "- **[casa](https://github.com/io/casa)** — checkout `~/casa` on `deck`\n"
                "- **[libero](https://github.com/io/libero)** — checkout `~/libero`\n",
                encoding="utf-8",
            )
            self.assertEqual(MODULE.adopters(world, home), {})
            self.assertEqual(
                MODULE.unreadable(world, home, "deck"),
                {"lavoro": MODULE.OFF_HOST, "casa": MODULE.MISSING, "libero": MODULE.MISSING},
            )

    def test_instance_reads_only_its_members_and_itself(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            instance = home / "capo"
            for folder, url in (
                ("capo", "https://github.com/io/capo"),
                ("uno", "https://github.com/io/uno"),
                ("fuori", "https://github.com/io/fuori"),
            ):
                subprocess.run(["git", "init", "-q", str(home / folder)], check=True)
                subprocess.run(
                    ["git", "-C", str(home / folder), "remote", "add", "origin", url], check=True
                )
            world = instance / "world.md"
            world.write_text(
                "# World\n\n- **[fuori](https://github.com/io/fuori)** — checkout `~/fuori`\n\n"
                "## Members\n\n- **[uno](https://github.com/io/uno)** — Domain —\n"
                "  checkout `~/uno` on `deck`\n- **[due](https://github.com/io/due)** —\n"
                "  checkout `~/due` on `svezia`\n\n## Membrane surfaces\n\n"
                "- **[altro](https://github.com/io/altro)** — checkout `~/altro`\n",
                encoding="utf-8",
            )
            found = MODULE.adopters(world, home, instance=instance)
            self.assertEqual(found, {"capo": instance, "uno": home / "uno"})
            self.assertEqual(MODULE.unreadable(world, home, "deck"), {"due": MODULE.OFF_HOST})

    def test_shell_metacharacters_never_reach_git(self):
        self.assertFalse(MODULE.allowed(".claude/skills/x&calc/SKILL.md"))
        self.assertTrue(MODULE.allowed(".claude/skills/exec/SKILL.md"))
        with self.assertRaises(SystemExit):
            MODULE.main(["log", "nixos", "--ref", "HEAD&calc"])

    def test_real_world_lists_checkouts_in_home(self):
        declared = MODULE.declared()
        self.assertIn("nixos", declared)
        found = MODULE.adopters()
        self.assertTrue(set(found) <= set(declared))
        self.assertTrue(all(c.parent == MODULE.HOME for c in found.values()))
        self.assertEqual(set(found) | set(MODULE.unreadable()), set(declared))

    def test_show_only_reads_the_canon_interface(self):
        for path in ("CLAUDE.md", "i3/method-alignment.md", ".claude/skills/eval/SKILL.md"):
            self.assertTrue(MODULE.allowed(path), path)
        for path in ("README.md", "i1/misure.md", ".claude/skills/../../i1/SKILL.md", ".env"):
            self.assertFalse(MODULE.allowed(path), path)


if __name__ == "__main__":
    unittest.main()
