"""Contract of the reader of the last round."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

O3 = Path(__file__).resolve().parents[1] / "o3"
SPEC = importlib.util.spec_from_file_location("last_round", O3 / "last_round.py")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class LastRoundTests(unittest.TestCase):
    def test_round_with_outcomes_and_last_next(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {
                **os.environ,
                "GIT_AUTHOR_NAME": "t",
                "GIT_AUTHOR_EMAIL": "t@t",
                "GIT_COMMITTER_NAME": "t",
                "GIT_COMMITTER_EMAIL": "t@t",
            }

            def git(*a):
                subprocess.run(["git", *a], cwd=tmp, env=env, check=True, capture_output=True)

            git("init", "-q")
            git(
                "commit",
                "-q",
                "--allow-empty",
                "-m",
                "docs(cycle): round of 10/11",
                "-m",
                "Outcomes: perceive=empty\nNext: One (confirmed)",
            )
            git("commit", "-q", "--allow-empty", "-m", "docs(cycle): session runbook")
            git("commit", "-q", "--allow-empty", "-m", "fix: other", "-m", "Next: Two (changed)")
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                lines = MODULE.last(MODULE.history())
            finally:
                os.chdir(cwd)
            from_root = MODULE.last(MODULE.history(root=tmp))
        self.assertTrue(lines[0].endswith("docs(cycle): round of 10/11"))
        self.assertEqual(lines[1], "Outcomes: perceive=empty")
        self.assertTrue(lines[2].startswith("Next: Two (changed) ("))
        self.assertEqual(from_root, lines)


if __name__ == "__main__":
    unittest.main()
