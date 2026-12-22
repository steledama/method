"""Contract of recollection: derived, declared outside checkouts, short excerpts."""

import importlib.util
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

O3 = Path(__file__).resolve().parents[1] / "o3"
SPEC = importlib.util.spec_from_file_location("recollection", O3 / "recollection.py")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def record(kind, content, **extra):
    return {
        "type": kind,
        "cwd": "/home/x/method",
        "timestamp": extra.pop("ts", "2026-12-22T10:00:00Z"),
        "message": {"role": kind, "content": content},
        **extra,
    }


TRANSCRIPT = [
    {"type": "system", "content": "ignored"},
    record("user", "avvia un /cycle " + "x" * 1000),
    record(
        "assistant", [{"type": "tool_use", "id": "a", "name": "Skill", "input": {"skill": "cycle"}}]
    ),
    record(
        "assistant",
        [
            {
                "type": "tool_use",
                "id": "b",
                "name": "Bash",
                "input": {"command": "git commit -q -m x && git log --oneline -1"},
            }
        ],
    ),
    record(
        "user",
        [
            {
                "type": "tool_result",
                "tool_use_id": "b",
                "content": "trailers ok\n4fd755c docs(world): x",
            }
        ],
    ),
    record(
        "assistant",
        [{"type": "tool_use", "id": "c", "name": "Bash", "input": {"command": "gh issue view 5"}}],
    ),
    record(
        "assistant",
        [{"type": "tool_use", "id": "d", "name": "Bash", "input": {"command": "rm -rf /"}}],
    ),
    record(
        "user",
        [
            {
                "type": "tool_result",
                "tool_use_id": "d",
                "is_error": True,
                "content": "Permission to use Bash denied",
            }
        ],
    ),
    record(
        "assistant",
        [
            {
                "type": "tool_use",
                "id": "e",
                "name": "Bash",
                "input": {"command": "tuios send-agent-message -w n 'done'"},
            }
        ],
    ),
    record(
        "assistant",
        [{"type": "text", "text": "Fatto."}],
        isSidechain=True,
        ts="2026-12-22T11:00:00Z",
    ),
    record("user", "meta", isMeta=True),
]


class RecollectionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        project = self.root / "projects" / "-home-x-method"
        project.mkdir(parents=True)
        (project / "s1.jsonl").write_text(
            "\n".join(json.dumps(r) for r in TRANSCRIPT) + "\nnot json\n", encoding="utf-8"
        )
        self.db = self.root / "state" / "rec.sqlite"

    def build(self):
        return MODULE.build(self.db, [self.root / "projects"], "luna")

    def rows(self, query):
        connection = sqlite3.connect(self.db)
        try:
            return connection.execute(query).fetchall()
        finally:
            connection.close()

    def test_events_and_refs(self):
        self.assertEqual(self.build(), (1, 7))
        kinds = [k for (k,) in self.rows("SELECT kind FROM event ORDER BY seq")]
        self.assertEqual(
            kinds, ["prompt", "skill", "commit", "issue", "denial", "message", "report"]
        )
        refs = self.rows("SELECT kind, value FROM ref ORDER BY seq")
        self.assertEqual(refs, [("commit", "4fd755c"), ("issue", "#5")])
        episode = self.rows("SELECT id, repo, started, ended FROM episode")
        self.assertEqual(
            episode,
            [("claude-code:luna:s1", "method", "2026-12-22T10:00:00Z", "2026-12-22T11:00:00Z")],
        )
        self.assertEqual(
            self.rows("SELECT actor FROM event WHERE kind = 'report'"), [("subagent",)]
        )

    def test_source_of_another_host_keeps_its_name(self):
        self.assertEqual(
            MODULE.parse_source("deck=/x/projects", "luna"), ("deck", Path("/x/projects"))
        )
        self.assertEqual(MODULE.parse_source("/x/projects", "luna"), ("luna", Path("/x/projects")))
        MODULE.build(self.db, [("deck", self.root / "projects")], "luna")
        self.assertEqual(
            self.rows("SELECT id, host FROM episode"), [("claude-code:deck:s1", "deck")]
        )

    def test_excerpt_is_short(self):
        self.build()
        (longest,) = self.rows("SELECT max(length(excerpt)) FROM event")[0]
        self.assertLessEqual(longest, MODULE.EXCERPT)

    def test_rebuild_gives_the_same_rows(self):
        self.build()
        first = self.rows("SELECT * FROM event ORDER BY episode, seq")
        self.build()
        self.assertEqual(self.rows("SELECT * FROM event ORDER BY episode, seq"), first)

    def test_refuses_a_path_inside_a_worktree(self):
        checkout = self.root / "checkout"
        checkout.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=checkout, check=True)
        with self.assertRaises(SystemExit):
            MODULE.build(checkout / "rec.sqlite", [self.root / "projects"], "luna")
        self.assertFalse((checkout / "rec.sqlite").exists())

    def test_queries_are_read_only(self):
        self.build()
        connection = MODULE.open_db(self.db)
        with self.assertRaises(sqlite3.OperationalError):
            connection.execute("DELETE FROM event")


if __name__ == "__main__":
    unittest.main()
