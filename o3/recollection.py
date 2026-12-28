"""Recollection: the group's episodes, derived from harness transcripts.

The episodes of the sessions already exist outside the project: Claude Code
keeps a transcript per session in `~/.claude/projects/`, on the host that ran
it and with the harness's own retention. This tool is meant to bring them
under the project's control, not to add one more copy of them in a hidden
dotfile (`autonomy.md`, «Recollection»; `kb/recollection.md`):

- **derived, never a source**: `build` drops and rebuilds the whole file from
  the transcripts; deleting it loses nothing the transcripts do not have;
- **declared location**: there is no default path. The host declares where
  the file lives (for the home group, in `nixos`), and `build` refuses a path
  inside a Git working tree, because the file must not end up in a checkout;
- **short excerpts and references, never whole transcripts**: an event keeps
  at most `EXCERPT` characters, and the episode points to its source file;
- **read only on request**: `search`, `episode` and `refs` are what the agent
  runs in session when the custodian asks, and it cites the episode it used.

Git comes first: a question that keeps coming back becomes a versioned field
(a trailer, a line in the round's commit body), it does not stay here.

Only Claude Code transcripts are read: no Codex session was available to
check that format, and a guessed format would be read wrongly without errors.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import socket
import sqlite3
import sys
import tempfile
from pathlib import Path

EXCERPT = 300
SCHEMA = """
CREATE TABLE episode (
    id TEXT PRIMARY KEY,
    harness TEXT NOT NULL,
    host TEXT NOT NULL,
    repo TEXT,
    cwd TEXT,
    source TEXT NOT NULL,
    started TEXT,
    ended TEXT
);
CREATE TABLE event (
    episode TEXT NOT NULL REFERENCES episode(id),
    seq INTEGER NOT NULL,
    ts TEXT,
    kind TEXT NOT NULL,
    actor TEXT NOT NULL,
    excerpt TEXT NOT NULL,
    PRIMARY KEY (episode, seq)
);
CREATE TABLE ref (
    episode TEXT NOT NULL,
    seq INTEGER NOT NULL,
    kind TEXT NOT NULL,
    value TEXT NOT NULL
);
CREATE INDEX ref_value ON ref(value);
"""

DENIAL = ("Permission to use", "The user doesn't want to proceed")
MESSAGE_SENT = re.compile(r"\btuios\s+(send-agent-message|ask-agent|ask-human)\b")
MESSAGE_READ = re.compile(r"\btuios\s+read-agent-messages\b")
COMMIT_CMD = re.compile(r"\bgit\s+(?:-C\s+\S+\s+)?commit\b")
# `git commit -q` prints nothing: the SHA is then in what the same command
# prints after it. The forms, one per line: `[main 4fd755c] x` or
# `4fd755c x` (commit, log --oneline); `commit <40>` (log); a SHA alone
# (rev-parse, --format=%h), where a short one needs a letter and a digit, not
# to take a count or a word for a commit; the new end of a pushed range. A
# range into `origin/` is a fetch: other people's commits.
COMMIT_SHA = (
    re.compile(r"^(?:\[\S+ (?:\(root-commit\) )?)?([0-9a-f]{7,12})\]? \S", re.M),
    re.compile(r"^(?:commit )?([0-9a-f]{40})\b", re.M),
    re.compile(r"^(?=\d*[a-f])(?=[a-f]*\d)([0-9a-f]{7,12})[ \t]*$", re.M),
    re.compile(r"^[ \t+]*[0-9a-f]{7,40}\.{2,3}([0-9a-f]{7,40})[ \t]+\S+ -> (?!origin/)\S", re.M),
)
ISSUE = re.compile(r"(?:\bgh\s+(?:issue|pr)\s+\w+\s+|/(?:issues|pull)/)(\d+)\b")


def excerpt(text: str) -> str:
    return " ".join(text.split())[:EXCERPT]


def commit_shas(text: str) -> list[str]:
    """The commits an output names, each once in its longest form."""
    found: dict[str, str] = {}
    for pattern in COMMIT_SHA:
        for sha in pattern.findall(text):
            found[sha[:7]] = max(found.get(sha[:7], ""), sha, key=len)
    return list(found.values())


def result_text(block: dict) -> str:
    content = block.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict))
    return ""


def inside_worktree(path: Path) -> bool:
    return any((parent / ".git").exists() for parent in [path.parent, *path.parent.parents])


def read_episode(source: Path, host: str):
    """Return (episode row, events, refs) from one Claude Code transcript."""
    events: list[tuple] = []
    refs: list[tuple] = []
    cwd = None
    stamps: list[str] = []
    pending: dict[str, tuple[str, str]] = {}  # tool_use id -> (tool, command)

    def add(ts, kind, actor, text, ref_text=""):
        seq = len(events)
        events.append((seq, ts, kind, actor, excerpt(text)))
        for sha in commit_shas(ref_text) if kind == "commit" else []:
            refs.append((seq, "commit", sha))
        for number in ISSUE.findall(ref_text or text):
            refs.append((seq, "issue", f"#{number}"))

    with source.open(encoding="utf-8") as lines:
        for line in lines:
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("type") not in ("user", "assistant"):
                continue
            message = record.get("message")
            if not isinstance(message, dict) or record.get("isMeta"):
                continue
            cwd = cwd or record.get("cwd")
            ts = record.get("timestamp")
            if ts:
                stamps.append(ts)
            side = record.get("isSidechain")
            content = message.get("content")
            if record["type"] == "user" and isinstance(content, str):
                add(ts, "prompt", "custodian", content)
                continue
            if not isinstance(content, list):
                continue
            for block in content:
                kind = block.get("type")
                if record["type"] == "assistant" and kind == "text":
                    add(ts, "report", "subagent" if side else "agent", block.get("text", ""))
                elif kind == "tool_use":
                    name, data = block.get("name", ""), block.get("input") or {}
                    command = data.get("command", "") if isinstance(data, dict) else ""
                    pending[block.get("id", "")] = (name, command)
                    actor = "subagent" if side else "agent"
                    if name == "Skill":
                        add(ts, "skill", actor, f"/{data.get('skill', '')} {data.get('args', '')}")
                    elif name == "AskUserQuestion":
                        questions = data.get("questions") or []
                        add(
                            ts,
                            "question",
                            actor,
                            " | ".join(q.get("question", "") for q in questions),
                        )
                    elif MESSAGE_SENT.search(command):
                        add(ts, "message", actor, command)
                    elif ISSUE.search(command):
                        add(ts, "issue", actor, command)
                elif kind == "tool_result":
                    name, command = pending.get(block.get("tool_use_id", ""), ("", ""))
                    text = result_text(block)
                    if block.get("is_error") and text.startswith(DENIAL):
                        add(ts, "denial", "harness", f"{name}: {command or text}", command)
                    elif name == "AskUserQuestion":
                        add(ts, "answer", "custodian", text)
                    elif MESSAGE_READ.search(command):
                        add(ts, "message", "session", text)
                    elif COMMIT_CMD.search(command) and commit_shas(text):
                        add(ts, "commit", "agent", text, text)
    episode_id = f"claude-code:{host}:{source.stem}"
    repo = Path(cwd).name if cwd else None
    row = (
        episode_id,
        "claude-code",
        host,
        repo,
        cwd,
        str(source),
        min(stamps) if stamps else None,
        max(stamps) if stamps else None,
    )
    return row, events, refs


def parse_source(text: str, default_host: str) -> tuple[str, Path]:
    """`DIR` or `HOST=DIR`: transcripts collected from another host keep its name."""
    host, sep, directory = text.partition("=")
    return (host, Path(directory)) if sep and host else (default_host, Path(text))


def build(db: Path, sources: list[Path | tuple[str, Path]], host: str) -> tuple[int, int]:
    db = db.resolve()
    if inside_worktree(db):
        raise SystemExit(f"refused: {db} is inside a Git working tree")
    db.parent.mkdir(parents=True, exist_ok=True)
    pairs = [s if isinstance(s, tuple) else (host, s) for s in sources]
    files = sorted((h, p) for h, s in pairs if s.is_dir() for p in s.glob("*/*.jsonl"))
    handle, temporary = tempfile.mkstemp(dir=db.parent, suffix=".tmp")
    os.close(handle)
    n_episodes = n_events = 0
    try:
        connection = sqlite3.connect(temporary)
        connection.executescript(SCHEMA)
        for source_host, source in files:
            row, events, refs = read_episode(source, source_host)
            if not events:
                continue
            connection.execute("INSERT INTO episode VALUES (?,?,?,?,?,?,?,?)", row)
            connection.executemany(
                "INSERT INTO event VALUES (?,?,?,?,?,?)", [(row[0], *e) for e in events]
            )
            connection.executemany("INSERT INTO ref VALUES (?,?,?,?)", [(row[0], *r) for r in refs])
            n_episodes += 1
            n_events += len(events)
        connection.commit()
        connection.close()
        os.replace(temporary, db)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return n_episodes, n_events


def open_db(db: Path) -> sqlite3.Connection:
    if not db.is_file():
        raise SystemExit(f"no recollection at {db}: run build first")
    return sqlite3.connect(f"file:{db}?mode=ro", uri=True)


def print_rows(rows) -> None:
    for episode, seq, ts, kind, actor, text in rows:
        print(f"{episode}#{seq} {ts or '-'} {kind} {actor}: {text}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", type=Path, required=True, help="the file the host declares")
    commands = parser.add_subparsers(dest="command", required=True)
    b = commands.add_parser("build", help="rebuild the file from the transcripts")
    b.add_argument(
        "--source", action="append", help="DIR or HOST=DIR, repeatable; default ~/.claude/projects"
    )
    b.add_argument("--host", default=socket.gethostname())
    s = commands.add_parser("search", help="events whose excerpt contains TEXT")
    s.add_argument("text")
    s.add_argument("--repo")
    s.add_argument("--kind")
    e = commands.add_parser("episode", help="the events of one episode")
    e.add_argument("id")
    r = commands.add_parser("refs", help="the events that reference a commit or an issue")
    r.add_argument("value", help="a commit SHA prefix or #N")
    args = parser.parse_args(argv)

    if args.command == "build":
        sources = [parse_source(t, args.host) for t in args.source or []] or [
            Path.home() / ".claude" / "projects"
        ]
        episodes, events = build(args.db, sources, args.host)
        print(f"{episodes} episodes, {events} events -> {args.db}")
        return 0
    connection = open_db(args.db)
    columns = "e.episode, e.seq, e.ts, e.kind, e.actor, e.excerpt"
    if args.command == "search":
        query = f"SELECT {columns} FROM event e JOIN episode p ON p.id = e.episode WHERE e.excerpt LIKE ?"
        params: list = [f"%{args.text}%"]
        if args.repo:
            query += " AND p.repo = ?"
            params.append(args.repo)
        if args.kind:
            query += " AND e.kind = ?"
            params.append(args.kind)
        print_rows(connection.execute(query + " ORDER BY e.ts, e.seq", params))
    elif args.command == "episode":
        source = connection.execute(
            "SELECT source, repo FROM episode WHERE id = ?", (args.id,)
        ).fetchone()
        if not source:
            print(f"no episode {args.id}", file=sys.stderr)
            return 1
        print(f"source: {source[0]} (repo {source[1]})")
        print_rows(
            connection.execute(
                f"SELECT {columns} FROM event e WHERE e.episode = ? ORDER BY e.seq", (args.id,)
            )
        )
    else:
        value = args.value if args.value.startswith("#") else f"{args.value[:7]}%"
        print_rows(
            connection.execute(
                f"SELECT DISTINCT {columns} FROM ref r JOIN event e ON e.episode = r.episode AND e.seq = r.seq "
                "WHERE r.value LIKE ? ORDER BY e.ts, e.seq",
                (value,),
            )
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
