"""Check of deadlines and recurrences: the contract of `kb/plan.md`, deterministic.

Reads `o1/plan.md` of the repository it is launched from and prints:

- the chronological chain of `## Deadlines` and `## Recurrences`. A recurrence
  is `due` from the date reached and `skipped` when the date plus one cadence
  has also passed. A past date in `## Deadlines` and a past `by` in
  `## Recurrences` count as expired; our own past clock does not. Upcoming
  `by:` terms enter the chain as reviews, without counting as deadlines;
- form findings: every entry of the two sections is an interpreted date or a
  finding with its text, never a silent discard;
- window waits (`!`), at every run and without a distance condition;
- reviews: the past `by:` terms of the glosses, which are not deadlines;
- arrivals to read: every `w` with `arrival:` and no `probe:`, with its task
  and its arrival, so that `perceive` starts from this list and not from a
  window over the channel (`kb/plan.md`, «Wake-up»).

The `from:` of a gloss, the actors or channels its arrival depends on, is read
here and used by `commit_gate.py before`, which looks for those names in the
lines a change adds or removes.

It is a signal, not a gate: it exits with 1 if something expired, with 2 if it
cannot read plan or profile, otherwise with 0. It does not evaluate `probe:`
conditions and takes no commands from the plan.

An adopter launches it from the canon's checkout, in the root of its own
repository: `python3 method/../o3/deadlines.py`. The local profile
`o3/deadlines.toml` is optional and concerns only the `## Deadlines` rows:

    closing_markers = ["done"]   # row done, to be removed from the plan

The grammar of `Next`, cadences and legend is the same as in
`o3/view/sources.py`: `tests/test_deadlines.py` checks it, because the tool does
not depend on the view builders.
"""

from __future__ import annotations

import argparse
import calendar
import re
import sys
import tomllib
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

PLAN = Path("o1/plan.md")
PROFILE = Path("o3/deadlines.toml")
WINDOW = 45

# An interval in days or in calendar months, which have no fixed length.
CADENCES: dict[str, timedelta | int] = {
    "daily": timedelta(days=1),
    "weekly": timedelta(weeks=1),
    "monthly": 1,
    "quarterly": 3,
    "semiannual": 6,
    "yearly": 12,
    "biennial": 24,
}
RECURRENCE_COLUMNS = 5
NEXT = re.compile(r"(by )?(\d{4})-(\d{2})(?:-(\d{2}))?")
LEGEND = re.compile(r"^\s*[-*]\s+[*`]*([wp]\d+)!?[*`]*\s*[—–:→·-]", re.MULTILINE)
INDEX = re.compile(r"\b([wp]\d+)(!?)(?![\w])")
FROM = re.compile(r"\bfrom:\s*(.+?)\s*(?:;|$)")
ARRIVAL = re.compile(r"\barrival:\s*(.+?)\s*(?:;\s*(?:by|from|probe):|$)")
BY = re.compile(r"\bby:(?:\*\*)?\s*(\d{4})-(\d{2})(?:-(\d{2}))?(?![\d-])")
LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")
DEADLINE = re.compile(
    r"^- (?:\*\*)?(?P<by>by )?"
    r"(?P<year>\d{4})-(?P<month>\d{2})(?:-(?P<day>\d{2}))?(?![\d-])"
    r"(?P<note>[^—→]*?)\s*[—→]\s*(?P<text>.*)$"
)


class ProfileError(ValueError):
    """A profile that cannot be read stops the tool, it is not ignored."""


def _day(year: int, month: int, day: int | None) -> date:
    """The month alone counts as its last day (`kb/plan.md`)."""
    return date(year, month, day or calendar.monthrange(year, month)[1])


@dataclass(frozen=True)
class Profile:
    closing_markers: tuple[str, ...] = ()


def read_profile(path: Path) -> Profile:
    if not path.exists():
        return Profile()
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise ProfileError(f"{path}: {error}") from error
    unknown = data.keys() - {"closing_markers"}
    if unknown:
        raise ProfileError(f"{path}: unknown keys {sorted(unknown)}")
    return Profile(tuple(marker.lower() for marker in data.get("closing_markers", [])))


@dataclass(frozen=True)
class Entry:
    """A dated row of the chain; only recurrences have a cadence."""

    date: date
    text: str
    cadence: str | None = None
    month_only: bool = False
    by: bool = True
    closed: bool = False

    def _after(self, cadences: int) -> date:
        """The date plus `cadences` intervals: with the month alone it stays at month end."""
        step = CADENCES[self.cadence or ""]
        if isinstance(step, timedelta):
            return self.date + step * cadences
        months = self.date.year * 12 + self.date.month - 1 + step * cadences
        year, month = months // 12, months % 12 + 1
        last = calendar.monthrange(year, month)[1]
        return date(year, month, last if self.month_only else min(self.date.day, last))

    def missed(self, today: date) -> int:
        missed = 0
        while today > self._after(missed + 1):
            missed += 1
        return missed

    def _recurrence_state(self, today: date) -> str:
        missed = self.missed(today)
        state = f"skipped ({missed})" if missed else "due"
        return f"EXPIRED; {state}" if self.by and self.date < today else state

    def state(self, today: date, window: int) -> str | None:
        """The state to print, `None` if the entry is beyond the window."""
        if self.closed and self.date <= today:
            return "CLOSED_TO_ARCHIVE"
        distance = (self.date - today).days
        if self.cadence and distance <= 0:
            return self._recurrence_state(today)
        if distance < 0:
            return "EXPIRED"
        if distance == 0:
            return "TODAY"
        return f"{distance} days" if distance <= window else None

    def expired(self, today: date, window: int) -> bool:
        state = self.state(today, window) or ""
        return state.startswith(("EXPIRED", "CLOSED_TO_ARCHIVE"))


