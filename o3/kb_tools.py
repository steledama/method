#!/usr/bin/env python3
"""Portable deterministic tools for method-based repositories.

The core is canonical and runs from the `method` checkout on the repository to
check, like `commit_gate.py`:

    python3 method/../o3/kb_tools.py --root . audit

The repository declares its own settings in two optional files, without copying
the core:

- `o3/kb_tools.toml`, the profile: `doc_dirs`, `optional_doc_dirs`, `catalog`,
  `code_extensions`, `code_exclude`, additional `stopwords`, domain facets
  `[facets.<name>]` with `values` and `required`, and node structural keys:
  `[maturity]` with `key` and `values` (default `status`: `draft`,
  `mature`, and the retired `initial`) and `connections` for the footer label
  (default `Connections`);
- `o3/kb_domain.py`, code-based checks. It may expose `COMMANDS`, a dictionary
  `name -> function(root, core)` returning JSON-serializable data: new names
  become subcommands, `inventory` and `coverage` override the generic ones,
  and other base commands stay unchanged. `audit(root, core)` returns
  `label -> violations` for the audit report. `core` is this module with the
  profile already applied.

Without `--root`, the tool checks the repository containing it.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from types import ModuleType

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
WORD_RE = re.compile(r"\b[a-zàèéìòù][a-zàèéìòù-]{5,}\b", re.IGNORECASE)
CATALOG_LINK_RE = re.compile(r"\[[^\]]+\]\((?P<path>[^)]+\.md)\)")

DOC_DIRS = ("kb",)
CATALOG_NAME = "kb/kb.md"
OPTIONAL_DOC_DIRS = ("tech", "docs")
STAGE_INDEXES = {
    "i1": "perceptions.md",
    "i2": "interpretations.md",
    "i3": "verdicts.md",
    "o1": None,  # o1/plan.md is also the current instance of the Plan.
    "o2": "tasks.md",
    "o3": "prescriptions.md",
}
CODE_EXTENSIONS = {
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".py",
    ".sh",
    ".nix",
    ".mjs",
    ".cjs",
}
CODE_EXCLUDE_PARTS = {
    ".git",
    ".direnv",
    ".venv",
    "node_modules",
    "dist",
    "build",
    "target",
    "__pycache__",
}

STOPWORDS = {
    "anche",
    "attraverso",
    "caratteristiche",
    "connessioni",
    "della",
    "delle",
    "degli",
    "dell",
    "essere",
    "forma",
    "markdown",
    "maturo",
    "nella",
    "nelle",
    "nello",
    "nodi",
    "nodo",
    "parte",
    "perché",
    "prima",
    "processo",
    "progetto",
    "propria",
    "qualcosa",
    "quella",
    "quelle",
    "quello",
    "questi",
    "questa",
    "questo",
    "quando",
    "relazione",
    "richiede",
    "senza",
    "stabile",
    "stessa",
    "stesso",
    "struttura",
    "verso",
    "viene",
}
# English function words of six letters or more: the canon is English, and an
# adopter's KB may be in either language.
STOPWORDS |= {
    "across",
    "action",
    "actually",
    "after",
    "again",
    "against",
    "almost",
    "already",
    "always",
    "another",
    "anything",
    "around",
    "before",
    "because",
    "become",
    "becomes",
    "behind",
    "beside",
    "between",
    "beyond",
    "cannot",
    "during",
    "either",
    "enough",
    "everything",
    "except",
    "further",
    "himself",
    "however",
    "inside",
    "instead",
    "itself",
    "neither",
    "nothing",
    "others",
    "otherwise",
    "outside",
    "perhaps",
    "rather",
    "should",
    "simply",
    "something",
    "themselves",
    "therefore",
    "though",
    "through",
    "toward",
    "towards",
    "unless",
    "until",
    "whatever",
    "whether",
    "whereas",
    "which",
    "within",
    "without",
    "yourself",
}


@dataclass(frozen=True)
class Facet:
    """Intrinsic domain attribute of a node (faceted classification).

    `values` is the closed set of allowed values; `required=True` demands the
    facet on every node (e.g. `mondo` in nixos, which partitions the whole KB),
    `False` checks only its domain when present (e.g. `tipo` in economia, on
    entity nodes only). See the four-requirement criterion in `kb/node.md`.
    """

    values: frozenset[str]
    required: bool = False


# Domain attributes declared by the adopter. Empty in `method` (its domain is
# abstract, no facet); the adopter declares them in the profile
# `o3/kb_tools.toml`, like DOC_DIRS or CATALOG_NAME. Real examples:
#   economia: [facets.tipo]  values = ["persona", "immobile", "successione"]
#   nixos:    [facets.mondo] values = ["lavoro", "casa", "trasversale"], required = true
EXTENDED_FACETS: dict[str, Facet] = {}
# The nodes' structural keys. An adopter may declare a domain lifecycle in
# place of maturity when it plays that role (`kb/node.md`), for example ADRs:
# `status` with proposed, accepted, superseded.
MATURITY_KEY = "status"
# `initial` was retired on 2026-12-29 (`kb/node.md`). It is still accepted until
# the adopters that use it have reclassified their nodes.
MATURITY = Facet(frozenset({"draft", "initial", "mature"}), required=True)
CONNECTIONS = "Connections"
CYCLE_FACET = Facet(frozenset({"dev", "runtime"}), required=True)


@dataclass
class AuditResult:
    total_nodes: int
    total_links: int
    catalog_links: int
    catalog_unique_links: int
    catalog_broken: list[str]
    catalog_missing_nodes: list[str]
    broken_links: list[str]
    orphans: list[str]
    isolated: list[str]
    invalid_names: list[str]
    accented_names: list[str]
    frontmatter_count: int
    connections_count: int
    body_inline_links: list[str]
    inline_outside_footer: list[str]
    footer_duplicates: list[str]
    non_node_broken_links: list[str]
    clusters_total: int
    cluster_isolated: list[str]
    cluster_out_counts: dict[str, int]
    term_candidates: list[dict[str, int | str]]
    hubs: list[dict[str, int | str]]
    recent_commits: list[str]
    facet_violations: list[str]
    stage_cycle_count: int
    domain: dict[str, list[str]]


@dataclass
class CodeInventory:
    files_total: int
    by_extension: dict[str, int]
    top_level_dirs: dict[str, int]
    files: list[str]


@dataclass
class CodeCoverage:
    documented: list[str]
    missing: list[str]
    docs_count: int
    code_files_total: int


@dataclass
class TaskFrontmatter:
    total: int
    complete: int
    missing: list[str]


PROFILE = "o3/kb_tools.toml"
DOMAIN = "o3/kb_domain.py"
# The only base commands a domain module may replace: the rest is the common
# interface that skills and comparative audits expect to be the same.
REPLACEABLE = {"inventory", "coverage"}
_root: Path | None = None
_domain: ModuleType | None = None


def repo_root() -> Path:
    return _root or Path(__file__).resolve().parents[1]


def _strings(key: str, value: object) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise SystemExit(f"{PROFILE}: «{key}» must be a list of strings")
    return value


def load_profile(root: Path) -> None:
    """Apply the repo's profile to the core constants, if there is one."""
    global DOC_DIRS, OPTIONAL_DOC_DIRS, CATALOG_NAME, CODE_EXTENSIONS
    global CODE_EXCLUDE_PARTS, STOPWORDS, EXTENDED_FACETS
    global MATURITY_KEY, MATURITY, CONNECTIONS
    path = root / PROFILE
    if not path.is_file():
        return
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise SystemExit(f"{PROFILE}: {error}") from None
    known = {
        "doc_dirs",
        "optional_doc_dirs",
        "catalog",
        "code_extensions",
        "code_exclude",
        "stopwords",
        "facets",
        "maturity",
        "connections",
    }
    unknown = sorted(set(data) - known)
    if unknown:
        raise SystemExit(f"{PROFILE}: unrecognized keys: {', '.join(unknown)}")
    if "doc_dirs" in data:
        DOC_DIRS = tuple(_strings("doc_dirs", data["doc_dirs"]))
    if "optional_doc_dirs" in data:
        OPTIONAL_DOC_DIRS = tuple(_strings("optional_doc_dirs", data["optional_doc_dirs"]))
    if "catalog" in data:
        if not isinstance(data["catalog"], str):
            raise SystemExit(f"{PROFILE}: «catalog» must be a path")
        CATALOG_NAME = data["catalog"]
    if "code_extensions" in data:
        CODE_EXTENSIONS = set(_strings("code_extensions", data["code_extensions"]))
    if "code_exclude" in data:
        CODE_EXCLUDE_PARTS = set(_strings("code_exclude", data["code_exclude"]))
    if "stopwords" in data:
        STOPWORDS = STOPWORDS | set(_strings("stopwords", data["stopwords"]))
    if "maturity" in data:
        spec = data["maturity"]
        if not isinstance(spec, dict) or set(spec) != {"key", "values"}:
            raise SystemExit(f"{PROFILE}: [maturity] needs «key» and «values»")
        if not isinstance(spec["key"], str) or not spec["key"]:
            raise SystemExit(f"{PROFILE}: «maturity.key» must be a name")
        MATURITY_KEY = spec["key"]
        MATURITY = Facet(frozenset(_strings("maturity.values", spec["values"])), required=True)
    if "connections" in data:
        if not isinstance(data["connections"], str) or not data["connections"]:
            raise SystemExit(f"{PROFILE}: «connections» must be a label")
        CONNECTIONS = data["connections"]
    facets = data.get("facets", {})
    if not isinstance(facets, dict):
        raise SystemExit(f"{PROFILE}: «facets» must be a table")
    declared: dict[str, Facet] = {}
    for name, spec in facets.items():
        extra = sorted(set(spec) - {"values", "required"}) if isinstance(spec, dict) else ["?"]
        if extra or "values" not in spec or not isinstance(spec.get("required", False), bool):
            raise SystemExit(
                f"{PROFILE}: [facets.{name}] needs «values» and, optionally, a boolean «required»"
            )
        declared[name] = Facet(
            frozenset(_strings(f"facets.{name}.values", spec["values"])),
            required=spec.get("required", False),
        )
    if declared:
        EXTENDED_FACETS = declared


