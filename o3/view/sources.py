"""Shared parsing for the generated views and the system image."""

from __future__ import annotations

import html
import json
import posixpath
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

import project

# The few labels the build writes on its own, in the two allowed languages: page
# titles are read from the sources, and `project.py` sets the code.
LABELS = {
    "en": {
        "presentation": "Presentation",
        "register": "Full register",
        "nav": "Navigation",
        "preview": "Preview of the working tree, not published",
        "pending": "To decide",
        "no-pending": "No proposal waiting for a decision.",
        "delegation": "Delegation criteria",
        "views": "views",
        "artifact": "Artifact",
        "goal": "Goal",
        "world": "World",
        "cycle": "The six acts of the cycle",
        "execution": "Execution",
        "goes-down": "goes down ↓",
        "evaluation": "Evaluation",
        "comes-up": "↑ comes up",
        "o1": "Plan",
        "o2": "Tasks",
        "o3": "Prescriptions",
        "i1": "Perceptions",
        "i2": "Interpretations",
        "i3": "Comparisons",
        "o1-desc": "Open tasks, prioritized, with dependencies.",
        "o2-desc": "The concrete specification of the plan's tasks.",
        "o3-desc": "Prescriptions and deterministic executors.",
        "i3-desc": "The current verdicts per open thread.",
        "i2-desc": "The syntheses that interpret the signals.",
        "i1-desc": "The signals captured by the Perceive stage.",
    },
    "it": {
        "presentation": "Presentazione",
        "register": "Register completo",
        "nav": "Navigazione",
        "preview": "Anteprima del working tree, non pubblicata",
        "pending": "Da decidere",
        "no-pending": "Nessuna proposta in attesa di decisione.",
        "delegation": "Criteri della delega",
        "views": "viste",
        "artifact": "Artefatto",
        "goal": "Obiettivi",
        "world": "Mondo",
        "cycle": "I sei atti del ciclo",
        "execution": "Esecuzione",
        "goes-down": "scende ↓",
        "evaluation": "Valutazione",
        "comes-up": "↑ risale",
        "o1": "Piano",
        "o2": "Compiti",
        "o3": "Prescrizioni",
        "i1": "Percezioni",
        "i2": "Interpretazioni",
        "i3": "Confronti",
        "o1-desc": "Task aperti, prioritizzati, con dipendenze.",
        "o2-desc": "La specifica concreta dei task del piano.",
        "o3-desc": "Prescrizioni ed esecutori deterministici.",
        "i3-desc": "I verdetti correnti per filo aperto.",
        "i2-desc": "Le sintesi che interpretano i segnali.",
        "i1-desc": "I segnali catturati dallo stadio Perceive.",
    },
}


def label(kind: str) -> str:
    """A build label in the repo's language."""
    if project.LANGUAGE not in LABELS:
        raise SystemExit(
            f"project.py: LANGUAGE «{project.LANGUAGE}» not allowed ({', '.join(LABELS)})"
        )
    return LABELS[project.LANGUAGE][kind]


@dataclass(frozen=True)
class PlanRow:
    position: str
    task: str
    dependency: str
    source: str | None
    cycle: str | None = None
    objective: str | None = None


@dataclass(frozen=True)
class TaskDetail:
    path: Path
    title: str
    cycle: str
    summary: str
    # The question of a proposal awaiting the custodian; empty if there is none
    # (`autonomy.md`, «Reserved decisions and partial stop»).
    decide: str = ""


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"')
    return meta, parts[2].lstrip()