@dataclass(frozen=True)
class Reading:
    entries: list[Entry]
    findings: list[tuple[str, str]]
    config: int


def _section(text: str, title: str) -> list[str]:
    lines: list[str] = []
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.rstrip() == title
        elif inside:
            lines.append(line)
    return lines


def _bullets(lines: list[str]) -> list[str]:
    """Joins every bullet with its continuations: the formatter wraps anywhere."""
    bullets: list[list[str]] = []
    open_ = False
    for line in lines:
        if line.startswith("- "):
            bullets.append([line])
            open_ = True
        elif open_ and line.startswith("  "):
            bullets[-1].append(line)
        elif line.strip():
            open_ = False
    return [" ".join(part.strip() for part in bullet) for bullet in bullets]


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _separator(cells: list[str]) -> bool:
    return not set("".join(cells)) - set("-: ")


def _deadline_entry(text: str, profile: Profile) -> Entry | None:
    found = DEADLINE.match(text)
    if not found:
        return None
    day = found["day"]
    try:
        when = _day(int(found["year"]), int(found["month"]), int(day) if day else None)
    except ValueError:
        return None
    closed = any(marker in text.lower() for marker in profile.closing_markers)
    return Entry(when, found["text"].strip(), month_only=day is None, closed=closed)


def read_deadlines(text: str, profile: Profile) -> tuple[list[Entry], list[tuple[str, str]]]:
    entries: list[Entry] = []
    findings: list[tuple[str, str]] = []
    for line in _bullets(_section(text, "## Deadlines")):
        entry = _deadline_entry(line, profile)
        if entry is None:
            findings.append(("UNRECOGNIZED_ROW", line))
            continue
        if entries and entry.date < entries[-1].date:
            findings.append(("OUT_OF_ORDER", line))
        entries.append(entry)
    return entries, findings


def _recurrence_entry(cells: list[str]) -> Entry | None:
    next_, cadence, executor, _, title = cells
    found = NEXT.fullmatch(next_)
    if not found or cadence not in CADENCES:
        return None
    by, year, month, day = found.groups()
    try:
        when = _day(int(year), int(month), int(day) if day else None)
    except ValueError:
        return None
    name = LINK.sub(r"\1", title)
    return Entry(
        when,
        f"{name} ({cadence}, {executor})",
        cadence=cadence,
        month_only=day is None,
        by=bool(by),
    )


def read_recurrences(text: str) -> tuple[list[Entry], list[tuple[str, str]], int]:
    entries: list[Entry] = []
    findings: list[tuple[str, str]] = []
    config = 0
    for line in _section(text, "## Recurrences"):
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        if cells[0] == "Next" or _separator(cells):
            continue
        if len(cells) == RECURRENCE_COLUMNS and cells[0] == "config":
            config += 1
            continue
        entry = _recurrence_entry(cells) if len(cells) == RECURRENCE_COLUMNS else None
        if entry is None:
            findings.append(("UNRECOGNIZED_ROW", line.strip()))
        else:
            entries.append(entry)
    return entries, findings, config


def read(text: str, profile: Profile) -> Reading:
    deadlines, deadline_findings = read_deadlines(text, profile)
    recurrences, recurrence_findings, config = read_recurrences(text)
    return Reading(deadlines + recurrences, deadline_findings + recurrence_findings, config)


def task_rows(text: str) -> list[tuple[str, str]]:
    """Pairs (task, dependency) from the table with the `Task` and `Dep.` columns."""
    columns: tuple[int, int] | None = None
    pairs: list[tuple[str, str]] = []
    for line in text.splitlines():
        if not line.startswith("|"):
            columns = None
            continue
        cells = _cells(line)
        if columns is None:
            if "Task" in cells and "Dep." in cells:
                columns = cells.index("Task"), cells.index("Dep.")
            continue
        if not _separator(cells) and len(cells) > max(columns):
            pairs.append((cells[columns[0]], cells[columns[1]]))
    return pairs


def windows(text: str) -> list[tuple[str, str]]:
    """The waits marked `!`: no date would bring them up."""
    return [
        (f"{index}!", task)
        for task, dependency in task_rows(text)
        for index, marked in INDEX.findall(dependency)
        if marked
    ]


