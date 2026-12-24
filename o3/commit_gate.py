"""Deterministic gate of /commit: formatters and checks before, trailers after.

The `commit` skill keeps the judgment (delegation, filing back, message,
`Autonomy`); here is what a machine checks by itself, launchable from any
harness, from a terminal or from a git hook (`kb/skill-composition.md`).

- `before [--scope FILE...]`: formats the changed files and runs the checks of
  the profile. With the scope (the files of the session, globs too) it
  compares before writing: a file changed outside the scope exits with 3
  without formatting anything, because it belongs to another session. It
  then prints the waits of `o1/plan.md` whose `from:` names an actor or a
  channel that the change adds or removes outside the plan: feedback at the
  moment of a decision, without failing (`kb/plan.md`, «Wake-up»). At the
  end it records the fingerprint of the working tree in
  `.git/commit-gate-fingerprint`;
- `check`: right before staging, compares the working tree with the
  fingerprint of `before`; a file changed or appeared in the meantime exits
  with 3;
- `after`: checks the trailers of the last commit. It warns, without failing,
  if `Next:` skips the first ready row of `o1/plan.md` or if `none (…)` mixes
  the forms.

The profile is local, the repository's `o3/commit_gate.toml`: formatters by
glob and checks, always or when a glob changes, with the output that makes
them fail. An adopter launches the script from the canon's checkout with its
own profile.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

PROFILE = Path("o3/commit_gate.toml")
PLAN = Path("o1/plan.md")
STAGES = {"perceive", "interpret", "compare", "plan", "specify", "perform"}
IMPACTS = ["low", "medium", "high"]
NEXT = re.compile(r"none \(.+\)$|.+ \((confirmed|changed, was .+; .+)\)$")
NEXT_TASK = re.compile(r"(.+?) \((?:confirmed|changed, was .+; .+)\)$")
REASONED_CONFIRMATION = re.compile(r"\(confirmed[^)]")
MIXED_NONE = re.compile(r"none \((?:confirmed|changed)\b")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
COAUTHORSHIP = re.compile(r"^(co-authored-by|generated-by|assisted-by)$", re.IGNORECASE)
OUT_OF_SCOPE = 3
FINGERPRINT = "commit-gate-fingerprint"


def run(args: list[str], root: Path) -> subprocess.CompletedProcess:
    """Runs with the resolved path: on Windows CreateProcess does not find
    `prettier.cmd`, and the output of system commands may not be UTF-8."""
    executable = shutil.which(args[0]) or args[0]
    return subprocess.run(
        [executable, *args[1:]],
        cwd=root,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def changed(root: Path) -> list[str]:
    """Modified, added or untracked files, removed ones excluded."""
    output = run(["git", "status", "--porcelain", "--untracked-files=all"], root).stdout
    files = []
    for line in output.splitlines():
        state, path = line[:2], line[3:]
        if "D" in state:
            continue
        files.append(path.split(" -> ")[-1].strip('"'))
    return files


def in_scope(path: str, scope: list[str]) -> bool:
    """An exact path, a glob, or a directory that contains the path."""
    return any(
        path == entry or fnmatch.fnmatch(path, entry) or path.startswith(entry.rstrip("/") + "/")
        for entry in scope
    )


def normalize_scope(scope: list[str]) -> list[str]:
    entries = []
    for entry in scope:
        entry = entry.replace("\\", "/")
        while entry.startswith("./"):
            entry = entry[2:]
        entries.append(entry)
    return entries


def fingerprint(root: Path) -> dict[str, str]:
    """Path and content hash of the changed files: what staging will take."""
    entries = {}
    for path in sorted(changed(root)):
        file = root / path
        entries[path] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "-"
    return entries


def fingerprint_file(root: Path) -> Path:
    folder = run(["git", "rev-parse", "--absolute-git-dir"], root).stdout.strip()
    return Path(folder) / FINGERPRINT


def check(root: Path) -> int:
    file = fingerprint_file(root)
    if not file.exists():
        print("fingerprint missing: run `commit_gate.py before` first")
        return OUT_OF_SCOPE
    expected = json.loads(file.read_text(encoding="utf-8"))
    current = fingerprint(root)
    different = sorted(
        p for p in expected.keys() | current.keys() if expected.get(p) != current.get(p)
    )
    if different:
        print("working tree changed after the gate: " + ", ".join(different))
        print("do not stage: another session is writing in the checkout")
        return OUT_OF_SCOPE
    print("fingerprint ok")
    return 0


def changed_lines(root: Path) -> dict[str, list[str]]:
    """The lines the change adds or removes, per file: tracked against HEAD,
    untracked whole."""
    lines: dict[str, list[str]] = {}
    diff = run(["git", "diff", "HEAD", "--unified=0", "--no-color", "--no-ext-diff"], root)
    current = None
    for line in diff.stdout.splitlines():
        if line.startswith("diff --git "):
            current = line.split(" b/", 1)[-1]
        elif line.startswith(("+++", "---")):
            continue
        elif current and line[:1] in "+-":
            lines.setdefault(current, []).append(line[1:])
    untracked = run(["git", "ls-files", "--others", "--exclude-standard"], root).stdout
    for path in untracked.splitlines():
        file = root / path
        try:
            lines[path] = file.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
    return lines


def _deadlines():
    """The plan reader lives beside this tool: the grammar of the waits is one."""
    path = Path(__file__).with_name("deadlines.py")
    spec = importlib.util.spec_from_file_location("deadlines", path)
    if spec is None or not path.exists():
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("deadlines", module)
    spec.loader.exec_module(module)
    return module


def touched_waits(root: Path) -> list[str]:
    """The waits whose `from:` names something the change adds or removes."""
    plan = root / PLAN
    reader = _deadlines()
    if reader is None or not plan.exists():
        return []
    waits = [w for w in reader.waits(plan.read_text(encoding="utf-8")) if w.sources]
    if not waits:
        return []
    lines = {p: ls for p, ls in changed_lines(root).items() if p != PLAN.as_posix()}
    found = []
    for wait in waits:
        for name in wait.sources:
            pattern = re.compile(rf"(?<![\w-]){re.escape(name)}(?![\w-])", re.IGNORECASE)
            files = sorted(p for p, ls in lines.items() if any(pattern.search(x) for x in ls))
            if files:
                found.append(
                    f"wait {wait.index} ({wait.task}) depends on {name}, named in this change: "
                    + ", ".join(files)
                    + " — can its arrival still happen?"
                )
    return found


def profile(root: Path) -> dict:
    path = root / PROFILE
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def before(root: Path, scope: list[str] | None = None) -> int:
    conf = profile(root)
    files = changed(root)
    if scope is not None:
        scope = normalize_scope(scope)
        outside = [f for f in files if not in_scope(f, scope)]
        if outside:
            # Before any write: those files belong to another session.
            print("files changed outside the scope, nothing formatted: " + ", ".join(outside))
            return OUT_OF_SCOPE
    for line in touched_waits(root):
        print(line)
    failed = 0
    if not conf:
        print(f"profile {PROFILE} missing: no formatter or check declared")
    for fmt in conf.get("formatter", []):
        chosen = [f for f in files if fnmatch.fnmatch(f, fmt["glob"])]
        if not chosen:
            continue
        if shutil.which(fmt["command"][0]) is None:
            print(f"formatter not available, skipped: {fmt['command'][0]} ({fmt['glob']})")
            continue
        result = run([*fmt["command"], *chosen], root)
        state = "ok" if result.returncode == 0 else f"error {result.returncode}"
        print(f"formatter {' '.join(fmt['command'])}: {len(chosen)} files, {state}")
        if result.returncode:
            failed += 1
            print(result.stdout + result.stderr, end="")
    for ctrl in conf.get("check", []):
        when = ctrl.get("when")
        if when and not any(fnmatch.fnmatch(f, when) for f in files):
            print(f"check {' '.join(ctrl['command'])}: not due ({when} unchanged)")
            continue
        if shutil.which(ctrl["command"][0]) is None:
            failed += 1
            print(f"check {' '.join(ctrl['command'])}: not available, FAILED")
            continue
        result = run(ctrl["command"], root)
        output = result.stdout + result.stderr
        rule = ctrl.get("fails_if")
        fails = result.returncode != 0 or bool(rule and re.search(rule, output, re.MULTILINE))
        print(f"check {' '.join(ctrl['command'])}: {'FAILED' if fails else 'ok'}")
        if fails:
            failed += 1
            print(output[-3000:], end="" if output.endswith("\n") else "\n")
    fingerprint_file(root).write_text(json.dumps(fingerprint(root), indent=1), encoding="utf-8")
    return 1 if failed else 0


def trailers(root: Path, ref: str = "HEAD") -> list[tuple[str, str]]:
    output = run(["git", "log", "-1", "--format=%(trailers:unfold)", ref], root).stdout
    pairs = []
    for line in output.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            pairs.append((key.strip(), value.strip()))
    return pairs


def trailer_errors(pairs: list[tuple[str, str]]) -> list[str]:
    values: dict[str, list[str]] = {}
    for key, value in pairs:
        values.setdefault(key, []).append(value)
    errors = [f"co-authorship or attribution trailer: {k}" for k in values if COAUTHORSHIP.match(k)]
    autonomy = values.get("Autonomy", [])
    if autonomy not in (["agreed"], ["agent"]):
        errors.append(f"Autonomy must be one, agreed or agent: {autonomy or 'missing'}")
    agent = autonomy == ["agent"]
    impact = values.get("Impact", [])
    if agent:
        if len(impact) != 1 or impact[0] not in IMPACTS:
            errors.append(f"Impact must be one of {', '.join(IMPACTS)}: {impact or 'missing'}")
        if not values.get("Impact-reason"):
            errors.append("Impact-reason missing with Autonomy: agent")
    elif impact or values.get("Impact-reason"):
        errors.append("Impact and Impact-reason apply only with Autonomy: agent")
    for outcomes in values.get("Outcomes", []):
        for entry in outcomes.split():
            stage, _, outcome = entry.partition("=")
            if stage not in STAGES or outcome not in {"matter", "empty"}:
                errors.append(f"invalid Outcomes entry: {entry}")
    for next_ in values.get("Next", []):
        if not NEXT.match(next_) and REASONED_CONFIRMATION.search(next_):
            errors.append(
                "Next: (confirmed) takes no reason, the review goes in the body "
                f"of the commit and in the report: {next_}"
            )
        elif not NEXT.match(next_):
            errors.append(f"Next without (confirmed), (changed, was …; …) or none (…): {next_}")
    return errors


def plan_rows(text: str) -> list[tuple[str, str]]:
    """Pairs (Task, Dep.) of the task table, in order; a markdown link in the
    cell counts as its text."""
    columns: list[str] = []
    rows = []
    for line in text.splitlines():
        if not line.startswith("|"):
            if columns:
                break
            continue
        cells = [LINK.sub(r"\1", c).strip() for c in line.strip().strip("|").split("|")]
        if not columns:
            if "Task" in cells and "Dep." in cells:
                columns = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        entry = dict(zip(columns, cells))
        rows.append((entry.get("Task", ""), entry.get("Dep.", "")))
    return rows


def first_ready(text: str) -> str | None:
    """Title of the first row with `Dep.` at `—` in the task table."""
    return next((task for task, dep in plan_rows(text) if dep == "—"), None)


def next_warnings(pairs: list[tuple[str, str]], root: Path) -> list[str]:
    """`Next:` against the queue: skipping the first ready row is allowed
    (strategic reading of `exec plan`), but it must be seen and justified."""
    warnings = [
        f"warning: Next {value} mixes the forms; none (<reason>) takes only the reason"
        for key, value in pairs
        if key == "Next" and MIXED_NONE.match(value)
    ]
    plan = root / PLAN
    if not plan.exists():
        return warnings
    text = plan.read_text(encoding="utf-8")
    ready = first_ready(text)
    tasks = {task for task, _ in plan_rows(text)}
    for key, value in pairs:
        found = NEXT_TASK.match(value) if key == "Next" else None
        if not found or found.group(1) == ready:
            continue
        if found.group(1) not in tasks:
            warnings.append(
                f"warning: Next {found.group(1)} is not a row of {PLAN}; "
                "without ready tasks the form is none (<reason>)"
            )
        elif ready is None:
            warnings.append(f"warning: Next {found.group(1)} with no ready row in {PLAN}")
        else:
            warnings.append(
                f"warning: Next {found.group(1)} skips the first ready row "
                f"of {PLAN}, {ready}: the body names the skipped row and the reason"
            )
    return warnings


def after(root: Path) -> int:
    pairs = trailers(root)
    errors = trailer_errors(pairs)
    for error in errors:
        print(error)
    for warning in next_warnings(pairs, root):
        print(warning)
    published = run(["git", "log", "--oneline", "@{u}..HEAD"], root)
    if errors:
        if published.returncode == 0 and published.stdout.strip():
            print("commit not published: correctable before the push, with amend where allowed")
        else:
            print("commit already published or without upstream: not rewritten, declared")
        return 1
    print("trailers ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."))
    sub = parser.add_subparsers(dest="command", required=True)
    p_before = sub.add_parser("before", help="formatters and checks on the changed files")
    p_before.add_argument(
        "--scope", nargs="+", help="the files of the session; outside the scope exits with 3"
    )
    sub.add_parser("check", help="before staging: working tree equal to the fingerprint")
    sub.add_parser("after", help="trailers of the last commit")
    args = parser.parse_args(argv)
    if args.command == "check":
        return check(args.root)
    return before(args.root, args.scope) if args.command == "before" else after(args.root)


if __name__ == "__main__":
    sys.exit(main())
