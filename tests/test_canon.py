"""Contracts of reading the canon: span from the cursor and unknown cursor."""

import contextlib
import importlib.util
import io
import subprocess
import sys
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "canon", Path(__file__).resolve().parents[1] / "o3" / "canon.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def run(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = MODULE.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class CanonTests(unittest.TestCase):
    def test_distance_and_log_from_cursor(self):
        three_ago = subprocess.run(
            ["git", "-C", str(MODULE.ROOT), "rev-parse", "HEAD~3"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        self.assertEqual(run("distance", "--from", three_ago), (0, "3\n", ""))
        code, output, _ = run("log", "--from", three_ago)
        self.assertEqual(code, 0)
        self.assertGreaterEqual(sum(1 for r in output.splitlines() if not r.startswith(" ")), 3)

    def test_unknown_cursor_is_declared(self):
        code, output, error = run("distance", "--from", "0" * 40)
        self.assertEqual(code, 2)
        self.assertEqual(output, "")
        self.assertIn("is not a method commit", error)

    def test_old_italian_command_line_is_refused(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            MODULE.main(["distanza", "--da", "HEAD~1"])


if __name__ == "__main__":
    unittest.main()
