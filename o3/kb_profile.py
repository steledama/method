"""Repeatable profile of the KB corpus; no semantic evaluation."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import statistics
import subprocess
from collections import Counter
from pathlib import Path


def maturity(text: str, allowed: set[str]) -> tuple[str | None, list[str]]:
    """Read only the scalar state in the frontmatter, not examples in the body.

    It supports the subset the nodes use: a plain or quoted value and an
    optional comment. It does not claim to be a general YAML parser.
    """
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, ["frontmatter missing"]
    end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
    if end is None:
        return None, ["frontmatter not closed"]
    entries = [line for line in lines[1:end] if re.match(r"^status\s*:", line)]
    if len(entries) != 1:
        return None, ["status missing" if not entries else "status duplicated"]
    value = entries[0].split(":", 1)[1].strip()
    match = re.fullmatch(r"""(?:'([^']*)'|"([^"]*)"|([^\s#'"]+))(?:\s+#.*)?\s*""", value)
    if not match:
        return None, ["status not scalar or unsupported syntax"]
    state = next(group for group in match.groups() if group is not None)
    return state, [] if state in allowed else [f"status out of domain: {state}"]


def node_files(root: Path) -> tuple[list[Path], list[str]]:
    kb = root / "kb"
    if not kb.is_dir() or kb.is_symlink():
        raise ValueError("kb/ must be a local directory, not a symlink")
    included: list[Path] = []
    excluded: list[str] = []

    def fail_walk(error: OSError) -> None:
        raise error

    for directory, dirs, files in os.walk(kb, followlinks=False, onerror=fail_walk):
        base = Path(directory)
        for name in list(dirs):
            path = base / name
            if path.is_symlink() or name.startswith("."):
                excluded.append(path.relative_to(root).as_posix() + "/")
                dirs.remove(name)
        for name in files:
            path = base / name
            if path.suffix != ".md":
                continue
            if (
                path.is_symlink()
                or name.startswith(".")
                or path == kb / "kb.md"
                or re.match(r"^.+\.[a-z]{2}\.md$", name)
            ):
                excluded.append(path.relative_to(root).as_posix())
            else:
                included.append(path)
    return sorted(included), sorted(excluded)


def profile(root: Path, allowed: set[str]) -> dict:
    files, excluded = node_files(root)
    nodes = []
    for path in files:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        state, issues = maturity(text, allowed)
        nodes.append(
            {
                "path": path.relative_to(root).as_posix(),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "lines": len(text.splitlines()),
                "bytes": len(raw),
                "state": state,
                "issues": issues,
            }
        )
    sizes = [node["lines"] for node in nodes]
    digest = hashlib.sha256(
        json.dumps(
            [(node["path"], node["sha256"]) for node in nodes],
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode("utf-8")
    ).hexdigest()
    return {
        "scope": {
            "include": "kb/**/*.md (uncataloged nodes too)",
            "exclude": "kb/kb.md, hidden files/directories, symlinks",
            "excluded_entries": excluded,
            "line_definition": "logical lines including empty lines and frontmatter",
            "state_domain": sorted(allowed),
        },
        "corpus_sha256": digest,
        "nodes_total": len(nodes),
        "lines": {
            "total": sum(sizes),
            "median": statistics.median(sizes) if sizes else None,
            "min": min(sizes) if sizes else None,
            "max": max(sizes) if sizes else None,
        },
        "maturity": {
            "counts": dict(sorted(Counter(n["state"] for n in nodes if not n["issues"]).items())),
            "valid": sum(not node["issues"] for node in nodes),
            "denominator": len(nodes),
            "invalid_nodes": [node["path"] for node in nodes if node["issues"]],
        },
        "manifest": nodes,
        "limits": [
            "Fingerprints identify the content; they do not attest that it was read.",
            "Maturity is declared by the author, not measured.",
            "Catalog, network, links and code are measured by the local kb_tools.",
            "No check of sources, facts or semantic coverage.",
        ],
    }


def checkout(root: Path) -> dict:
    def git(*args: str) -> str | None:
        try:
            result = subprocess.run(
                ["git", "-C", str(root), *args],
                capture_output=True,
                text=True,
                check=False,
            )
        except OSError:
            return None
        return result.stdout.strip() if result.returncode == 0 else None

    return {
        "head": git("rev-parse", "HEAD"),
        "kb_changes": git("status", "--short", "--untracked-files=all", "--", "kb"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="repository root")
    parser.add_argument("--states", nargs="+", default=["draft", "initial", "mature"])
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        result = profile(root, set(args.states))
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(2, f"Profile unavailable: {error}\n")
    result["checkout"] = checkout(root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(1 if result["maturity"]["invalid_nodes"] else 0)


if __name__ == "__main__":
    main()
