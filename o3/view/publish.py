"""Publish the views from a clean commit, keeping the last good view.

The published view is not the checkout's `view/`: it lives in a publication
folder on the host, outside the working tree, with one subfolder per version
in `releases/` and a `current` pointer naming the served one.
`serve.py --publish-root` reads the pointer on every request.

- **Stable sources**: the commit is exported with `git archive` into a
  temporary folder and the build runs with that commit's builders. Neither
  local changes nor untracked files enter the output, and a pull or an edit
  during the build does not mix revisions. If the commit does not carry the
  builders (the adopter launches them from the `method` checkout), `o3/view/`
  is exported the same way from this checkout's `HEAD`: the served view is
  identified by the pair of commits, and an advanced canon makes it rebuild.
- **Last good view**: the build writes into a `.partial` folder; only when the
  build succeeds does the folder take its name and the pointer change with
  `os.replace`, atomic on Windows too. An error leaves the served version
  intact and ends up in `status.json`.
- **Concurrent requests**: a lock serializes publications. Whoever finds it
  taken leaves a pending request, and whoever holds it republishes the latest
  revision at the end of its round: the last requested commit always arrives,
  even after a failed build. The lock carries the PID: a lock left by a dead
  process (SIGKILL, host off) is taken back at once, and a SIGTERM closes the
  round from `finally` like a normal exit. The current and the previous
  versions are kept, so an HTTP request started before the swap finishes on
  its own version.

Standard library only: it also runs on Windows hosts.
"""

from __future__ import annotations

import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

RELEASES = "releases"
POINTER = "current"
STATUS = "status.json"
LOCK = ".lock"
PENDING = ".pending"
# Past this age a lock is not respected even if its PID looks alive: after a
# reboot the PID may have been reassigned.
STALE_LOCK = 30 * 60
# Maximum rounds chasing commits that arrive during publication.
MAX_ROUNDS = 5

Builder = Callable[[Path, Path, str, str | None], None]
CANON = Path(__file__).resolve().parents[2]


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    ).stdout.strip()


def resolve(repo: Path, rev: str) -> str:
    return git(repo, "rev-parse", "--verify", f"{rev}^{{commit}}")


def export(repo: Path, commit: str, target: Path, *paths: str) -> None:
    """The commit's sources, without the working tree or untracked files."""
    archive = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", commit, *paths],
        capture_output=True,
        check=True,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(target, filter="tar")


def carries_builders(repo: Path, commit: str) -> bool:
    """Whether the commit carries its own builders, or takes them from the canon."""
    return bool(git(repo, "ls-tree", "--name-only", commit, "o3/view/build.py"))


def canon_commit(repo: Path, commit: str) -> str | None:
    """The `method` commit that renders `commit`, if the builders are not its own."""
    if carries_builders(repo, commit):
        return None
    try:
        return resolve(CANON, "HEAD")
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise RuntimeError(
            f"{commit[:12]} does not carry o3/view/build.py and {CANON} is not a git "
            "checkout: no builders to build with"
        ) from None


def run_build(script: Path, cwd: Path, *args: str) -> None:
    result = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=cwd,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError((result.stdout + result.stderr).strip() or "build failed")


def build_with_commit_builders(
    source: Path, out: Path, commit: str, canon: str | None, accent: str | None = None
) -> None:
    """Build from clean sources: full provenance.

    With the commit's own builders, if it carries them. Otherwise with those of
    the `method` commit `canon`, exported like the sources: neither comes from a
    working tree.
    """
    extra = ("--accent", accent) if accent else ()
    if canon is None:
        run_build(
            source / "o3" / "view" / "build.py",
            source,
            "--out",
            str(out),
            "--commit",
            commit,
            *extra,
        )
        return
    with tempfile.TemporaryDirectory(prefix="view-canon-") as tmp:
        export(CANON, canon, Path(tmp), "o3/view")
        run_build(
            Path(tmp) / "o3" / "view" / "build.py",
            source,
            "--root",
            str(source),
            "--out",
            str(out),
            "--commit",
            commit,
            "--canon",
            canon,
            *extra,
        )


def current(dest: Path) -> str | None:
    """The served version's name, if the pointer names an existing folder."""
    try:
        name = (dest / POINTER).read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return None
    return name if name and (dest / RELEASES / name).is_dir() else None