def first_h1(markdown: str, fallback: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def _detail_source(detail_links: dict[str, str], task: str) -> str | None:
    task_norm = _norm(task)
    if task in detail_links:
        return detail_links[task]
    for title, source in detail_links.items():
        title_norm = _norm(title)
        if title_norm.startswith(task_norm) or task_norm.startswith(title_norm):
            return source
    return None


_INDEX_ENTRY = re.compile(r"^- \[[^\]]+\]\(([^)]+\.md)\)", re.MULTILINE)


def o2_index(root: Path) -> list[str]:
    """The `o2/` files indexed by `o2/tasks.md`, as paths relative to the root.

    `o2/tasks.md` is the **only** index of the details (see `kb/tasks.md`): it
    is the key through which a plan row resolves to its file. Entries pointing
    outside `o2/` (references to nodes in the preamble) are not index entries.
    """
    index = root / "o2" / "tasks.md"
    if not index.exists():
        return []
    entries: list[str] = []
    for match in _INDEX_ENTRY.finditer(index.read_text(encoding="utf-8")):
        href = match.group(1).removeprefix("../")
        if "/" in href.removeprefix("o2/"):
            continue
        relative = href if href.startswith("o2/") else f"o2/{href}"
        if relative not in entries:
            entries.append(relative)
    return entries


def _index_titles(root: Path) -> dict[str, str]:
    titles: dict[str, str] = {}
    for relative in o2_index(root):
        if (root / relative).exists():
            titles[parse_task(root, relative).title] = relative
    return titles


# The recurrences section has a table of its own (`kb/recurrence.md`, «Form»).
_RECURRENCES = "## Recurrences"
_RECURRENCE_COLUMNS = ["Next", "Cadence", "Executor", "Obj.", "Recurrence"]
_CADENCES = {"daily", "weekly", "monthly", "quarterly", "semiannual", "yearly", "biennial"}
_EXECUTORS = {"scheduler", "round", "session", "task"}
_NEXT = re.compile(r"(?:by )?\d{4}-\d{2}(?:-\d{2})?")
_PROCEDURE_LINK = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")


def parse_plan(root: Path) -> list[PlanRow]:
    """The task table of the plan: `Cycle · Obj. · Task · Dep.` (`kb/plan.md`)."""
    text = (root / "o1" / "plan.md").read_text(encoding="utf-8")
    detail_links = _index_titles(root)
    rows: list[PlanRow] = []
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line.strip()
        if not line.startswith("|") or section == _RECURRENCES:
            continue
        cells = [
            cell.strip().replace("<<PIPE>>", "|")
            for cell in line.replace(r"\|", "<<PIPE>>").strip().strip("|").split("|")
        ]
        if cells[0] == "Cycle" or set(cells[0]) <= {"-", ":"}:
            continue
        if len(cells) != 4:
            # A table row the parser cannot read is not skipped silently: it would
            # be a task invisible to the view while the plan declares it
            # (`kb/view.md`, «Derived implies verified»).
            raise SystemExit(
                f"o1/plan.md: table row with {len(cells)} columns, expected "
                f"Cycle · Obj. · Task · Dep. — «{line.strip()}»"
            )
        cycle, objective, task_cell, dependency = cells
        link = re.search(r"\[([^\]]+)\]\(((?:\.\./)?o2/[^)]+\.md)\)", task_cell)
        task = link.group(1) if link else task_cell
        source = link.group(2).removeprefix("../") if link else _detail_source(detail_links, task)
        rows.append(
            PlanRow(
                position=str(len(rows) + 1),
                task=task,
                dependency=dependency,
                source=source,
                cycle=cycle,
                objective=objective,
            )
        )
    return rows


def _check_direction(root: Path) -> list[str]:
    """Checks the form of the direction section of the plan."""
    lines = (root / "o1" / "plan.md").read_text(encoding="utf-8").splitlines()
    headings = [(index, line) for index, line in enumerate(lines) if line.startswith("## ")]
    directions = [index for index, heading in headings if heading == "## Direction"]
    if not directions:
        return ["o1/plan.md: `## Direction` missing"]
    if len(directions) != 1:
        return ["o1/plan.md: `## Direction` must appear only once"]
    if not headings or headings[0] != (directions[0], "## Direction"):
        return ["o1/plan.md: `## Direction` must precede the other sections"]
    end = next((index for index, _ in headings if index > directions[0]), len(lines))
    body = [line.strip() for line in lines[directions[0] + 1 : end] if line.strip()]
    if not body or any(line.startswith(("|", "- ", "* ")) for line in body):
        return ["o1/plan.md: `## Direction` requires a short synthesis in prose"]
    return []


_GOAL_HEADING = re.compile(r"^#{2,4}\s+((\d+)[.)]\s.*?)\s*$", re.MULTILINE)
DEV_GOAL_TITLES = ("Development goal",)
_DEV_GOAL_HEADING = re.compile(
    r"^##\s+(" + "|".join(map(re.escape, DEV_GOAL_TITLES)) + r")\s*$", re.MULTILINE
)


def goal_anchor(key: str) -> str:
    """The stable anchor of an objective in `goal.html`: `ob-1`, `ob-s`.

    It derives from the key, not the title: renaming an objective does not
    break the links of the `Obj.` column, and the numbering is already stable
    by contract (`kb/goal.md`).
    """
    return f"ob-{key.lower()}"


def goal_heading_key(title: str) -> str | None:
    """The key of a `goal.md` heading, if it is an objective."""
    match = re.match(r"^(\d+)[.)]\s", title)
    if match:
        return match.group(1)
    if title.strip() in DEV_GOAL_TITLES:
        return "S"
    return None


def goal_anchors(root: Path) -> dict[str, str]:
    """The keys the plan's `Obj.` column can take, with their anchor.

    The number of each runtime objective, plus `S` for the development Goal:
    they are the register's keys, not a list to keep in sync (`kb/goal.md`).
    """
    goal = root / "goal.md"
    if not goal.exists():
        return {}
    text = goal.read_text(encoding="utf-8")
    anchors = {key: goal_anchor(key) for _, key in _GOAL_HEADING.findall(text)}
    if _DEV_GOAL_HEADING.search(text):
        anchors["S"] = goal_anchor("S")
    return anchors


def goal_titles(root: Path) -> dict[str, str]:
    """The register's keys with the objective's title, in `goal.md` order."""
    goal = root / "goal.md"
    if not goal.exists():
        return {}
    text = goal.read_text(encoding="utf-8")
    titles = {key: re.sub(r"^\d+[.)]\s+", "", title) for title, key in _GOAL_HEADING.findall(text)}
    dev = _DEV_GOAL_HEADING.search(text)
    if dev:
        titles["S"] = dev.group(1)
    return titles


def goal_keys(root: Path) -> set[str]:
    return set(goal_anchors(root))


def _check_objectives(root: Path, rows: list[PlanRow]) -> list[str]:
    """The `Obj.` column derives from the register: it is checked, not assumed.

    The task→objective direction lives only here (`kb/plan.md`): an empty key
    is a task serving no objective, a key the register lacks is numbering that
    drifted. Both break the build instead of producing a silent view.
    """
    declared = {row.objective for row in rows if row.objective is not None}
    if not declared:
        return []
    keys = goal_keys(root)
    if not keys:
        return ["goal.md: no numbered objective, but o1/plan.md declares the Obj. column"]
    errors: list[str] = []
    for row in rows:
        if row.objective is None:
            continue
        if not row.objective:
            errors.append(f"o1/plan.md: «{row.task}» without objective (empty Obj. column)")
            continue
        unknown = [key for key in row.objective.split(",") if key.strip() not in keys]
        if unknown:
            errors.append(
                f"o1/plan.md: «{row.task}» points to objectives missing from the register "
                f"({', '.join(key.strip() for key in unknown)})"
            )
    return errors


# A gloss opens its bullet with the index, in the spellings in use:
# «- `w3` — …», «- w1 — …», «- p1 → …», «- **w1 · Title** — …».
_LEGEND_ENTRY = re.compile(r"^\s*[-*]\s+[*`]*([wp]\d+)!?[*`]*\s*[—–:→·-]", re.MULTILINE)
_DEPENDENCY_INDEX = re.compile(r"\b([wp]\d+)!?(?![\w])")


def _check_legend(root: Path, rows: list[PlanRow]) -> list[str]:
    """`w`/`p` indexes of the `Dep.` column against the plan's legend
    (`kb/wait.md`): a gloss without a row is the leftover of a closed task, an
    index without a gloss is a wait without a cause."""
    text = (root / "o1" / "plan.md").read_text(encoding="utf-8")
    legend = set(_LEGEND_ENTRY.findall(text))
    used: dict[str, str] = {}
    for row in rows:
        for index in _DEPENDENCY_INDEX.findall(row.dependency):
            used.setdefault(index, row.task)
    errors = [
        f"plan legend: {index} without a row that carries it in Dep. "
        "(gloss of a closed wait or of a task that left the plan)"
        for index in sorted(legend - used.keys())
    ]
    errors += [
        f"plan legend: {index} in Dep. of «{used[index]}» without gloss"
        for index in sorted(used.keys() - legend)
    ]
    return errors


def _recurrence_rows(text: str) -> list[list[str]]:
    """The table rows of the `## Recurrences` section, header included."""
    rows: list[list[str]] = []
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line.strip()
        if section == _RECURRENCES and line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
    return [row for row in rows if set("".join(row)) - set("-: ")]


def _check_recurrence_row(root: Path, row: list[str], keys: set[str]) -> list[str]:
    next_, cadence, executor, objective, recurrence = row
    errors: list[str] = []
    prefix = f"plan recurrences: «{recurrence}»"
    if executor not in _EXECUTORS:
        errors.append(f"{prefix}: unknown executor «{executor}»")
    if (next_ == "config") != (executor == "scheduler"):
        errors.append(f"{prefix}: `config` and `scheduler` go together")
    elif next_ != "config" and not _NEXT.fullmatch(next_):
        errors.append(f"{prefix}: Next «{next_}» not recognized")
    if executor == "task" and next_.startswith("by "):
        errors.append(f"{prefix}: a `task` row does not carry `by`")
    if cadence not in _CADENCES:
        errors.append(f"{prefix}: unknown cadence «{cadence}»")
    unknown = [key.strip() for key in objective.split(",") if key.strip() not in keys]
    if not objective or unknown:
        errors.append(f"{prefix}: Obj. «{objective}» empty or missing from the register")
    link = _PROCEDURE_LINK.search(recurrence)
    if link is None:
        errors.append(f"{prefix}: without a link to the procedure")
    elif not (root / "o1" / link.group(1)).exists():
        errors.append(f"{prefix}: procedure {link.group(1)} does not exist")
    return errors


def _check_recurrences(root: Path) -> list[str]:
    """The form of the `## Recurrences` section (`kb/recurrence.md`); not the state of
    the dates: a due recurrence is a fact of the round, not a form error."""
    rows = _recurrence_rows((root / "o1" / "plan.md").read_text(encoding="utf-8"))
    if not rows:
        return []
    if rows[0] != _RECURRENCE_COLUMNS:
        return [f"plan recurrences: expected columns {' · '.join(_RECURRENCE_COLUMNS)}"]
    keys = goal_keys(root)
    errors: list[str] = []
    for row in rows[1:]:
        if len(row) != len(_RECURRENCE_COLUMNS):
            errors.append(f"plan recurrences: row with {len(row)} columns — {row}")
            continue
        errors += _check_recurrence_row(root, row, keys)
    return errors


def check_plan_contract(root: Path, rows: list[PlanRow]) -> None:
    """Read the plan and `o2/` as a contract: break instead of degrading.

    A plan row **may** have no detail (`kb/tasks.md`: the file exists «when
    context is needed»), but an `o2/` file that is unbound, unindexed or
    contradicts the plan is a divergence between two sources of the same fact;
    a view ignoring it invites acting on what the plan no longer says
    (`kb/view.md`, «Derived implies verified»).
    """
    errors: list[str] = []
    indexed = o2_index(root)
    on_disk = sorted(
        f"o2/{path.name}" for path in (root / "o2").glob("*.md") if path.name != "tasks.md"
    )

    for relative in indexed:
        if not (root / relative).exists():
            errors.append(f"{relative}: o2/tasks.md entry without a file")
    for relative in on_disk:
        if relative not in indexed:
            errors.append(f"{relative}: file not indexed in o2/tasks.md")

    bound: dict[str, list[str]] = {}
    for row in rows:
        if row.source:
            bound.setdefault(row.source, []).append(row.task)
    for relative in on_disk:
        if relative not in bound:
            errors.append(
                f"{relative}: no o1/plan.md row resolves to this file "
                f"(title «{parse_task(root, relative).title}»)"
            )
        elif len(bound[relative]) > 1:
            errors.append(
                f"{relative}: resolved by multiple plan rows ({', '.join(bound[relative])})"
            )

    for row in rows:
        if not row.source or not row.cycle:
            continue
        detail_cycle = parse_task(root, row.source).cycle
        if detail_cycle != row.cycle:
            errors.append(
                f"{row.source}: cycle mismatch — plan «{row.cycle}», frontmatter «{detail_cycle}»"
            )

    errors += _check_direction(root)
    errors += _check_objectives(root, rows)
    errors += _check_legend(root, rows)
    errors += _check_recurrences(root)

    if errors:
        raise SystemExit("plan × o2 contract violated:\n- " + "\n- ".join(errors))


@dataclass(frozen=True)
class Thread:
    name: str
    title: str
    cycle: str
    objective: str
    body: str


def i3_index(root: Path) -> list[str]:
    """The `i3/` files in the curated order of the `i3/verdicts.md` index."""
    index = root / "i3" / "verdicts.md"
    if not index.exists():
        return []
    names: list[str] = []
    for match in _INDEX_ENTRY.finditer(index.read_text(encoding="utf-8")):
        href = match.group(1)
        if "/" not in href and href != "verdicts.md" and href not in names:
            names.append(href)
    return names


def parse_thread(root: Path, name: str) -> Thread:
    meta, body = split_frontmatter((root / "i3" / name).read_text(encoding="utf-8"))
    title = first_h1(body, name.removesuffix(".md"))
    body = re.sub(r"^# .*\n?", "", body, count=1, flags=re.MULTILINE).strip()
    return Thread(
        name=name,
        title=title,
        cycle=meta.get("cycle", ""),
        objective=meta.get("objective", ""),
        body=body,
    )


def check_verdict_contract(root: Path) -> list[Thread]:
    """Read `i3/` as a contract: index, files and objectives must match.

    A thread measures a `goal.md` objective or is not a thread
    (`kb/verdict.md`): an empty key or one missing from the register breaks the
    build, like the plan's `Obj.` column. A file outside the index or an entry
    without a file are two sources of the same fact that diverge.
    """
    errors: list[str] = []
    indexed = i3_index(root)
    on_disk = sorted(path.name for path in (root / "i3").glob("*.md") if path.name != "verdicts.md")
    for name in indexed:
        if name not in on_disk:
            errors.append(f"i3/{name}: i3/verdicts.md entry without a file")
    for name in on_disk:
        if name not in indexed:
            errors.append(f"i3/{name}: file not indexed in i3/verdicts.md")
    keys = goal_keys(root)
    threads: list[Thread] = []
    for name in (name for name in indexed if name in on_disk):
        thread = parse_thread(root, name)
        if thread.cycle not in {"dev", "runtime"}:
            errors.append(f"i3/{name}: frontmatter cycle «{thread.cycle}» is not dev|runtime")
        if not thread.objective:
            errors.append(f"i3/{name}: no objective in the frontmatter (objective:)")
        else:
            unknown = [k.strip() for k in thread.objective.split(",") if k.strip() not in keys]
            if unknown:
                errors.append(
                    f"i3/{name}: objectives missing from the register ({', '.join(unknown)})"
                )
        threads.append(thread)
    if errors:
        raise SystemExit("i3 × goal contract violated:\n- " + "\n- ".join(errors))
    return threads


def parse_task(root: Path, relative: str) -> TaskDetail:
    path = root / relative
    meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
    if not meta.get("summary"):
        raise SystemExit(f"{relative}: incomplete frontmatter (summary)")
    return TaskDetail(
        path=path,
        title=first_h1(body, path.stem),
        cycle=meta.get("cycle", "—"),
        summary=meta["summary"],
        decide=meta.get("decide", ""),
    )


def pending_proposals(root: Path) -> list[tuple[str, TaskDetail]]:
    """The `o2/` tasks with a proposal to decide, in index order.

    The source is the frontmatter's `decide:` field: it is removed when the
    custodian decides, so a consumed proposal leaves the home on its own.
    """
    tasks = [(relative, parse_task(root, relative)) for relative in o2_index(root)]
    return [(relative, task) for relative, task in tasks if task.decide]


# The only schemes that lead outside the checkout without carrying the
# builder's disk along: `file:` and Windows paths (`C:\…`, read as scheme
# `c:`) are not external, and the final check stops them.
_EXTERNAL_SCHEMES = {"http", "https", "mailto"}


def is_external(target: str) -> bool:
    """A web or mail URL, or an anchor: it stays a link outside the checkout too."""
    parts = urlsplit(target)
    if target.startswith("#"):
        return True
    if parts.scheme:
        return parts.scheme.lower() in _EXTERNAL_SCHEMES
    return target.startswith("//")


def inline_markdown(text: str) -> str:
    """Render inline markdown (code, bold, links) for the home.

    The view is self-contained (`kb/view.md`): a relative link would lead to a
    source outside `view/`, so only its label is rendered. URLs with a scheme
    and anchors stay links.
    """
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)

    def link(match: re.Match[str]) -> str:
        label_html, href = match.group(1), html.unescape(match.group(2))
        if not is_external(href):
            return label_html
        return f'<a href="{html.escape(href, quote=True)}">{label_html}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, escaped)


