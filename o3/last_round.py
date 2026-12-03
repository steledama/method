"""The last round of the repository and the last `Next:`, without writing a `git log`.

The two readings with which `eval` and `exec` open the round cost a denial
almost at every round, in four repositories: the spelling with `--grep` or
`--format=%(trailers:…)` without quotes has parentheses that the harness
denies (13 rounds between 06 and 12/11/2026). The rule was already in the
skills, written quoted, and the agent lost it anyway: a recurrence after the
adoption asks for a tool that makes the spelling unnecessary, not another
sentence. This is the tool: a command granted by name, with no arguments to
quote.

It runs in the repository of the current folder, read-only. The round is the
last commit with subject `docs(cycle)` and an `Outcomes:` trailer (the form of
`/cycle`): a session commit on cycle files is not one. `Next:` is the last
trailer with that name, also of a session commit. With `--body` it also prints
the whole message of the round's commit.
"""

from __future__ import annotations

import argparse
import subprocess
import sys

FIELD, ENTRY = "\x1f", "\x1e"
FORMAT = (
    FIELD.join(
        [
            "%h",
            "%cd",
            "%s",
            "%(trailers:key=Outcomes,valueonly,separator=%x20)",
            "%(trailers:key=Next,valueonly,separator=%x20)",
            "%B",
        ]
    )
    + ENTRY
)
LIMIT = 500  # commits read backwards


def history(limit: int = LIMIT, root: str = ".") -> list[list[str]]:
    result = subprocess.run(
        [
            "git",
            "-C",
            root,
            "log",
            f"-{limit}",
            f"--format={FORMAT}",
            "--date=format:%Y-%m-%d %H:%M",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        sys.exit(result.stderr.strip() or "git log failed")
    entries = [e.strip("\n") for e in result.stdout.split(ENTRY) if e.strip()]
    return [e.split(FIELD) for e in entries]


def last(entries: list[list[str]], body: bool = False) -> list[str]:
    lines = []
    round_ = next((e for e in entries if e[2].startswith("docs(cycle)") and e[3].strip()), None)
    if round_:
        lines.append(f"round: {round_[0]} {round_[1]} {round_[2]}")
        lines.append(f"Outcomes: {round_[3].strip()}")
        if body:
            lines += ["", round_[5].strip(), ""]
    else:
        lines.append(f"round: no docs(cycle) commit with Outcomes: in the last {LIMIT}")
    next_ = next((e for e in entries if e[4].strip()), None)
    if next_:
        lines.append(f"Next: {next_[4].strip()} ({next_[0]} {next_[1]})")
    else:
        lines.append(f"Next: no trailer in the last {LIMIT} commits")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", help="the repository to read")
    parser.add_argument("--body", action="store_true", help="whole message of the round")
    args = parser.parse_args(argv)
    print("\n".join(last(history(root=args.root), args.body)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