def served_provenance(dest: Path) -> dict:
    name = current(dest)
    if name is None:
        return {}
    try:
        data = json.loads((dest / RELEASES / name / "provenance.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def served_commit(dest: Path) -> str | None:
    return served_provenance(dest).get("commit")


def served_identity(dest: Path) -> tuple[str | None, str | None, str | None]:
    """Rendered commit, canon commit that rendered it and assigned accent: the version.

    A coordinator that changes a member's color makes the same commit rebuild.
    """
    data = served_provenance(dest)
    return data.get("commit"), data.get("canon"), data.get("accent")


# The adopter's marker: the last canon commit (or tag) adopted.
MARKER = Path("i3") / "method-alignment.md"
_MARKER_FIELD = re.compile(r"^(method_version|method_commit):[ \t]*(\S+)[ \t]*$", re.MULTILINE)


def marker(source: Path) -> dict[str, str]:
    """`method_version` and `method_commit` from the marker's frontmatter, if present."""
    try:
        text = (source / MARKER).read_text(encoding="utf-8")
    except (FileNotFoundError, NotADirectoryError):
        return {}
    if not text.startswith("---"):
        return {}
    head = text[3:].split("\n---", 1)[0]
    return dict(_MARKER_FIELD.findall(head))


def stamp(out: Path, repo: Path, commit: str, source: Path) -> None:
    """Add commit date and marker to the provenance: the group home shows them."""
    path = out / "provenance.json"
    if not path.is_file():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    data["commit_date"] = git(repo, "show", "-s", "--format=%cI", commit)
    found = marker(source)
    if found:
        data["marker"] = found
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def write_atomic(path: Path, text: str) -> None:
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_bytes(text.encode("utf-8"))
    os.replace(tmp, path)


def write_status(dest: Path, **fields: object) -> None:
    served = served_provenance(dest)
    status = {"served": current(dest), "served_commit": served.get("commit")}
    if served.get("commit_date"):
        status["served_date"] = served["commit_date"]
    if served.get("marker"):
        status["served_marker"] = served["marker"]
    status |= fields
    status["time"] = datetime.now(UTC).isoformat(timespec="seconds")
    write_atomic(dest / STATUS, json.dumps(status, indent=2, ensure_ascii=False) + "\n")


def alive(pid: int) -> bool:
    if os.name == "nt":
        # On Windows os.kill(pid, 0) terminates the process: ask the kernel instead.
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.OpenProcess(0x1000, False, pid)  # QUERY_LIMITED_INFORMATION
        if not handle:
            return False
        code = ctypes.c_ulong()
        kernel32.GetExitCodeProcess(handle, ctypes.byref(code))
        kernel32.CloseHandle(handle)
        return code.value == 259  # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def stale(lock: Path) -> bool:
    try:
        if time.time() - lock.stat().st_mtime > STALE_LOCK:
            return True
        pid = int(lock.read_text(encoding="utf-8").strip() or 0)
    except FileNotFoundError:
        return False
    except ValueError:
        # A lock just created and not yet written: respect it.
        return False
    return pid > 0 and not alive(pid)


def acquire(dest: Path) -> bool:
    lock = dest / LOCK
    if stale(lock):
        lock.unlink(missing_ok=True)
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return True


def prune(dest: Path, keep: set[str]) -> None:
    """Remove versions no longer served and leftovers of interrupted builds.

    On Windows a folder with open files cannot be deleted: it waits for the next round.
    """
    for path in (dest / RELEASES).iterdir():
        if path.name not in keep:
            shutil.rmtree(path, ignore_errors=True)


def publish_once(
    repo: Path,
    dest: Path,
    commit: str,
    canon: str | None,
    builder: Builder,
    accent: str | None = None,
) -> str:
    name = f"{datetime.now(UTC):%Y%m%dT%H%M%S}-{commit[:12]}"
    if canon:
        # The same commit rendered by a new canon is another version.
        name += f"-m{canon[:12]}"
    if accent:
        # So is the same commit in another color.
        name += f"-a{accent.lstrip('#').lower()}"
    partial = dest / RELEASES / f"{name}.partial"
    with tempfile.TemporaryDirectory(prefix="view-src-") as tmp:
        source = Path(tmp)
        export(repo, commit, source)
        try:
            builder(source, partial, commit, canon)
            stamp(partial, repo, commit, source)
        except BaseException:
            shutil.rmtree(partial, ignore_errors=True)
            raise
    os.replace(partial, dest / RELEASES / name)
    previous = current(dest)
    write_atomic(dest / POINTER, name + "\n")
    prune(dest, {name, previous} - {None})
    return name


def publish(
    repo: Path,
    dest: Path,
    rev: str = "HEAD",
    builder: Builder | None = None,
    accent: str | None = None,
) -> int:
    """Publish `rev` into `dest`; 0 if the served version is the requested one.

    `accent` is the color the publisher assigns to the view (`--accent`).
    """
    if builder is None:

        def builder(source: Path, out: Path, commit: str, canon: str | None) -> None:
            build_with_commit_builders(source, out, commit, canon, accent)

    (dest / RELEASES).mkdir(parents=True, exist_ok=True)
    if not acquire(dest):
        (dest / PENDING).touch()
        print(f"publish: publication already in progress in {dest}; request queued")
        return 0
    # systemd stops the unit with SIGTERM: it becomes an exit through finally.
    previous_handler = signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try:
        result = 0
        for _ in range(MAX_ROUNDS):
            (dest / PENDING).unlink(missing_ok=True)
            commit = resolve(repo, rev)
            try:
                canon = canon_commit(repo, commit)
            except RuntimeError as error:
                write_status(dest, ok=False, requested=commit, error=str(error))
                print(f"publish: {error}", file=sys.stderr)
                return 1
            if served_identity(dest) == (commit, canon, accent):
                write_status(dest, ok=True, requested=commit)
                print(f"publish: {commit[:12]} already served")
                result = 0
            else:
                try:
                    name = publish_once(repo, dest, commit, canon, builder, accent)
                except Exception as error:  # noqa: BLE001 — the error goes into the status, not lost
                    write_status(dest, ok=False, requested=commit, error=str(error))
                    print(
                        f"publish: build of {commit[:12]} failed; still serving "
                        f"{current(dest) or 'no version'}\n{error}",
                        file=sys.stderr,
                    )
                    result = 1
                except BaseException:
                    # SIGTERM or Ctrl-C: the served version stays, but the status
                    # says the request did not arrive.
                    write_status(dest, ok=False, requested=commit, error="publication interrupted")
                    raise
                else:
                    write_status(dest, ok=True, requested=commit)
                    print(f"publish: published {name}")
                    result = 0
            # A commit that arrived during the build is published now, even if
            # the build just closed failed.
            if not (dest / PENDING).exists() and resolve(repo, rev) == commit:
                return result
        return result
    finally:
        (dest / LOCK).unlink(missing_ok=True)
        signal.signal(signal.SIGTERM, previous_handler)