def load_domain(root: Path) -> ModuleType | None:
    """Load the repo's domain checks, if it declares them."""
    path = root / DOMAIN
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("kb_domain", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"{DOMAIN}: module cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    # The module may import its neighbors in `o3/`.
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(module)
    commands = getattr(module, "COMMANDS", {})
    if not isinstance(commands, dict) or not all(callable(fn) for fn in commands.values()):
        raise SystemExit(f"{DOMAIN}: COMMANDS must be a dictionary name -> function")
    return module


def domain_commands() -> dict:
    return getattr(_domain, "COMMANDS", {}) if _domain else {}


def domain_audit(root: Path) -> dict[str, list[str]]:
    check = getattr(_domain, "audit", None) if _domain else None
    if check is None:
        return {}
    result = check(root, sys.modules[__name__])
    if not isinstance(result, dict) or not all(
        isinstance(items, list) and all(isinstance(item, str) for item in items)
        for items in result.values()
    ):
        raise SystemExit(f"{DOMAIN}: audit must return label -> list of violations")
    return {str(label): items for label, items in result.items()}


def activate(root: Path | None) -> None:
    """Set the repo to check and load its profile and domain checks."""
    global _root, _domain
    _root = root.resolve() if root else None
    load_profile(repo_root())
    _domain = load_domain(repo_root())


def deaccent(value: str) -> str:
    return value.translate(str.maketrans("àèéìòù", "aeeiou"))


def existing_doc_dirs(root: Path, include_optional: bool = True) -> list[Path]:
    names = [*DOC_DIRS, *(OPTIONAL_DOC_DIRS if include_optional else ())]
    return [root / name for name in names if (root / name).is_dir()]


def doc_files(root: Path) -> list[Path]:
    catalog = catalog_path(root)
    catalog_resolved = catalog.resolve() if catalog else None
    return sorted(
        path
        for directory in existing_doc_dirs(root)
        for path in directory.glob("*.md")
        if path.resolve() != catalog_resolved
    )


def catalog_path(root: Path) -> Path | None:
    candidate = root / CATALOG_NAME
    if candidate.exists():
        return candidate
    legacy_root = root / "kb.md"
    if legacy_root.exists():
        return legacy_root
    for directory in existing_doc_dirs(root):
        legacy = directory / "index.md"
        if legacy.exists():
            return legacy
    return None


def node_key(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def without_fenced_code(text: str) -> str:
    """Exclude fenced examples from the link checks.

    A closing fence needs the same character and at least the opening's
    length; an unclosed block runs to the end of the document. This is not a
    full Markdown parser (for example, containers and inline code stay outside
    this filter).
    """
    visible: list[str] = []
    fence_char = ""
    fence_length = 0
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence_char:
            if (
                marker
                and marker[1][0] == fence_char
                and len(marker[1]) >= fence_length
                and not marker[2].strip()
            ):
                fence_char = ""
            continue
        if marker and not (marker[1][0] == "`" and "`" in marker[2]):
            fence_char, fence_length = marker[1][0], len(marker[1])
            continue
        visible.append(line)
    return "\n".join(visible)


def markdown_links(text: str) -> list[str]:
    return [
        target for target in LINK_RE.findall(without_fenced_code(text)) if target.endswith(".md")
    ]


def resolve_link(source: Path, target: str) -> Path | None:
    if "://" in target or target.startswith("#"):
        return None
    return (source.parent / target.split("#", 1)[0]).resolve()


def link_map(root: Path) -> tuple[dict[str, list[str]], list[str]]:
    inventory = {path.resolve(): node_key(root, path) for path in doc_files(root)}
    links: dict[str, list[str]] = {}
    broken: list[str] = []

    for path in doc_files(root):
        source = node_key(root, path)
        targets: list[str] = []
        for target in markdown_links(path.read_text(encoding="utf-8")):
            resolved = resolve_link(path, target)
            if resolved is None:
                continue
            if resolved not in inventory:
                # Outside the inventory but present on disk: a valid external
                # link (cross-repo through the `method/` symlink, other
                # collections), the same semantics as catalog_index. Broken
                # only if it does not exist.
                if not resolved.exists():
                    broken.append(f"{source} -> {target}")
                continue
            targets.append(inventory[resolved])
        links[source] = targets
    return links, broken


def backlink_map(links: dict[str, list[str]], inventory: set[str]) -> dict[str, set[str]]:
    backlinks: dict[str, set[str]] = defaultdict(set)
    for source, targets in links.items():
        for target in targets:
            if target in inventory and target != source:
                backlinks[target].add(source)
    return backlinks


def catalog_index(root: Path) -> tuple[list[str], list[str], list[str]]:
    catalog = catalog_path(root)
    if catalog is None:
        return [], [CATALOG_NAME], [node_key(root, path) for path in doc_files(root)]

    text = catalog.read_text(encoding="utf-8")
    paths: list[str] = []
    broken: list[str] = []
    for match in CATALOG_LINK_RE.finditer(without_fenced_code(text)):
        target = match.group("path")
        resolved = resolve_link(catalog, target)
        if resolved is None:
            continue
        if not resolved.exists():
            broken.append(target)
            continue
        paths.append(node_key(root, resolved))
    indexed = set(paths)
    missing = sorted(
        node_key(root, path) for path in doc_files(root) if node_key(root, path) not in indexed
    )
    return paths, broken, missing


def filename_findings(root: Path) -> tuple[list[str], list[str]]:
    accented: list[str] = []
    invalid: list[str] = []
    for path in doc_files(root):
        rel = node_key(root, path)
        if re.search(r"[A-Z ]", rel):
            invalid.append(rel)
            continue
        if re.search(r"[^a-z0-9./\-]", rel):
            if all(
                char.islower() or char.isdigit() or char in "./-" or ord(char) > 127 for char in rel
            ):
                accented.append(rel)
            else:
                invalid.append(rel)
    return accented, invalid


def migration_state(root: Path) -> tuple[int, int, list[str]]:
    frontmatter = 0
    connections = 0
    body_inline: list[str] = []
    for path in doc_files(root):
        text = path.read_text(encoding="utf-8")
        fm = text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""
        if text.startswith("---\n") and f"\n{MATURITY_KEY}:" in fm:
            frontmatter += 1
        if footer_marker() in text:
            connections += 1
        body = text.split(footer_marker(), 1)[0]
        if re.search(r"\[[^\]]+\]\([^)]+\.md\)", body):
            body_inline.append(node_key(root, path))
    return frontmatter, connections, body_inline


def footer_marker() -> str:
    return f"\n{CONNECTIONS}:\n"


def markdown_sources(root: Path) -> list[Path]:
    """Every versioned markdown file of the repository. `os.walk` does not follow
    symlinks, so the membrane surfaces (`gdrive/` and the like) stay outside the
    artifact without being named here."""
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            name for name in dirnames if not name.startswith(".") and name not in CODE_EXCLUDE_PARTS
        ]
        files.extend(Path(dirpath) / name for name in filenames if name.endswith(".md"))
    return sorted(files)


def non_node_broken_links(root: Path) -> list[str]:
    """Dead links in markdown files that are not nodes: the poles' registers,
    the compass, operating rules and collection indexes. `link_map` covers only
    the node inventory, so a reference to a removed thread would otherwise stay
    invisible."""
    checked = {path.resolve() for path in doc_files(root)}
    catalog = catalog_path(root)
    if catalog is not None:
        # The catalog already has its own dedicated check (catalog_broken).
        checked.add(catalog.resolve())

    findings: list[str] = []
    for path in markdown_sources(root):
        if path.resolve() in checked:
            continue
        for target in markdown_links(path.read_text(encoding="utf-8")):
            resolved = resolve_link(path, target)
            if resolved is not None and not resolved.exists():
                findings.append(f"{node_key(root, path)} -> {target}")
    return findings


def inline_outside_footer(root: Path) -> list[str]:
    """Inline links to a node missing from the footer. Inline links are
    allowed, but the footer stays the node's complete interface
    (`kb/connection.md`): every node linked in the body must appear there too."""
    nodes = {path.resolve() for path in doc_files(root)}
    findings: list[str] = []
    for path in doc_files(root):
        text = path.read_text(encoding="utf-8")
        body, _, footer = text.partition(footer_marker())
        listed = {resolve_link(path, target) for target in markdown_links(footer)}
        missing: list[str] = []
        for target in markdown_links(body):
            resolved = resolve_link(path, target)
            if resolved in nodes and resolved not in listed and target not in missing:
                missing.append(target)
        findings += [f"{node_key(root, path)} -> {target}" for target in missing]
    return findings


def footer_duplicates(root: Path) -> list[str]:
    """Repeated links in the Connections section: connections are deduplicated
    (see `connection`), but a repeated target stays invisible to the link count
    and to the catalog."""
    findings: list[str] = []
    for path in doc_files(root):
        text = path.read_text(encoding="utf-8")
        if footer_marker() not in text:
            continue
        footer = text.split(footer_marker(), 1)[1]
        counts = Counter(markdown_links(footer))
        for target, count in sorted(counts.items()):
            if count > 1:
                findings.append(f"{node_key(root, path)} -> {target} (x{count})")
    return findings


def frontmatter_block(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""


def facet_value(fm: str, name: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(name)}:[ \t]*(.+?)[ \t]*$", fm)
    return match.group(1).strip() if match else None


def validate_facet(key: str, fm: str, name: str, facet: Facet, violations: list[str]) -> None:
    value = facet_value(fm, name)
    if value is None:
        if facet.required:
            violations.append(f"{key}: missing `{name}`")
        return
    if value not in facet.values:
        violations.append(f"{key}: `{name}: {value}` outside the domain {sorted(facet.values)}")


def facet_violations(root: Path) -> list[str]:
    """Check the domain attributes declared in EXTENDED_FACETS.

    For each facet, check that the frontmatter value is within the closed
    domain; if the facet is `required`, also demand its presence on every node.
    In `method` the constant is empty. Also check the domain of the maturity
    field when present: `migration_state` counts its presence.
    """
    violations: list[str] = []
    for path in doc_files(root):
        fm = frontmatter_block(path)
        key = node_key(root, path)
        if facet_value(fm, MATURITY_KEY) is not None:
            # migration_state already counts presence; here, the domain.
            validate_facet(key, fm, MATURITY_KEY, MATURITY, violations)
        for name, facet in EXTENDED_FACETS.items():
            validate_facet(key, fm, name, facet, violations)
    return violations


def stage_cycle_state(root: Path) -> tuple[int, list[str]]:
    checked = 0
    violations: list[str] = []
    for dirname, index_name in STAGE_INDEXES.items():
        directory = root / dirname
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.md")):
            if index_name and path.name == index_name:
                continue
            checked += 1
            validate_facet(
                node_key(root, path),
                frontmatter_block(path),
                "cycle",
                CYCLE_FACET,
                violations,
            )
    return checked, violations


def cluster_state(
    root: Path, links: dict[str, list[str]]
) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    catalog = catalog_path(root)
    if catalog is None:
        return {}, {}

    clusters: dict[str, set[str]] = defaultdict(set)
    current: str | None = None
    for line in without_fenced_code(catalog.read_text(encoding="utf-8")).splitlines():
        heading = re.match(r"## (.+)", line)
        if heading:
            current = heading.group(1).strip()
            continue
        if line.startswith("# "):
            current = None
        if current:
            for match in CATALOG_LINK_RE.finditer(line):
                resolved = resolve_link(catalog, match.group("path"))
                if resolved is not None and resolved.exists():
                    clusters[current].add(node_key(root, resolved))

    node_cluster: dict[str, str] = {}
    for cluster, nodes in clusters.items():
        for node in nodes:
            node_cluster.setdefault(node, cluster)

    cluster_out: dict[str, set[str]] = defaultdict(set)
    for source, targets in links.items():
        source_cluster = node_cluster.get(source)
        if not source_cluster:
            continue
        for target in targets:
            target_cluster = node_cluster.get(target)
            if target_cluster and target_cluster != source_cluster:
                cluster_out[source_cluster].add(target_cluster)
    return clusters, cluster_out


def term_candidates(root: Path, limit: int = 12) -> list[dict[str, int | str]]:
    existing = {path.stem for path in doc_files(root)}
    file_occurrences: dict[str, set[str]] = defaultdict(set)
    total_occurrences: Counter[str] = Counter()

    for path in doc_files(root):
        text = path.read_text(encoding="utf-8").lower()
        if text.startswith("---"):
            text = text.split("---", 2)[2]
        text = text.split(f"\n{CONNECTIONS.lower()}:\n", 1)[0]
        for word in WORD_RE.findall(text):
            word = word.strip("-").lower()
            singular = word.removesuffix("i")
            singular_e = f"{word[:-1]}e" if word.endswith("i") else word
            singular_s = word.removesuffix("s")
            if word in STOPWORDS or deaccent(word) in STOPWORDS:
                continue
            if word in existing or deaccent(word) in existing:
                continue
            if singular in existing or deaccent(singular) in existing:
                continue
            if singular_e in existing or deaccent(singular_e) in existing:
                continue
            if singular_s in existing:
                continue
            file_occurrences[word].add(node_key(root, path))
            total_occurrences[word] += 1

    candidates = [
        {"term": word, "files": len(files), "occurrences": total_occurrences[word]}
        for word, files in file_occurrences.items()
        if len(files) >= 3 and total_occurrences[word] >= 6
    ]
    return sorted(
        candidates,
        key=lambda item: (int(item["files"]), int(item["occurrences"])),
        reverse=True,
    )[:limit]


def recent_commits(root: Path) -> list[str]:
    try:
        output = subprocess.check_output(["git", "log", "--oneline", "-15"], cwd=root, text=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    return [line for line in output.splitlines() if line.strip()]


def code_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in CODE_EXTENSIONS:
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in CODE_EXCLUDE_PARTS for part in rel_parts):
            continue
        if rel_parts[0] in {*DOC_DIRS, *OPTIONAL_DOC_DIRS}:
            continue
        files.append(path)
    return sorted(files)


def run_code_inventory(root: Path) -> CodeInventory:
    files = code_files(root)
    by_extension = Counter(path.suffix for path in files)
    top_level = Counter(path.relative_to(root).parts[0] for path in files)
    return CodeInventory(
        files_total=len(files),
        by_extension=dict(sorted(by_extension.items())),
        top_level_dirs=dict(sorted(top_level.items())),
        files=[node_key(root, path) for path in files],
    )


def run_code_coverage(root: Path) -> CodeCoverage:
    documented = {path.stem for path in doc_files(root)}
    collection_indexes = [
        root / stage / index
        for stage, index in STAGE_INDEXES.items()
        if index is not None and (root / stage / index).exists()
    ]
    doc_corpus = "\n".join(
        [
            (root / "README.md").read_text(encoding="utf-8")
            if (root / "README.md").exists()
            else "",
            *[path.read_text(encoding="utf-8") for path in doc_files(root)],
            *[path.read_text(encoding="utf-8") for path in collection_indexes],
        ]
    )
    docs: list[str] = []
    missing: list[str] = []
    for path in code_files(root):
        rel = node_key(root, path)
        if path.stem in documented or rel in doc_corpus or path.name in doc_corpus:
            docs.append(rel)
        else:
            missing.append(rel)
    return CodeCoverage(
        documented=docs,
        missing=missing,
        docs_count=len(docs),
        code_files_total=len(docs) + len(missing),
    )


def run_task_frontmatter(root: Path) -> TaskFrontmatter:
    missing: list[str] = []
    # Excludes the collection index of the same name (o2/tasks.md): a door, not a task.
    task_files = [p for p in sorted((root / "o2").glob("*.md")) if p.name != "tasks.md"]
    for path in task_files:
        text = path.read_text(encoding="utf-8")
        fm = text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""
        absent = [key for key in ("summary",) if f"\n{key}:" not in f"\n{fm}"]
        if "\nstatus:" in f"\n{fm}":
            absent.append("status present (a task in o2/ is open by existing)")
        if absent:
            missing.append(f"{node_key(root, path)}: {', '.join(absent)}")
    return TaskFrontmatter(
        total=len(task_files),
        complete=len(task_files) - len(missing),
        missing=missing,
    )


def run_audit(root: Path) -> AuditResult:
    inventory = {node_key(root, path) for path in doc_files(root)}
    links, broken = link_map(root)
    backlinks = backlink_map(links, inventory)
    catalog_paths, catalog_broken, catalog_missing = catalog_index(root)
    accented, invalid = filename_findings(root)
    frontmatter, connections, body_inline = migration_state(root)
    clusters, cluster_out = cluster_state(root, links)
    stage_cycle_count, stage_cycle_issues = stage_cycle_state(root)
    facet_issues = [*facet_violations(root), *stage_cycle_issues]

    orphans = sorted(node for node in inventory if not backlinks[node])
    isolated = sorted(
        node for node in inventory if len(links.get(node, [])) == 0 and len(backlinks[node]) <= 1
    )
    hubs = [
        {"node": node, "backlinks": count}
        for count, node in sorted(
            ((len(sources), node) for node, sources in backlinks.items()), reverse=True
        )[:10]
    ]

    return AuditResult(
        total_nodes=len(inventory),
        total_links=sum(len(targets) for targets in links.values()),
        catalog_links=len(catalog_paths),
        catalog_unique_links=len(set(catalog_paths)),
        catalog_broken=catalog_broken,
        catalog_missing_nodes=catalog_missing,
        broken_links=broken,
        orphans=orphans,
        isolated=isolated,
        invalid_names=sorted(set(invalid)),
        accented_names=accented,
        frontmatter_count=frontmatter,
        connections_count=connections,
        body_inline_links=body_inline,
        inline_outside_footer=inline_outside_footer(root),
        footer_duplicates=footer_duplicates(root),
        non_node_broken_links=non_node_broken_links(root),
        clusters_total=len(clusters),
        cluster_isolated=sorted(cluster for cluster in clusters if not cluster_out.get(cluster)),
        cluster_out_counts={
            cluster: len(cluster_out.get(cluster, set())) for cluster in sorted(clusters)
        },
        term_candidates=term_candidates(root),
        hubs=hubs,
        recent_commits=recent_commits(root),
        facet_violations=facet_issues,
        stage_cycle_count=stage_cycle_count,
        domain=domain_audit(root),
    )


def markdown_report(result: AuditResult) -> str:
    problem_count = (
        len(result.orphans)
        + len(result.broken_links)
        + len(result.catalog_broken)
        + len(result.catalog_missing_nodes)
        + len(result.invalid_names)
        + len(result.cluster_isolated)
        + len(result.inline_outside_footer)
        + len(result.footer_duplicates)
        + len(result.non_node_broken_links)
        + len(result.facet_violations)
        + sum(len(items) for items in result.domain.values())
    )
    lines = [
        f"## [{datetime.now(tz=UTC).date().isoformat()}] kb",
        "",
        "### OK",
        "",
        f"- {result.total_nodes} nodes checked",
        f"- {result.total_links} links between nodes, {len(result.broken_links)} broken links",
        f"- {len(result.non_node_broken_links)} broken links outside nodes (registers, compass, indexes)",
        f"- {result.catalog_links} links in {CATALOG_NAME} ({result.catalog_unique_links} unique)",
        f"- {result.total_nodes - len(result.catalog_missing_nodes)} nodes indexed in {CATALOG_NAME}",
        f"- {result.frontmatter_count}/{result.total_nodes} nodes with `{MATURITY_KEY}` frontmatter",
        f"- {result.connections_count}/{result.total_nodes} nodes with `{CONNECTIONS}:` footer",
        f"- {result.stage_cycle_count} collection items with a valid `cycle` facet",
        f"- {len(result.body_inline_links)} nodes with inline body links, "
        f"{len(result.inline_outside_footer)} outside the footer",
        f"- {len(result.footer_duplicates)} duplicate links in `{CONNECTIONS}:`",
        f"- {len(result.isolated)} isolated nodes",
        *(
            [
                (
                    f"- domain attributes: {', '.join(EXTENDED_FACETS)} "
                    f"({len(result.facet_violations)} violations)"
                )
            ]
            if EXTENDED_FACETS
            else []
        ),
        f"- {problem_count} structural problems",
        "",
        "### Problems",
        "",
    ]

    problems: list[str] = []
    problems += [f"- [ORPHAN] {node} — no backlink" for node in result.orphans]
    problems += [f"- [BROKEN-LINK] {item}" for item in result.broken_links]
    problems += [f"- [BROKEN-LINK-OUTSIDE-NODES] {item}" for item in result.non_node_broken_links]
    problems += [
        f"- [CATALOG-BROKEN-LINK] {CATALOG_NAME} -> {item}" for item in result.catalog_broken
    ]
    problems += [f"- [CATALOG-MISSING] {item}" for item in result.catalog_missing_nodes]
    problems += [f"- [INVALID-NAME] {item}" for item in result.invalid_names]
    problems += [f"- [ISOLATED-CLUSTER] {item}" for item in result.cluster_isolated]
    problems += [f"- [INLINE-OUTSIDE-FOOTER] {item}" for item in result.inline_outside_footer]
    problems += [f"- [DUPLICATE-CONNECTION] {item}" for item in result.footer_duplicates]
    problems += [f"- [FACET] {item}" for item in result.facet_violations]
    for label, items in result.domain.items():
        problems += [f"- [{label.upper()}] {item}" for item in items]
    lines += problems[:30] if problems else ["- No structural problems found"]
    if len(problems) > 30:
        lines.append(f"- ... {len(problems) - 30} more problems not shown")

    lines += [
        "",
        "### Recurring concepts without a node",
        "",
    ]
    if result.term_candidates:
        lines += [
            f"- {item['term']} — {item['files']} files, {item['occurrences']} occurrences"
            for item in result.term_candidates
        ]
    else:
        lines.append("- No strong candidates")

    lines += ["", "### Main hubs", ""]
    lines += [f"- {item['node']} — {item['backlinks']} backlink" for item in result.hubs]
    return "\n".join(lines) + "\n"


def print_json(data: object) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def output_result(data: object, fmt: str) -> None:
    if fmt == "json":
        print_json(asdict(data) if hasattr(data, "__dataclass_fields__") else data)
    elif isinstance(data, AuditResult):
        print(markdown_report(data), end="")
    else:
        print_json(asdict(data) if hasattr(data, "__dataclass_fields__") else data)


def command_audit(args: argparse.Namespace) -> None:
    result = run_audit(repo_root())
    output_result(result, args.format)


def command_backlinks(args: argparse.Namespace) -> None:
    root = repo_root()
    requested = args.node
    links, broken = link_map(root)
    inventory = {node_key(root, path) for path in doc_files(root)}
    matches = [
        node for node in inventory if node == requested or Path(node).name == Path(requested).name
    ]
    if not matches:
        raise SystemExit(f"Node not found: {requested}")
    node = min(matches)
    backlinks = backlink_map(links, inventory)
    print_json(
        {
            "node": node,
            "out": links.get(node, []),
            "in": sorted(backlinks.get(node, set())),
            "broken_total": len(broken),
        }
    )


def command_orphans(args: argparse.Namespace) -> None:
    root = repo_root()
    inventory = {node_key(root, path) for path in doc_files(root)}
    links, _ = link_map(root)
    backlinks = backlink_map(links, inventory)
    for node in sorted(node for node in inventory if not backlinks[node]):
        print(node)


def command_readme(args: argparse.Namespace) -> None:
    paths, broken, missing = catalog_index(repo_root())
    print_json(
        {
            "links": len(paths),
            "unique": len(set(paths)),
            "broken": broken,
            "missing_nodes": missing,
        }
    )


def command_migration(args: argparse.Namespace) -> None:
    root = repo_root()
    frontmatter, connections, body_inline = migration_state(root)
    print_json(
        {
            "total": len(doc_files(root)),
            "frontmatter": frontmatter,
            "connections": connections,
            "body_inline_links": body_inline,
        }
    )


def command_terms(args: argparse.Namespace) -> None:
    print_json(term_candidates(repo_root(), limit=args.limit))


def command_inventory(args: argparse.Namespace) -> None:
    output_result(run_code_inventory(repo_root()), args.format)


def command_coverage(args: argparse.Namespace) -> None:
    output_result(run_code_coverage(repo_root()), args.format)


def command_tasks(args: argparse.Namespace) -> None:
    output_result(run_task_frontmatter(repo_root()), args.format)


def command_facets(args: argparse.Namespace) -> None:
    print_json(
        {
            "declared": {
                name: {"values": sorted(facet.values), "required": facet.required}
                for name, facet in {"cycle": CYCLE_FACET, **EXTENDED_FACETS}.items()
            },
            "violations": [
                *facet_violations(repo_root()),
                *stage_cycle_state(repo_root())[1],
            ],
        }
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Portable knowledge base tools")
    parser.add_argument(
        "--root", type=Path, help="repository to check, if not this script’s repository"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    extra = dict(domain_commands())

    audit = sub.add_parser("audit", help="structural KB audit")
    audit.add_argument("--format", choices=["markdown", "json"], default="markdown")
    audit.set_defaults(func=command_audit)

    backlinks = sub.add_parser("backlinks", help="show incoming and outgoing links for a node")
    backlinks.add_argument("node")
    backlinks.set_defaults(func=command_backlinks)

    orphans = sub.add_parser("orphans", help="list nodes without backlinks")
    orphans.set_defaults(func=command_orphans)

    readme = sub.add_parser("readme", help=f"check catalog coverage {CATALOG_NAME}")
    readme.set_defaults(func=command_readme)

    migration = sub.add_parser("migration", help="check frontmatter and Connections footer")
    migration.set_defaults(func=command_migration)

    terms = sub.add_parser("terms", help="candidate nodes from recurring terms")
    terms.add_argument("--limit", type=int, default=12)
    terms.set_defaults(func=command_terms)

    # Generic `inventory` and `coverage` hold until the domain brings its own.
    if "inventory" not in extra:
        inventory = sub.add_parser("inventory", help="generic code file inventory")
        inventory.add_argument("--format", choices=["json"], default="json")
        inventory.set_defaults(func=command_inventory)

    if "coverage" not in extra:
        coverage = sub.add_parser("coverage", help="generic code-to-KB-node coverage")
        coverage.add_argument("--format", choices=["json"], default="json")
        coverage.set_defaults(func=command_coverage)

    tasks = sub.add_parser("tasks", help="check frontmatter of open tasks")
    tasks.add_argument("--format", choices=["json"], default="json")
    tasks.set_defaults(func=command_tasks)

    facets = sub.add_parser("facets", help="check declared domain attributes (EXTENDED_FACETS)")
    facets.set_defaults(func=command_facets)

    for name, function in extra.items():
        command = sub.add_parser(name, help=f"domain check ({DOMAIN})")
        command.add_argument("--format", choices=["json"], default="json")
        command.set_defaults(func=domain_command(function))
    return parser


def domain_command(function):
    def run(args: argparse.Namespace) -> None:
        print_json(function(repo_root(), sys.modules[__name__]))

    return run


BASE_COMMANDS = {
    "audit",
    "backlinks",
    "orphans",
    "readme",
    "migration",
    "terms",
    "inventory",
    "coverage",
    "tasks",
    "facets",
}


def root_argument(argv: list[str]) -> Path | None:
    """`--root` read before the parser: profile and domain decide the subcommands."""
    for index, arg in enumerate(argv):
        if arg == "--root" and index + 1 < len(argv):
            return Path(argv[index + 1])
        if arg.startswith("--root="):
            return Path(arg.split("=", 1)[1])
    return None


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    root = root_argument(argv)
    if root is not None and not root.is_dir():
        raise SystemExit(f"--root {root}: no such directory")
    activate(root)
    locked = sorted(set(domain_commands()) & (BASE_COMMANDS - REPLACEABLE))
    if locked:
        raise SystemExit(f"{DOMAIN}: COMMANDS cannot replace the base commands {', '.join(locked)}")
    args = build_parser().parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