# --- Pandoc and the sealed compartment ----------------------------------------


def pandoc_ast(markdown: str) -> dict:
    """Pandoc Markdown as a JSON AST, the format the build works on."""
    parsed = subprocess.run(
        ["pandoc", "--from=markdown-native_divs", "--to=json"],
        input=markdown,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    return json.loads(parsed.stdout)


def pandoc_render(document: dict, args: list[str]) -> str:
    return subprocess.run(
        ["pandoc", "--from=json", *args],
        input=json.dumps(document),
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    ).stdout


def _inside(folder: Path, target: str) -> bool:
    path = urlsplit(target).path
    if not path:
        return True
    normal = posixpath.normpath(path)
    return not normal.startswith(("../", "/")) and normal != ".." and (folder / normal).exists()


def close_links(value: object, folder: Path, source: str) -> object:
    """Seal the deck's AST inside `view/`: the sealed compartment.

    A link leaving the directory becomes its label; an image, background ones
    included, must be inside the folder or the build breaks: a missing plate is
    not rendered silently (`kb/view.md`).
    """
    if isinstance(value, list):
        out: list[object] = []
        for child in value:
            closed = close_links(child, folder, source)
            if isinstance(child, dict) and child.get("t") == "Link" and closed is None:
                out.extend(close_links(child["c"][1], folder, source))
            else:
                out.append(closed)
        return out
    if not isinstance(value, dict):
        return value
    kind = value.get("t")
    if kind == "Link":
        target = value["c"][-1][0]
        if not is_external(target) and not _inside(folder, target):
            return None
    if kind == "Image":
        target = value["c"][-1][0]
        if not is_external(target) and not _inside(folder, target):
            raise SystemExit(f"{source}: image outside view/ or missing — «{target}»")
    if kind == "Header":
        for key, target in value["c"][1][2]:
            if key == "data-background-image" and not _inside(folder, target):
                raise SystemExit(f"{source}: slide image outside view/ or missing — «{target}»")
    return {key: close_links(child, folder, source) for key, child in value.items()}


_URL_ATTR = re.compile(r'(?:href|src|data-background-image)="([^"]*)"|url\(([^)]*)\)')


def check_closed(folder: Path) -> None:
    """Final check: no emitted URL leaves `view/` or points to nothing."""
    errors: list[str] = []
    # Pages mirror the repo's paths: they live in subfolders.
    for page in sorted(folder.rglob("*.html")) + sorted(folder.rglob("*.css")):
        base = page.parent
        for match in _URL_ATTR.finditer(page.read_text(encoding="utf-8")):
            target = html.unescape((match.group(1) or match.group(2) or "").strip("'\""))
            if not target or is_external(target):
                continue
            path = urlsplit(target).path
            resolved = (base / path).resolve()
            if folder.resolve() not in resolved.parents and resolved != folder.resolve():
                errors.append(f"{page.relative_to(folder)}: leaves the directory — «{target}»")
            elif not resolved.exists():
                errors.append(f"{page.relative_to(folder)}: target missing — «{target}»")
    if errors:
        raise SystemExit("view/ is not self-contained:\n- " + "\n- ".join(errors))


def register_intro(root: Path, name: str) -> str:
    """Intro of a pole register (`goal.md`/`world.md`): from the H1 to the first H2.

    It is the registers' machine-readable contract: the intro is the pole in
    brief, rendered faithfully by the home; later sections are depth on demand.
    """
    text = (root / f"{name}.md").read_text(encoding="utf-8")
    pattern = re.compile(r"^# .+?\n(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
    match = pattern.search(text)
    if not match or not match.group("body").strip():
        raise SystemExit(f"{name}.md: register intro missing (H1 → first H2)")
    return match.group("body").strip()


def deck_exit() -> str:
    """The exit from the deck, to include after `Reveal.initialize`.

    Reveal uses Alt+arrows to skip fragments and takes the event from the
    browser, while a single «back» should return to the views: Alt+arrows go
    back to the browser, and a fixed link makes the exit visible. A domain
    `DECK_BUILDER` must include the same fragment: `check_deck_exit` verifies
    it. It stays on one line because pandoc's template would indent the next.
    """
    return (
        f'<a class="deck-exit" href="index.html">← {html.escape(label("views"))}</a>'
        "<script>Reveal.configure({keyboardCondition: (event) => !event.altKey});</script>"
    )


def check_deck_exit(page: str) -> None:
    """A deck without the fragment is not published: it would have no exit."""
    if deck_exit() not in page:
        raise SystemExit("deck: exit to views missing; include sources.deck_exit() in the page")


def reveal_page(markdown: str, source: str, title: str, reveal_url: str, folder: Path) -> str:
    """The canonical Reveal deck from Markdown: style, accent and sealed links.

    It is the deck rendering, also used by a domain builder starting from
    Markdown (`DECK_BUILDER` in `project.py`).
    """
    document = close_links(pandoc_ast(markdown), folder, source)
    return pandoc_render(
        document,
        [
            "--standalone",
            "--to=revealjs",
            "--slide-level=2",
            "--css=assets/deck.css",
            "--css=assets/theme.css",
            *(f"--css=assets/{name}" for name in project.LOCAL_CSS),
            f"--metadata=pagetitle:{title}",
            f"--variable=revealjs-url:{reveal_url}",
            "--variable=theme:white",
            "--variable=width:1180",
            "--variable=height:740",
            "--variable=margin:0.05",
            "--variable=center:false",
            "--variable=slideNumber:true",
            f"--variable=include-after:{deck_exit()}",
        ],
    )
