"""Reading of the adopters or of the members of a group: history and interface with the canon.

The script is read-only: no subcommand writes and git runs without optional
locks.

Without `--root` the adopters come from `method`'s `world.md`, the register of
the territory. With `--root DIR` they come from the instance of a group: the
`## Members` section of its `world.md`, the same as the group site's, plus the
instance itself (`kb/view-publishing.md`, «Group site»). So the coordinator
reads its own members, and `method` no longer reads the groups it does not
coordinate.

The checkout is recognized by its `origin` remote, among the folders of the
home, because the layout changes from host to host (on `svezia` `~/nixos` is
the work repository, on `deck` the home one); the declared name counts only
without a GitHub remote. An adopter declared `on` another host is not read
from here: it is «off host», and for it the version of the canon it declares
is what counts (`kb/method-development.md`, «Versions»). Only one declared on
this host without a clone is «missing». `show` reads only the files with which
an adopter takes up the canon; the rest of the domain, personal data included,
stays out.
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import re
import socket
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
HERE = socket.gethostname()

Checkout = Path

MISSING = "declared on this host, but without a clone"
OFF_HOST = "off this host: the declared version is what counts"

# The interface of an adopter with the canon: rules, delegation, marker, skills.
INTERFACE = [
    "CLAUDE.md",
    "AGENTS.md",
    "autonomy.md",
    "i3/method-alignment.md",
    ".claude/settings.json",
    ".claude/skills/*/SKILL.md",
    ".codex/skills/*/SKILL.md",
]

ENTRY = re.compile(r"^- \*\*\[([\w-]+)\]\(([^)]*)\)\*\*(.*)")
REPO = re.compile(r"github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$")
CHECKOUT = re.compile(r"checkout\s+`~/([\w.-]+)`(?:\s+on\s+`([\w.-]+)`)?")
MEMBERS = re.compile(r"^## Members[ \t]*\n(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def territory(world: Path) -> str:
    """The text the adopters are read from: the `## Members` section if present, else all."""
    text = world.read_text(encoding="utf-8")
    match = MEMBERS.search(text)
    return match.group("body") if match else text


def declared(world: Path = ROOT / "world.md") -> dict[str, tuple[str | None, str, str | None]]:
    """Name → (GitHub repo `owner/name` or None, declared folder and host), from entries with a checkout."""
    found: dict[str, tuple[str | None, str, str | None]] = {}
    repo: dict[str, str | None] = {}
    for line in territory(world).splitlines():
        if match := ENTRY.match(line):
            repo[match.group(1)] = repo_of(match.group(2))
    # The whole text of the entry: folder and host can be on different lines.
    for name, text in entries(world).items():
        if match := CHECKOUT.search(text):
            found[name] = (repo[name], match.group(1), match.group(2))
    return found


def repo_of(url: str) -> str | None:
    match = REPO.search(url.strip())
    return match.group(1).lower() if match else None


def clones(home: Path = HOME) -> dict[str, Path]:
    """GitHub repo `owner/name` → first checkout of the home with the `origin` remote on it."""
    found: dict[str, Path] = {}
    try:
        folders = sorted(p for p in home.iterdir() if (p / ".git").exists())
    except OSError:
        return found
    for folder in folders:
        repo = repo_of(git(folder, "config", "--get", "remote.origin.url").stdout)
        if repo:
            found.setdefault(repo, folder)
    return found


def adopters(
    world: Path = ROOT / "world.md", home: Path = HOME, instance: Path | None = None
) -> dict[str, Checkout]:
    """Name → local checkout; with an instance, the instance itself first too."""
    found: dict[str, Checkout] = {instance.name: instance} if instance else {}
    present = None
    for name, (repo, folder, _host) in declared(world).items():
        if repo is None:
            if (home / folder / ".git").exists():
                found[name] = home / folder
            continue
        present = clones(home) if present is None else present
        if repo in present:
            found[name] = present[repo]
    return found


def unreadable(
    world: Path = ROOT / "world.md", home: Path = HOME, here: str = HERE
) -> dict[str, str]:
    """Name → reason, for the declared without a clone: off host, or missing here."""
    present = adopters(world, home)
    return {
        name: OFF_HOST if host and host != here else MISSING
        for name, (_repo, _folder, host) in declared(world).items()
        if name not in present
    }


def entries(world: Path = ROOT / "world.md") -> dict[str, str]:
    """Name → whole text of the bold entry of `world.md`, following lines included."""
    found: dict[str, str] = {}
    entry = None
    for line in territory(world).splitlines():
        if match := ENTRY.match(line):
            entry = match.group(1)
            found[entry] = match.group(3)
        elif entry and line.startswith("  "):
            found[entry] += " " + line.strip()
        else:
            entry = None
    return found


# Refs and paths carry no metacharacters: an argument does not become a second command.
SAFE = re.compile(r"^[A-Za-z0-9_./-]+$")


def allowed(path: str) -> bool:
    if ".." in Path(path).parts or not SAFE.match(path):
        return False
    return any(fnmatch.fnmatchcase(path, pattern) for pattern in INTERFACE)


def git(checkout: Checkout, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
    return subprocess.run(
        ["git", "-C", str(checkout), *args], capture_output=True, text=True, env=env, check=False
    )


def commit(checkout: Checkout, ref: str) -> str:
    result = git(checkout, "log", "-1", "--format=%h %ad %s", "--date=iso-strict", ref)
    return result.stdout.strip() if result.returncode == 0 else f"missing ({ref})"


def status(name: str, checkout: Checkout) -> list[str]:
    if not (checkout / ".git").exists():
        return [f"{name}: checkout missing in {checkout}"]
    lines = [f"{name} ({checkout})"]
    lines.append(f"  HEAD         {commit(checkout, 'HEAD')}")
    lines.append(f"  origin/main  {commit(checkout, 'origin/main')}")
    count = git(checkout, "rev-list", "--left-right", "--count", "HEAD...origin/main")
    if count.returncode == 0:
        ahead, behind = count.stdout.split()
        lines.append(f"  against origin/main: {ahead} ahead, {behind} behind")
    tree = git(checkout, "status", "--porcelain")
    if tree.returncode == 0:
        dirty = len(tree.stdout.splitlines())
        lines.append(f"  working tree: {'clean' if not dirty else f'{dirty} files changed'}")
    return lines


def choose(name: str, everyone: dict[str, Checkout], without: dict[str, str]) -> Checkout:
    if name not in everyone:
        if name in without:
            sys.exit(f"{name}: {without[name]}")
        sys.exit(f"unknown adopter: {name}; readable from here: {', '.join(everyone)}")
    return everyone[name]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        epilog="Files readable with show: " + ", ".join(INTERFACE),
    )
    parser.add_argument(
        "--root", type=Path, help="instance of a group: reads the members of its `## Members`"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    p_status = sub.add_parser("status", help="HEAD, origin/main, distance and working tree")
    p_status.add_argument("names", nargs="*", help="adopters; all if omitted")
    p_log = sub.add_parser("log", help="last commits with date and trailers")
    p_log.add_argument("name")
    p_log.add_argument("-n", type=int, default=5)
    p_log.add_argument("--ref", default="HEAD")
    p_show = sub.add_parser("show", help="a file of the interface with the canon")
    p_show.add_argument("name")
    p_show.add_argument("path")
    p_show.add_argument("--ref", default="HEAD")
    args = parser.parse_args(argv)
    if not SAFE.match(getattr(args, "ref", "HEAD")):
        sys.exit(f"ref not allowed: {args.ref}")

    instance = args.root.expanduser().resolve() if args.root else None
    world = (instance or ROOT) / "world.md"
    everyone = adopters(world, instance=instance)
    without = unreadable(world)
    if args.command == "status":
        for name in args.names or [*everyone, *without]:
            if name in without:
                print(f"{name}: {without[name]}")
                continue
            print("\n".join(status(name, choose(name, everyone, without))))
        return 0
    checkout = choose(args.name, everyone, without)
    if args.command == "log":
        fmt = "%h %ad %s%n%(trailers:unfold,separator=%x0a  )"
        result = git(
            checkout, "log", f"-{args.n}", f"--format={fmt}", "--date=iso-strict", args.ref
        )
    else:
        if not allowed(args.path):
            sys.exit(
                f"{args.path} is outside the interface with the canon; readable: "
                + ", ".join(INTERFACE)
            )
        result = git(checkout, "show", f"{args.ref}:{args.path}")
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
