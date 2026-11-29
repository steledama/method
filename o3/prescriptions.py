"""Closing of a prescription adopted by all the adopters.

`check <name>` says for every adopter of `world.md` whether the marker
`i3/method-alignment.md` gives it as adopted, on HEAD or on `origin/main`. An
adopter declared on another host is not read: for it the version of the canon
it declares is what counts (`kb/method-development.md`, «Versions»), and it
does not stop the closing. One declared on this host without a clone stops it
instead. With `--root DIR` the coordinator of a group checks its own members
and the instance (`o3/adopters.py`), without closing: closing is an act of
`method`. `close <name>` repeats the check and only if it passes removes file
and entry from `o3/prescriptions.md`, staged. References elsewhere are left to
the caller.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adopters import OFF_HOST, adopters, git, unreadable

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "o3" / "prescriptions.md"
MARKER = "i3/method-alignment.md"
NAME = re.compile(r"^[a-z0-9-]+$")
# «adopted», unless denied: «not adopted», «not yet adopted», «has not been adopted».
ADOPTED = re.compile(r"(\bnot\s+(?:(?:yet|been)\s+)*)?adopted", re.IGNORECASE)
ENTRY_START = re.compile(r"^\s*(?:[-*+]|\d+[.)]|#+)\s")


def entries(text: str) -> list[str]:
    """The entries of the marker: paragraphs and list items, with wrapped lines joined."""
    found: list[list[str]] = []
    for line in text.splitlines():
        if not line.strip():
            found.append([])
        elif ENTRY_START.match(line) or not found:
            found.append([line.strip()])
        else:
            found[-1].append(line.strip())
    return [" ".join(e) for e in found if e]


def names(entry: str, name: str) -> bool:
    """The name in backticks, also as a path or a file, or as the target of a link."""
    n = re.escape(name)
    forms = rf"`(?:[^`\s]*/)?{n}(?:\.md)?`|\]\((?:[^)\s]*/)?{n}\.md\)"
    return re.search(forms, entry) is not None


def adopted(text: str, name: str) -> bool:
    """An entry of the marker names the prescription and gives it as adopted, without denying it."""
    return any(
        names(e, name) and any(m.group(1) is None for m in ADOPTED.finditer(e))
        for e in entries(text)
    )


def outcomes(name: str, instance: Path | None = None) -> dict[str, bool | str]:
    """Adopter → adopted or not, or the reason why it cannot be read from here."""
    world = (instance or ROOT) / "world.md"
    found: dict[str, bool | str] = {}
    for adopter, checkout in adopters(world, instance=instance).items():
        texts = (git(checkout, "show", f"{ref}:{MARKER}").stdout for ref in ("HEAD", "origin/main"))
        found[adopter] = any(adopted(t, name) for t in texts)
    return found | unreadable(world)


def passes(found: dict[str, bool | str]) -> bool:
    """Adopted by whoever can be read; off host follows the version, missing stops."""
    return all(ok is True or ok == OFF_HOST for ok in found.values())


def without_entry(index: str, name: str) -> str | None:
    """The index without the entry that points to `<name>.md`, or None if there is none."""
    lines = index.splitlines(keepends=True)
    link = next((i for i, line in enumerate(lines) if f"]({name}.md)" in line), None)
    if link is None:
        return None
    start = link
    while start > 0 and not lines[start].startswith("- ["):
        start -= 1
    end = link + 1
    while end < len(lines) and lines[end].startswith("  "):
        end += 1
    return "".join(lines[:start] + lines[end:])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=["check", "close"])
    parser.add_argument("name", help="name of the file in o3/, without .md")
    parser.add_argument(
        "--root", type=Path, help="instance of a group: checks the members of its `## Members`"
    )
    args = parser.parse_args(argv)
    instance = args.root.expanduser().resolve() if args.root else None
    if instance and args.command == "close":
        print("close is an act of method: with --root it only checks")
        return 2
    if not NAME.match(args.name) or not (ROOT / "o3" / f"{args.name}.md").exists():
        print(f"unknown prescription: o3/{args.name}.md")
        return 2
    found = outcomes(args.name, instance)
    label = {True: "adopted", False: "not adopted"}
    for adopter, ok in found.items():
        print(f"{adopter}: {label.get(ok, ok)}")
    if not passes(found):
        return 1
    if args.command == "check":
        return 0
    new = without_entry(INDEX.read_text(encoding="utf-8"), args.name)
    if new is None:
        print(f"entry of {args.name} missing in o3/prescriptions.md: nothing to close")
        return 2
    INDEX.write_text(new, encoding="utf-8")
    for command in (["rm", "-q", f"o3/{args.name}.md"], ["add", "o3/prescriptions.md"]):
        subprocess.run(["git", "-C", str(ROOT), *command], check=True)
    print(f"closed: o3/{args.name}.md removed and entry dropped from the index, staged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
