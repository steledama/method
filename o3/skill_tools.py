"""Quantitative guardian of the skills: deterministic measurements and checks, no judgment.

The criterion lives in the `skill`, `skill-composition` and `agent-as-user`
nodes; this tool produces evidence. Skills are read from
`.claude/skills/*/SKILL.md` (other harnesses' wrappers point there), with
the skills each profile in `o3/skills/` names;
permissions from `.claude/settings.json` (session). Commands and prohibitions
are also collected from `CLAUDE.md` and `AGENTS.md`. The canon is found through
the adopter's `method/` symlink; in `method` the canon is the repo itself.

`permissions` lists, rule by rule, the `deny` and `allow` of
`.claude/settings.json` and of the host-local `.claude/settings.local.json`,
grouped by tool and by the first word of a `Bash` command: a proposal on a
repository's permissions cites these rules, never «the block»
(`kb/agent-as-user.md`).

Command extraction is heuristic: it reads code spans with at least one argument
and the lines of code blocks whose first token is an executable. Candidates
are to be classified, not blindly corrected.
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import importlib.util
import json
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

SKILLS = Path(".claude/skills")
PROFILES = Path("o3/skills")
SETTINGS = Path(".claude/settings.json")
LOCAL_SETTINGS = Path(".claude/settings.local.json")
RULE = re.compile(r"^(\w[\w-]*)(?:\((.*)\))?$", re.DOTALL)
INSTRUCTIONS = (Path("CLAUDE.md"), Path("AGENTS.md"))
GATE = Path("o3/commit_gate.py")
DAYS = 30

SPAN = re.compile(r"`([^`\n]+)`")
FENCE = re.compile(r"^```")
# A pipe counts only between spaces: an attached `before|after` is the
# alternative of a usage form, as `[--scope]` is the optional flag; both make a
# model.
SEPARATORS = re.compile(r"\s*(?:&&|\|\||;)\s*|\s+\|\s+")
PLACEHOLDER = re.compile(r"<[^>]+>|…|\.\.\.|\[-[^\]]*\]|(?<=\w)\|(?=\w)")
VARIABLE = re.compile(r"\$\{?\w+")
# A gesture governed by a negation announces a constraint instead of performing
# it: «without `X`», «do not use `X`», or «`X` … gets them denied». The forms are
# Italian and English: the canon is English, adopters write skills in their own
# language.
_NEGATED_VERBS = r"(?:use|run|launch|execute|call|invoke)"
ANNOUNCE_BEFORE = re.compile(
    r"(?<!\w)(né|senza|niente|mai|non usare|non usarl[oa]|non lanciare|non eseguire|non si concede"
    rf"|without|never(?:\s+{_NEGATED_VERBS})?|nor|no|do(?:\s+not|n't)(?:\s+{_NEGATED_VERBS})?)"
    r"\s+(?:(?:un|uno|una|il|lo|la|l'|i|gli|le|a|an|the)\s+)?$",
    re.IGNORECASE,
)
ANNOUNCE_AFTER = re.compile(
    r"^[^.;:]{0,40}\b(negat\w*|negar\w*|vietat\w*|denied|forbidden|prohibited|not allowed)",
    re.IGNORECASE,
)
COMPOSES = re.compile(r"^\s+composes:\s*(.+)$")
PROHIBITION = re.compile(
    r"\b(non usare|non usarl[oa]|non è concess[oa]|non sono concessi|è negat[oa]|sono negati"
    r"|vietat[oa]|mai usare|non lanciare|non eseguire"
    rf"|do(?:\s+not|n't)\s+(?:{_NEGATED_VERBS}\b|(?=`))|never\s+{_NEGATED_VERBS}\b"
    r"|(?:is|are)\s+(?:denied|not\s+(?:allowed|granted))|forbidden|prohibited)",
    re.IGNORECASE,
)
CALL_VERB = re.compile(
    r"\b(esegui|eseguire|eseguendo|invoca|invocare|invocando|chiama|chiamare|chiamando"
    r"|lancia|lanciare|lanciando|avvia|avviare|avviando|segui|seguire|seguendo"
    r"|usa|usare|usando|passa a|passare a|delega a|delegare a"
    r"|runs?|running|invokes?|invoking|calls?|calling|launch(?:es)?|launching"
    r"|starts?|starting|follows?|following|uses?|using"
    r"|(?:hands?|handing) off to|delegates? to|delegating to|pass(?:es)? to|passing to)\b",
    re.IGNORECASE,
)
REFERENCE = re.compile(r"(?<![\w.])(?:\.\./)*(?:kb|o3|method)/[\w./-]+")
NEXT_EXAMPLE = re.compile(r"^Next: (.+)$")
CONFIRMATION_REASON = re.compile(
    r"(?:reason|review\w*|motivo|riesam\w*)[^.;]{0,60}(?:confirm|conferm)"
    r"|(?:confirm|conferm)\w*[^.;]{0,60}(?:reason|review|motivo|riesam)",
    re.IGNORECASE,
)
OUTSIDE_TRAILER = re.compile(
    r"(?:non|mai) (?:nel trailer|fra le parentesi)|il trailer resta|va nel corpo"
    r"|(?:not|never) in the (?:trailer|parentheses)|goes in the body",
    re.IGNORECASE,
)
LIST_ITEM = re.compile(r"^\s*(?:[-*]|\d+\.)\s")
SHELL_EXECUTABLES = {"git", "python3", "jq", "sed", "grep", "rg", "ls", "cat", "head", "tail"}


@dataclass
class Skill:
    name: str
    path: Path
    lines: list[str]
    branches: list[tuple[str, list[str]]] = field(default_factory=list)
    composes: list[str] | None = None
    profile: tuple[str, list[str]] | None = None

    @property
    def beside(self) -> int:
        return sum(len(lines) for _, lines in self.branches)

    def texts(self) -> list[tuple[str, list[str]]]:
        """SKILL.md under the skill's name, then the files beside it as `skill/file`."""
        return [(self.name, self.lines), *self.branches]


