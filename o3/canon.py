"""Read the canon's history for adopters, from a round or in session.

An adopter launches it from the canon's checkout, `python3 method/../o3/canon.py`
(on Windows `~/method/o3/canon.py`: there the `..` is dropped before the
symlink), instead of `git -C <method> log`: the round does not grant `git -C`,
which would bypass the permission patterns (`kb/agent-as-user.md`). It reads
only the `method` checkout, never other adopters, and is read-only by
construction.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORMAT = "%h %ad %s%n%(trailers:unfold,separator=%x0a  )"


def git(*args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, text=True, env=env, check=False
    )


def cursor_error(sha: str) -> str | None:
    """An error message if the cursor is not a method commit, otherwise None."""
    if git("cat-file", "-e", f"{sha}^{{commit}}").returncode:
        return f"{sha} is not a method commit: checkout behind or wrong cursor"
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_log = sub.add_parser("log", help="canon commits with date and trailers")
    p_log.add_argument("--from", dest="cursor", help="the marker's cursor: later commits only")
    p_log.add_argument("-n", type=int, default=20)
    p_log.add_argument("--ref", default="HEAD")
    p_distance = sub.add_parser("distance", help="canon commits that arrived after the cursor")
    p_distance.add_argument("--from", dest="cursor", required=True)
    p_distance.add_argument("--ref", default="HEAD")
    args = parser.parse_args(argv)

    if args.cursor and (error := cursor_error(args.cursor)):
        print(error, file=sys.stderr)
        return 2
    span = f"{args.cursor}..{args.ref}" if args.cursor else args.ref
    if args.command == "distance":
        result = git("rev-list", "--count", span)
    else:
        result = git("log", f"-{args.n}", f"--format={FORMAT}", "--date=iso-strict", span)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