@dataclass(frozen=True)
class Wait:
    """The gloss of a `w` or of a `p`, with its review term."""

    index: str
    task: str
    by: date | None
    by_unreadable: bool
    wake_up: bool
    sources: tuple[str, ...] = ()
    arrival: str | None = None
    probe: bool = False

    def finding(self) -> str | None:
        if self.index.startswith("w") and not self.wake_up:
            return "NO_PROBE_OR_ARRIVAL"
        if self.by_unreadable:
            return "INVALID_BY"
        return "NO_BY" if self.by is None else None


def _by(body: str) -> tuple[date | None, bool]:
    found = BY.search(body)
    if found is None:
        return None, "by:" in body
    year, month, day = found.groups()
    try:
        return _day(int(year), int(month), int(day) if day else None), False
    except ValueError:
        return None, True


def _sources(body: str) -> tuple[str, ...]:
    """The names after `from:`, comma separated, without code marks."""
    found = FROM.search(body)
    if found is None:
        return ()
    names = (name.strip().strip("`*").strip() for name in found[1].split(","))
    return tuple(name for name in names if name)


def waits(text: str) -> list[Wait]:
    titles: dict[str, str] = {}
    for task, dependency in task_rows(text):
        for index, _ in INDEX.findall(dependency):
            titles.setdefault(index, task)
    found: list[Wait] = []
    for line in _bullets(text.splitlines()):
        gloss = LEGEND.match(line)
        if gloss is None:
            continue
        index = gloss[1]
        by, unreadable = _by(line)
        probe = "probe:" in line
        arrival = ARRIVAL.search(line)
        found.append(
            Wait(
                index,
                titles.get(index, "—"),
                by,
                unreadable,
                probe or arrival is not None,
                _sources(line),
                arrival[1] if arrival else None,
                probe,
            )
        )
    return found


def _block(title: str, lines: list[str]) -> str:
    return "\n".join(["", title, "", *lines]) + "\n" if lines else ""


def _upcoming_reviews(text: str, today: date, window: int) -> list[tuple[date, str]]:
    """The `by:` terms within the window: our own dates, not deadlines."""
    upcoming: list[tuple[date, str]] = []
    for wait in waits(text):
        if wait.by is None or not 0 <= (wait.by - today).days <= window:
            continue
        distance = (wait.by - today).days
        when = f"in {distance} days" if distance else "today"
        name = wait.index if wait.task == "—" else f"{wait.index} · {wait.task}"
        upcoming.append((wait.by, f"- review {when} — {wait.by.isoformat()} — {name}"))
    return upcoming


def report(text: str, profile: Profile, today: date, window: int) -> tuple[str, bool]:
    reading = read(text, profile)
    chain = [
        (entry.date, f"- {state} — {entry.date.isoformat()} — {entry.text}")
        for entry in reading.entries
        if (state := entry.state(today, window)) is not None
    ]
    chain += _upcoming_reviews(text, today, window)
    if chain:
        lines = [line for _, line in sorted(chain, key=lambda pair: pair[0])]
        output = "\n".join([f"Chain within {window} days of {today.isoformat()}:", "", *lines])
        output += "\n"
    else:
        output = f"No entry within {window} days of {today.isoformat()}.\n"
    output += _block(
        "Form findings, they do not touch the exit code:",
        [f"- {kind} — {line}" for kind, line in reading.findings],
    )
    output += _block(
        "Window waits, the option can close without notice:",
        [f"- {index} — {task}" for index, task in windows(text)],
    )
    reviews: list[str] = []
    for wait in waits(text):
        finding = wait.finding()
        if finding:
            reviews.append(f"- {finding} — {wait.index} — {wait.task}")
        elif wait.by is not None and wait.by < today:
            reviews.append(f"- REVIEW — {wait.index} — by {wait.by.isoformat()} — {wait.task}")
    output += _block("Waits to review, terms are not deadlines:", reviews)
    output += _block(
        "Arrivals to read in perceive, no probe evaluates them:",
        [
            f"- {wait.index} — {wait.task} — {wait.arrival}"
            for wait in waits(text)
            if wait.index.startswith("w") and wait.arrival and not wait.probe
        ],
    )
    output += (
        f"\nRead: {len(reading.entries)} dated entries, {reading.config} config, "
        f"{sum(kind == 'UNRECOGNIZED_ROW' for kind, _ in reading.findings)} unrecognized.\n"
    )
    return output, any(entry.expired(today, window) for entry in reading.entries)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check of the plan's deadlines and recurrences")
    parser.add_argument("--root", type=Path, default=Path("."), help="the repository to read")
    parser.add_argument("--plan", type=Path, default=PLAN, help="relative to --root")
    parser.add_argument("--profile", type=Path, default=PROFILE, help="relative to --root")
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--days", type=int, default=WINDOW)
    args = parser.parse_args(argv)
    try:
        text = (args.root / args.plan).read_text(encoding="utf-8")
        profile = read_profile(args.root / args.profile)
    except (OSError, ProfileError) as error:
        print(f"deadlines: {error}", file=sys.stderr)
        return 2
    output, expired = report(text, profile, args.today, args.days)
    # On Windows a redirected stdout is not UTF-8 and the plan's arrows would break.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(output, end="")
    return 1 if expired else 0


if __name__ == "__main__":
    raise SystemExit(main())