def composition(lines: list[str]) -> list[str] | None:
    """The skills declared in the frontmatter's `metadata: composes:`, or None."""
    if not lines or lines[0] != "---":
        return None
    in_metadata = False
    for line in lines[1:]:
        if line == "---":
            break
        if not line.startswith((" ", "\t")):
            in_metadata = line.startswith("metadata:")
        elif in_metadata and (match := COMPOSES.match(line)):
            return match.group(1).replace(",", " ").split()
    return None


def profile_of(root: Path, name: str) -> tuple[str, list[str]] | None:
    """The skill's profile `o3/skills/<name>.md` as (label, lines), if present.

    A profile adds the domain procedure the round invokes, such as the skills of
    `cycle`'s «domain procedure»: the wrapper keeps the canonical `composes`,
    and the profile carries the local part (`kb/skill.md`). Its calls are read
    as the skill's, and a call with a verb there is a declared composition.
    """
    path = root / PROFILES / f"{name}.md"
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    return (PROFILES / f"{name}.md").as_posix(), lines


def read_skills(root: Path) -> list[Skill]:
    found = []
    for path in sorted((root / SKILLS).glob("*/SKILL.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        # Branches carry procedure as SKILL.md does: commands, prohibitions and
        # trailers are checked there too, or extracting a branch would hide its
        # gestures.
        branches = [
            (
                f"{path.parent.name}/{other.relative_to(path.parent).as_posix()}",
                other.read_text(encoding="utf-8", errors="replace").splitlines(),
            )
            for other in sorted(path.parent.rglob("*"))
            if other.is_file() and other != path and other.suffix in {".md", ".txt"}
        ]
        skill = Skill(path.parent.name, path, lines, branches)
        skill.composes = composition(lines)
        skill.profile = profile_of(root, skill.name)
        found.append(skill)
    return found


def executable(token: str) -> bool:
    if token in SHELL_EXECUTABLES or token.startswith(("o3/", "./")):
        return True
    return bool(re.fullmatch(r"[a-z][\w.+-]*", token)) and shutil.which(token) is not None


def commands(lines: list[str]) -> list[tuple[int, str]]:
    """(line, command) from spans with arguments and from code-block lines."""
    found: list[tuple[int, str]] = []
    in_block = False
    for number, line in enumerate(lines, 1):
        if FENCE.match(line.strip()):
            in_block = not in_block
            continue
        candidates = [line.strip()] if in_block else SPAN.findall(line)
        for text in candidates:
            if not text or (not in_block and " " not in text):
                continue
            if executable(text.split()[0]):
                found.append((number, text))
    return found


def denied_in(path: Path) -> list[str]:
    """The `Bash(…)` deny rules of the session permissions."""
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8")).get("permissions", {})
    return [v[5:-1] for v in data.get("deny", []) if v.startswith("Bash(") and v.endswith(")")]


def group_of(rule: str) -> str:
    """`Bash(git push *)` -> `Bash git`; `WebFetch(domain:x)` -> `WebFetch`."""
    found = RULE.match(rule.strip())
    if found is None:
        return "unreadable"
    tool, inside = found.groups()
    if tool == "Bash" and inside:
        return f"Bash {inside.split()[0]}"
    return tool


def permissions(roots: list[Path]) -> str:
    """Every rule of the permissions, per file, list and group: evidence to cite."""
    out: list[str] = []
    for root in roots:
        out.append(f"# {root.resolve().name}")
        found = False
        for rel in (SETTINGS, LOCAL_SETTINGS):
            path = root / rel
            if not path.exists():
                continue
            found = True
            try:
                data = json.loads(path.read_text(encoding="utf-8")).get("permissions", {})
            except (OSError, json.JSONDecodeError) as error:
                out += ["", f"## {rel.as_posix()}: unreadable ({error})"]
                continue
            for key in ("deny", "ask", "allow"):
                rules = [r for r in data.get(key, []) if isinstance(r, str)]
                if not rules and key == "ask":
                    continue
                out += ["", f"## {rel.as_posix()} — {key}: {len(rules)} rules"]
                groups: dict[str, list[str]] = {}
                for rule in rules:
                    groups.setdefault(group_of(rule), []).append(rule)
                for name in sorted(groups):
                    out.append(f"- {name} ({len(groups[name])}):")
                    out += [f"  - `{rule}`" for rule in groups[name]]
        if not found:
            out += ["", "no permission file"]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def matches(command: str, pattern: str) -> bool:
    pattern = pattern.replace(":*", " *")
    if fnmatch.fnmatchcase(command, pattern):
        return True
    return pattern.endswith(" *") and command == pattern[:-2]


def parts(command: str) -> list[str]:
    text = PLACEHOLDER.sub("X", command)
    pieces = [p.strip() for p in SEPARATORS.split(text) if p.strip()]
    # An o3/ script written without its interpreter runs as the permissions grant it.
    return [f"python3 {p}" if re.match(r"o3/\S+\.py\b", p) else p for p in pieces]


def denied(command: str, deny: list[str]) -> bool:
    return any(matches(p, s) for p in parts(command) for s in deny)


def kind(command: str, line: str) -> str:
    """`announcement` of a constraint, `model` with placeholders, or `command`."""
    quoted = f"`{command}`"
    before = line.split(quoted)[0] if quoted in line else ""
    after = line.split(quoted, 1)[-1] if quoted in line else ""
    if ANNOUNCE_BEFORE.search(before) or ANNOUNCE_AFTER.search(after):
        return "announcement"
    if PLACEHOLDER.search(command) or VARIABLE.search(command):
        return "model"
    return "command"


def calls(skill: Skill, names: set[str]) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """(where, named skill), split into calls with a verb and mentions without.

    `line N` in SKILL.md, `skill/file:N` in a branch or in the profile. The verb is searched in the
    line and in the previous one: a paragraph may wrap before the name. A mention
    without a verb may describe the contract («`/commit` closes it») or be an
    imperative handoff («— `/exec plan`»): it stays a candidate to classify.
    """
    with_verb, without = [], []
    texts = skill.texts() + ([skill.profile] if skill.profile else [])
    for label, lines in texts:
        for number, line in enumerate(lines, 1):
            previous = lines[number - 2] if number > 1 else ""
            where = f"line {number}" if label == skill.name else f"{label}:{number}"
            for name in names - {skill.name}:
                match = re.search(rf"`/{re.escape(name)}\b", line)
                if not match or ANNOUNCE_BEFORE.search(line[: match.start()]):
                    continue
                verb = CALL_VERB.search(line[: match.start()]) or (
                    number > 1 and CALL_VERB.search(previous.split(".")[-1])
                )
                (with_verb if verb else without).append((where, name))
    return with_verb, without


def surfaces(root: Path, skills: list[Skill]) -> list[tuple[str, list[str]]]:
    """Skills, their branches and the session instructions."""
    sources = [(label, lines) for skill in skills for label, lines in skill.texts()]
    for path in INSTRUCTIONS:
        if (root / path).exists() and not (root / path).is_symlink():
            sources.append(
                (path.as_posix(), (root / path).read_text(encoding="utf-8").splitlines())
            )
    return sources


def history(root: Path, path: Path) -> tuple[int | None, int | None]:
    """Lines at birth and DAYS ago, from the file's git history."""
    rel = str(path.relative_to(root))

    def git(*args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
        )
        return result.stdout.strip() if result.returncode == 0 else ""

    def lines_at(sha: str) -> int | None:
        text = git("show", f"{sha}:{rel}") if sha else ""
        return len(text.splitlines()) if text else None

    birth = git("log", "--diff-filter=A", "--format=%H", "--follow", "--", rel).splitlines()
    earlier = git("log", "-1", f"--before={DAYS}.days", "--format=%H", "--", rel)
    return lines_at(birth[-1] if birth else ""), lines_at(earlier)


def canon_of(root: Path) -> Path | None:
    link = root / "method"
    if link.is_symlink() or link.is_dir():
        canon = link.resolve().parent
        if canon != root.resolve() and (canon / SKILLS).is_dir():
            return canon
    return None


def divergence(skill: Skill, canon: Path | None) -> tuple[int, int] | None:
    if canon is None:
        return None
    original = canon / SKILLS / skill.name / "SKILL.md"
    if not original.exists():
        return None
    diff = difflib.ndiff(original.read_text(encoding="utf-8").splitlines(), skill.lines)
    added = removed = 0
    for line in diff:
        added += line.startswith("+ ")
        removed += line.startswith("- ")
    return added, removed


def next_pattern(root: Path, canon: Path | None) -> re.Pattern[str] | None:
    path = (canon or root) / GATE
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location("commit_gate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.NEXT


def next_examples(lines: list[str]) -> list[tuple[int, str]]:
    """Examples of the `Next:` trailer in code blocks and spans."""
    found, block = [], False
    for number, line in enumerate(lines, 1):
        if FENCE.match(line.strip()):
            block = not block
            continue
        candidates = [line.strip()] if block else SPAN.findall(line)
        for text in candidates:
            if m := NEXT_EXAMPLE.match(text.strip()):
                found.append((number, m.group(1)))
    return found


def next_prose(lines: list[str]) -> list[int]:
    """Prose paragraphs binding a confirmation's reason to the trailer without
    saying it stays outside: they invite `(confirmed: <reason>)`, which the gate
    refuses, and a code example would not catch them."""
    found, block, start, text = [], False, 0, ""

    def close() -> None:
        if (
            "trailer" in text
            and CONFIRMATION_REASON.search(text)
            and not OUTSIDE_TRAILER.search(text)
        ):
            found.append(start)

    for number, line in enumerate(lines, 1):
        fence = bool(FENCE.match(line.strip()))
        if fence:
            block = not block
        if block or fence or not line.strip() or LIST_ITEM.match(line):
            close()
            start, text = number, ""
            if block or fence or not line.strip():
                continue
        if not text:
            start = number
        text += " " + line.strip()
    close()
    return found


def audit(root: Path) -> str:
    skills = read_skills(root)
    names = {s.name for s in skills}
    deny = denied_in(root / SETTINGS)
    canon = canon_of(root)
    out = [f"## Skills of {root.resolve().name}", ""]

    out += ["### Size and references", ""]
    for s in sorted(skills, key=lambda s: -len(s.lines)):
        full = [line for line in s.lines if line.strip()]
        references = sum(1 for line in full if REFERENCE.search(line))
        birth, earlier = history(root, s.path)
        pieces = [f"- {s.name}: {len(s.lines)} lines"]
        if s.beside:
            pieces.append(f"{s.beside} in the files beside it")
        pieces.append(f"references to kb/ o3/ method/ in {references}/{len(full)} non-empty lines")
        if birth is not None:
            pieces.append(f"at birth {birth}")
        if earlier is not None:
            pieces.append(f"{DAYS} days ago {earlier}")
        if (diff := divergence(s, canon)) is not None:
            pieces.append(f"against the canon +{diff[0]} −{diff[1]}")
        out.append("; ".join(pieces))
    out.append("")

    out += ["### Commands against the permissions", ""]
    sections: dict[str, list[str]] = {"command": [], "model": [], "announcement": []}
    sources = surfaces(root, skills)
    for label, lines in sources:
        for number, command in commands(lines):
            is_denied = denied(command, deny)
            category = kind(command, lines[number - 1])
            entry = f"- {label}:{number} `{command}`"
            if category == "announcement":
                if not is_denied:
                    sections["announcement"].append(
                        f"{entry} — no deny in the session: announcement without a constraint?"
                    )
                continue
            if is_denied:
                sections[category].append(f"{entry} — denied in the session")
    out += sections["command"] or ["- no command written outside its context's permissions"]
    out += ["", "### Models", ""]
    out.append("Commands with placeholders or variables: often descriptive text, sometimes run.")
    out.append("")
    out += sections["model"] or ["- none outside the permissions"]
    out += ["", "### Announced constraints", ""]
    out.append(
        "Gestures named in a negative context: consistent when the constraint exists, "
        "and then not listed."
    )
    out.append("")
    out += sections["announcement"] or ["- all backed by a constraint"]
    out.append("")

    out += ["### Written prohibitions", ""]
    found = 0
    for label, lines in sources:
        for number, line in enumerate(lines, 1):
            if not PROHIBITION.search(line):
                continue
            spans = SPAN.findall(line)
            if not spans:
                continue

            def governed(rules: list[str], spans: list[str] = spans) -> bool:
                return any(
                    denied(t, rules) if executable(t.split()[0]) else any(t in r for r in rules)
                    for t in spans
                    if t.split()
                )

            if governed(deny):
                state = "with deny"
            else:
                state = "deny not found in the same spelling: constraint elsewhere or gap"
            found += 1
            out.append(f"- {label}:{number} — {state}: {line.strip()[:140]}")
    if not found:
        out.append("- none")
    out.append("")

    out += ["### Trailer examples against the gate", ""]
    pattern = next_pattern(root, canon)
    if pattern is None:
        out.append(f"- `{GATE}` not found in the canon: examples not checked")
    else:
        refused = [
            f"- {label}:{number} `Next: {value}` — the gate refuses it"
            for label, lines in sources
            for number, value in next_examples(lines)
            if not pattern.match(value)
        ]
        out += refused or ["- every `Next:` example passes the gate"]
    out += [
        f"- {label}:{number} — binds the confirmation's reason to the trailer: "
        "the review goes in the body and in the report"
        for label, lines in sources
        for number in next_prose(lines)
    ]
    out.append("")

    out += ["### Composition", ""]
    found = 0
    composite = False
    mentions = []
    for s in skills:
        listed, without = calls(s, names)
        declared = list(s.composes or [])
        # A call with a verb in the profile declares the local part of the
        # composition, the domain procedure the wrapper does not carry.
        profile = f"{s.profile[0]}:" if s.profile else None
        added = sorted(
            {n for w, n in listed if profile and w.startswith(profile) and n not in declared}
        )
        declares = [f"composes: {', '.join(declared)}"] if s.composes is not None else []
        declares += [f"via profile: {', '.join(added)}"] if added else []
        if declares:
            composite = True
            out.append(f"- {s.name} " + "; ".join(declares))
        declared += added
        listed = [(w, n) for w, n in listed if n not in declared]
        without = [(w, n) for w, n in without if n not in declared]
        reason = "composite calling undeclared skills" if declares else "base calling other skills"
        if listed:
            found += 1
            where = ", ".join(f"{name} ({place})" for place, name in listed)
            out.append(f"- {s.name}: {reason} → {where}")
        if without:
            mentions.append(
                f"- {s.name}: " + ", ".join(f"{name} ({place})" for place, name in without)
            )
    if not composite and not found:
        out.append("- no composite declared, no calls between skills")
    elif not found:
        out.append("- no call with a verb outside the declared compositions")
    if mentions:
        out += [
            "",
            "Mentions without a call verb: a described contract or a handoff to return.",
            "",
        ]
        out += mentions
    out.append("")
    out.append(
        "Limits: commands, prohibitions and calls are candidates extracted from the text; "
        "their classification (constraint or gap, base or composite) remains a judgment. "
        "Syntax that looks like a placeholder without being one, such as nix flakes' "
        "`.#user@host`, stays among the commands."
    )
    return "\n".join(out)


def rank(root: Path) -> str:
    """SKILL.md lines in method and in the adopters of `world.md`, largest first."""
    spec = importlib.util.spec_from_file_location("adopters", root / "o3" / "adopters.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    repos = {"method": root, **module.adopters(root / "world.md")}
    entries = []
    for repo, checkout in repos.items():
        for s in read_skills(checkout):
            entries.append((len(s.lines), repo, s.name))
    lines = [f"- {repo} {skill} {n}" for n, repo, skill in sorted(entries, reverse=True)]
    return "\n".join(["## Skill ranking", "", *lines])


SHINGLE = 6
SECTION = re.compile(r"^(?:## |\*\*\d+[a-z]?\. )")
WORD = re.compile(r"[a-z0-9`'’-]+")


def shingles(text: str, k: int = SHINGLE) -> set[tuple[str, ...]]:
    """Runs of k consecutive lowercase words: verbatim repetition, not paraphrase."""
    words = WORD.findall(text.lower())
    return {tuple(words[i : i + k]) for i in range(len(words) - k + 1)}


def sections(lines: list[str]) -> list[tuple[str, int, list[str]]]:
    """(title, first line, lines): split at `## ` headings and bold numbered steps."""
    found, title, start, body = [], "preamble", 1, []
    for number, line in enumerate(lines, 1):
        if SECTION.match(line):
            found.append((title, start, body))
            title, start, body = line.strip("#* ").strip(), number, []
        body.append(line)
    found.append((title, start, body))
    return [entry for entry in found if shingles("\n".join(entry[2]))]


def nodes_of(root: Path) -> dict[str, set[tuple[str, ...]]]:
    """Shingles of the local `kb/` nodes and, in an adopter, of the canon's."""
    dirs = [root / "kb"]
    if (link := root / "method").exists() and link.resolve() != dirs[0].resolve():
        dirs.append(link)
    found = {}
    for directory in dirs:
        prefix = "" if directory == dirs[0] else "method/"
        for path in sorted(directory.glob("*.md")):
            found[prefix + path.name] = shingles(path.read_text(encoding="utf-8"))
    return found


def repeat(root: Path, only: str | None = None) -> str:
    """Per section, the share of its shingles found in nodes and in other skills."""
    skills = read_skills(root)
    nodes = nodes_of(root)
    every_node = set().union(*nodes.values()) if nodes else set()
    own = {s.name: shingles("\n".join(s.lines)) for s in skills}
    out = [
        "## Repetition in the skills",
        "",
        f"Share of each section's {SHINGLE}-word runs also found in `kb/` nodes and in the",
        "other skills, with the nodes sharing most. Limit: verbatim only, a paraphrase",
        "of a node escapes; reading decides whether a repeated rule is a cut.",
    ]
    for skill in skills:
        if only and skill.name != only:
            continue
        others = set().union(*(v for k, v in own.items() if k != skill.name))
        out += ["", f"### {skill.name}", ""]
        for title, start, body in sections(skill.lines):
            runs = shingles("\n".join(body))
            top = sorted(((len(runs & v), n) for n, v in nodes.items()), reverse=True)[:2]
            near = ", ".join(f"{n} {c}" for c, n in top if c)
            out.append(
                f"- {title[:50]} (line {start}, {len(body)} lines): "
                f"{100 * len(runs & every_node) // len(runs)}% in nodes, "
                f"{100 * len(runs & others) // len(runs)}% in other skills"
                + (f"; {near}" if near else "")
            )
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_audit = sub.add_parser("audit", help="measurements and checks on the repo's skills")
    p_audit.add_argument("--root", type=Path, default=Path("."))
    p_rank = sub.add_parser("rank", help="lines of the skills in method and in the adopters")
    p_rank.add_argument("--root", type=Path, default=Path("."))
    p_repeat = sub.add_parser(
        "repeat", help="per section, verbatim repetition of the nodes and of the other skills"
    )
    p_repeat.add_argument("--root", type=Path, default=Path("."))
    p_repeat.add_argument("--skill", help="only this skill")
    p_perm = sub.add_parser(
        "permissions", help="allow and deny rule by rule, grouped by tool and command"
    )
    p_perm.add_argument("--root", type=Path, action="append", help="repeatable; default .")
    args = parser.parse_args(argv)
    if args.command == "audit":
        print(audit(args.root))
    elif args.command == "permissions":
        print(permissions(args.root or [Path(".")]), end="")
    elif args.command == "rank":
        print(rank(args.root))
    else:
        print(repeat(args.root, args.skill))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
