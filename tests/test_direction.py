"""Form of the direction section of the plan."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "o3" / "view"))
import sources


class DirectionTests(unittest.TestCase):
    def check(self, body):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "o1").mkdir()
            (root / "o1" / "plan.md").write_text(body, encoding="utf-8")
            return sources._check_direzione(root)

    def test_missing_direction_is_reported(self):
        self.assertTrue(self.check("# Plan\n\n## Tasks\n"))

    def test_direction_before_tasks_is_accepted(self):
        self.assertEqual(self.check("# Plan\n\n## Direction\n\nToward the goal.\n\n## Tasks\n"), [])

    def test_empty_or_misplaced_direction_is_reported(self):
        self.assertTrue(self.check("# Plan\n\n## Direction\n\n## Tasks\n"))
        self.assertTrue(self.check("# Plan\n\n## Tasks\n\n## Direction\n\nText.\n"))


if __name__ == "__main__":
    unittest.main()
