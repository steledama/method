"""Contracts of the closing of prescriptions: adopted marker and index entry."""

import importlib.util
import sys
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "prescriptions", Path(__file__).resolve().parents[1] / "o3" / "prescriptions.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class PrescriptionTests(unittest.TestCase):
    def test_marker_line_names_it_and_says_adopted(self):
        self.assertTrue(MODULE.adopted("- `one` — direct, adopted on 2026-10-26\n", "one"))
        self.assertTrue(MODULE.adopted("  - `one` (`789a324`): Adopted.\n", "one"))
        self.assertFalse(MODULE.adopted("- `one`: not adopted, waiting\n", "one"))
        self.assertFalse(MODULE.adopted("- `one-two`: adopted\n", "one"))
        self.assertFalse(MODULE.adopted("- `one` being read\n- `two` adopted\n", "one"))

    def test_name_as_path_file_or_link(self):
        self.assertTrue(MODULE.adopted("`o3/one.md` (v0.3.0) is adopted: host checked\n", "one"))
        self.assertTrue(MODULE.adopted("- `one.md`: adopted\n", "one"))
        self.assertTrue(MODULE.adopted("- [One](../method/o3/one.md): adopted\n", "one"))
        self.assertFalse(MODULE.adopted("- `o3/one-two.md`: adopted\n", "one"))
        self.assertFalse(MODULE.adopted("- [Two](o3/two-one.md): adopted\n", "one"))

    def test_wrapped_entry_is_read_whole(self):
        self.assertTrue(
            MODULE.adopted("The prescription `one` (v0.3.0) is\nadopted in `abc1234`.\n", "one")
        )
        self.assertTrue(MODULE.adopted("- `one`, read with\n  `/method`: adopted\n", "one"))
        self.assertFalse(MODULE.adopted("The prescription `one` is\n\nadopted elsewhere.\n", "one"))

    def test_negations_across_words_and_lines(self):
        self.assertFalse(MODULE.adopted("- `one`: not\n  adopted\n", "one"))
        self.assertFalse(MODULE.adopted("- `one` has not been adopted\n", "one"))
        self.assertFalse(MODULE.adopted("- `one`: not yet adopted\n", "one"))
        self.assertTrue(MODULE.adopted("- `one`: was not clear, now adopted\n", "one"))

    def test_index_entry_removed_across_wrapped_lines(self):
        index = (
            "## Contents\n\n"
            "- [First](first.md) — stays.\n"
            "- [Second on\n"
            "  two lines](second.md) — goes,\n"
            "  the tail too.\n"
            "- [Third](third.md) — stays.\n\n"
            "Closing.\n"
        )
        expected = "## Contents\n\n- [First](first.md) — stays.\n- [Third](third.md) — stays.\n\nClosing.\n"
        self.assertEqual(MODULE.without_entry(index, "second"), expected)
        self.assertIsNone(MODULE.without_entry(index, "fourth"))

    def test_off_host_follows_the_version_missing_stops(self):
        off = MODULE.OFF_HOST
        self.assertTrue(MODULE.passes({"home": True, "work": off}))
        self.assertFalse(MODULE.passes({"home": True, "work": off, "health": False}))
        self.assertFalse(MODULE.passes({"home": True, "off": "declared here, without clone"}))

    def test_coordinator_checks_but_never_closes(self):
        self.assertEqual(MODULE.main(["close", "x", "--root", "."]), 2)


if __name__ == "__main__":
    unittest.main()
