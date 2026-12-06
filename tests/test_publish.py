"""Publishing the views: last good view, clean sources, queued requests.

The builder is fake (it copies `goal.md`): this tests the mechanics of
`publish.py`, not the rendering. Run with python3 -m unittest discover -s tests.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BUILDERS = Path(__file__).resolve().parents[1] / "o3" / "view"
sys.path.insert(0, str(BUILDERS))

import publish


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        text=True,
        capture_output=True,
        check=True,
    ).stdout.strip()


def commit(repo: Path, text: str) -> str:
    (repo / "goal.md").write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", text)
    return git(repo, "rev-parse", "HEAD")


def fake_builder(source: Path, out: Path, sha: str, canon: str | None = None) -> None:
    text = (source / "goal.md").read_text(encoding="utf-8")
    out.mkdir(parents=True)
    (out / "index.html").write_text(text, encoding="utf-8")
    if "rotto" in text:
        raise RuntimeError("contratto violato")
    provenance = {"commit": sha} | ({"canon": canon} if canon else {})
    (out / "provenance.json").write_text(json.dumps(provenance), encoding="utf-8")


def served(dest: Path) -> str:
    name = (dest / "current").read_text(encoding="utf-8").strip()
    return (dest / "releases" / name / "index.html").read_text(encoding="utf-8")


class PublishTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.repo, self.dest = base / "repo", base / "pub"
        self.repo.mkdir()
        git(self.repo, "init", "-q")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_publish(self) -> int:
        return publish.publish(self.repo, self.dest, builder=fake_builder)

    def releases(self) -> list[str]:
        return sorted(path.name for path in (self.dest / "releases").iterdir())

    def test_publishes_the_commit_not_the_working_tree(self) -> None:
        commit(self.repo, "uno")
        (self.repo / "goal.md").write_text("modifica locale", encoding="utf-8")
        (self.repo / "untracked.md").write_text("x", encoding="utf-8")
        self.assertEqual(self.run_publish(), 0)
        self.assertEqual(served(self.dest), "uno")

    def test_error_keeps_serving_the_good_version(self) -> None:
        commit(self.repo, "uno")
        self.run_publish()
        sha = commit(self.repo, "rotto")
        self.assertEqual(self.run_publish(), 1)
        self.assertEqual(served(self.dest), "uno")
        status = json.loads((self.dest / "status.json").read_text(encoding="utf-8"))
        self.assertFalse(status["ok"])
        self.assertEqual(status["requested"], sha)
        self.assertIn("contratto violato", status["error"])
        self.assertFalse([name for name in self.releases() if name.endswith(".partial")])

    def test_assigned_accent_is_part_of_the_version(self) -> None:
        def colored(source, out, sha, canon=None, accent=None):
            fake_builder(source, out, sha, canon)
            provenance = json.loads((out / "provenance.json").read_text(encoding="utf-8"))
            provenance |= {"accent": accent} if accent else {}
            (out / "provenance.json").write_text(json.dumps(provenance), encoding="utf-8")

        original = publish.build_with_commit_builders
        publish.build_with_commit_builders = colored
        try:
            commit(self.repo, "uno")
            self.assertEqual(publish.publish(self.repo, self.dest, accent="#111111"), 0)
            first = self.releases()
            publish.publish(self.repo, self.dest, accent="#111111")
            self.assertEqual(self.releases(), first)
            publish.publish(self.repo, self.dest, accent="#222222")
            self.assertEqual(len(self.releases()), 2)
            self.assertEqual(publish.served_identity(self.dest)[2], "#222222")
        finally:
            publish.build_with_commit_builders = original

    def test_status_carries_date_and_marker(self) -> None:
        (self.repo / "i3").mkdir()
        (self.repo / "i3" / "method-alignment.md").write_text(
            "---\ncycle: dev\nmethod_version: v0.4.0\nmethod_commit: "
            + "a" * 40
            + "\n---\n\n# M\n",
            encoding="utf-8",
        )
        sha = commit(self.repo, "uno")
        self.assertEqual(self.run_publish(), 0)
        status = json.loads((self.dest / "status.json").read_text(encoding="utf-8"))
        self.assertEqual(status["served_commit"], sha)
        self.assertEqual(status["served_date"], git(self.repo, "show", "-s", "--format=%cI", sha))
        self.assertEqual(
            status["served_marker"], {"method_version": "v0.4.0", "method_commit": "a" * 40}
        )

    def test_old_italian_marker_is_not_read(self) -> None:
        (self.repo / "i3").mkdir()
        (self.repo / "i3" / "allineamento-metodo.md").write_text(
            "---\nmethod_version: v0.3.0\n---\n\n# M\n", encoding="utf-8"
        )
        commit(self.repo, "uno")
        self.assertEqual(self.run_publish(), 0)
        status = json.loads((self.dest / "status.json").read_text(encoding="utf-8"))
        self.assertNotIn("served_marker", status)

    def test_keeps_current_and_previous(self) -> None:
        for text in ("uno", "due", "tre"):
            commit(self.repo, text)
            self.run_publish()
        self.assertEqual(served(self.dest), "tre")
        self.assertEqual(len(self.releases()), 2)

    def test_same_commit_does_not_rebuild(self) -> None:
        commit(self.repo, "uno")
        self.run_publish()
        before = self.releases()
        self.assertEqual(self.run_publish(), 0)
        self.assertEqual(self.releases(), before)

    def test_advanced_canon_rebuilds_the_same_commit(self) -> None:
        """Without builders in the commit, the version is the repo + canon pair."""
        commit(self.repo, "uno")
        saved = publish.canon_commit
        try:
            publish.canon_commit = lambda repo, sha: "a" * 40
            self.run_publish()
            before = self.releases()
            self.assertEqual(self.run_publish(), 0)
            self.assertEqual(self.releases(), before)
            publish.canon_commit = lambda repo, sha: "b" * 40
            self.assertEqual(self.run_publish(), 0)
            self.assertEqual(publish.served_identity(self.dest)[1], "b" * 40)
            self.assertNotEqual(self.releases(), before)
        finally:
            publish.canon_commit = saved

    def test_commit_with_own_builders_ignores_the_canon(self) -> None:
        (self.repo / "o3" / "view").mkdir(parents=True)
        (self.repo / "o3" / "view" / "build.py").write_text("", encoding="utf-8")
        sha = commit(self.repo, "uno")
        self.assertIsNone(publish.canon_commit(self.repo, sha))
        (self.repo / "o3" / "view" / "build.py").unlink()
        sha = commit(self.repo, "due")
        self.assertEqual(
            publish.canon_commit(self.repo, sha), publish.resolve(publish.CANON, "HEAD")
        )

    def test_request_during_the_build_still_arrives(self) -> None:
        commit(self.repo, "uno")

        def builder_with_concurrent_commit(
            source: Path, out: Path, sha: str, canon: str | None
        ) -> None:
            fake_builder(source, out, sha, canon)
            if (source / "goal.md").read_text(encoding="utf-8") == "uno":
                commit(self.repo, "due")
                # The second publication finds the lock and queues.
                self.assertEqual(self.run_publish(), 0)

        publish.publish(self.repo, self.dest, builder=builder_with_concurrent_commit)
        self.assertEqual(served(self.dest), "due")
        self.assertFalse((self.dest / ".lock").exists())

    def test_interruption_recorded_in_the_status(self) -> None:
        commit(self.repo, "uno")
        self.run_publish()
        sha = commit(self.repo, "due")

        def interrupted_builder(source: Path, out: Path, sha: str, canon: str | None) -> None:
            out.mkdir(parents=True)
            raise SystemExit(143)

        with self.assertRaises(SystemExit):
            publish.publish(self.repo, self.dest, builder=interrupted_builder)
        status = json.loads((self.dest / "status.json").read_text(encoding="utf-8"))
        self.assertFalse(status["ok"])
        self.assertEqual(status["requested"], sha)
        self.assertEqual(status["error"], "publication interrupted")
        self.assertEqual(served(self.dest), "uno")
        self.assertFalse((self.dest / ".lock").exists())

    def test_lock_of_a_dead_process_is_taken_back(self) -> None:
        commit(self.repo, "uno")
        dead = subprocess.Popen([sys.executable, "-c", "pass"])
        dead.wait()
        (self.dest / "releases").mkdir(parents=True)
        (self.dest / ".lock").write_text(str(dead.pid), encoding="utf-8")
        self.assertEqual(self.run_publish(), 0)
        self.assertEqual(served(self.dest), "uno")

    def test_lock_of_a_live_process_queues(self) -> None:
        commit(self.repo, "uno")
        (self.dest / "releases").mkdir(parents=True)
        (self.dest / ".lock").write_text(str(os.getpid()), encoding="utf-8")
        self.assertEqual(self.run_publish(), 0)
        self.assertTrue((self.dest / ".pending").exists())
        self.assertIsNone(publish.current(self.dest))

    def test_commit_arriving_during_a_failed_build_is_published(self) -> None:
        commit(self.repo, "rotto")

        def failing_builder_that_sees_a_commit(
            source: Path, out: Path, sha: str, canon: str | None
        ) -> None:
            if (source / "goal.md").read_text(encoding="utf-8") == "rotto":
                commit(self.repo, "buono")
            fake_builder(source, out, sha, canon)

        self.assertEqual(
            publish.publish(self.repo, self.dest, builder=failing_builder_that_sees_a_commit),
            0,
        )
        self.assertEqual(served(self.dest), "buono")


class ServeCheckTest(unittest.TestCase):
    def check(self, root: Path) -> int:
        return subprocess.run(
            [sys.executable, str(BUILDERS / "serve.py"), "--publish-root", str(root), "--check"],
            capture_output=True,
            check=False,
        ).returncode

    def test_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(self.check(root), 3)
            release = root / "releases" / "v1"
            release.mkdir(parents=True)
            (release / "index.html").write_text("ok", encoding="utf-8")
            (root / "current").write_text("v1\n", encoding="utf-8")
            self.assertEqual(self.check(root), 0)


if __name__ == "__main__":
    unittest.main()
