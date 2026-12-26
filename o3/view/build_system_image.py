"""Generate the system image's static home: the map of the action cycle.

The home orients toward the runtime Goal, the six acts of the cycle and the
runtime World. Runtime cycle and development meta-cycle stay in the model (see
`development-meta-cycle`), but the home does not expose them as modes: each
slot has a single primary link. The CSS shared across repos stays the minimal
contract of the classes emitted here, not an archive of speculative components.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import group
import project
from sources import (
    goal_anchor,
    goal_titles,
    inline_markdown,
    label,
    pending_proposals,
    register_intro,
)

# --- Home structure, canon --------------------------------------------------------

# The cycle's two columns and slot positions, in the order faithful to Norman:
# execution goes down from the Goal to the World (o1->o2->o3), evaluation comes
# up from the World to the Goal (i3->i2->i1).
# Names, directions and descriptions follow the repo's language (`LABELS` in
# `sources.py`, chosen by `LANGUAGE` in `project.py`).
COLUMNS = {
    "execution": ("goes-down", ["o1", "o2", "o3"]),
    "evaluation": ("comes-up", ["i3", "i2", "i1"]),
}

# For each slot: its href, the collection index rendered at the same path as in
# the repo. The description is the canon's: the repo replaces it in
# `project.py` (`DESCRIPTIONS`), not here, so this file stays the same in every
# repo.
SLOTS = {
    "o1": "o1/plan.html",
    "o2": "o2/tasks.html",
    "o3": "o3/prescriptions.html",
    "i3": "i3/verdicts.html",
    "i2": "i2/interpretations.html",
    "i1": "i1/perceptions.html",
}


def slot_description(key: str) -> str:
    """The slot's description: the one in `project.py` if present, or the canon's.

    `getattr` copes with a `project.py` written before the field existed.
    """
    local = getattr(project, "DESCRIPTIONS", {})
    unknown = sorted(set(local) - set(SLOTS))
    if unknown:
        raise SystemExit(f"project.py: DESCRIPTIONS names unknown slots: {', '.join(unknown)}")
    return local.get(key, label(f"{key}-desc"))


def home_pages() -> list[tuple[str, str]]:
    """The domain pages the home links beside the deck: `HOME_PAGES` of `project.py`.

    Each path must be a page of the view: `group.PAGE` refuses here URLs and
    paths that leave it, and `check_closed` stops the build if the page is
    missing. `getattr` copes with a `project.py` written before the field existed.
    """
    pages = list(getattr(project, "HOME_PAGES", []))
    for text, page in pages:
        if not text.strip():
            raise SystemExit(f"project.py: HOME_PAGES has an empty label — «{page}»")
        if not group.PAGE.fullmatch(page):
            raise SystemExit(f"project.py: HOME_PAGES wants an .html page of the view — «{page}»")
    return pages


# --- Helpers ------------------------------------------------------------------


def readme_title(root: Path) -> str:
    for line in (root / "README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise SystemExit("README.md: H1 missing")


_INCIPIT = re.compile(r"<!--\s*incipit\s*-->(?P<body>.*?)<!--\s*/incipit\s*-->", re.DOTALL)
# Lines that do not open a prose paragraph: headings, lists, code, HTML, images, tables.
_NOT_PROSE = re.compile(r"^(#|[-*+] |\d+[.)] |```|~~~|<|!\[|\||>)")


def readme_incipit(root: Path) -> str | None:
    """The README's opening, in Markdown: what the artifact does, in three or four lines.

    It is the block between `<!-- incipit -->` and `<!-- /incipit -->`, if
    present, or else the first prose paragraph right under the H1. The view's
    home shows it under the title and publishes it in
    `<meta name="description">`, where the group home reads it.
    """
    text = (root / "README.md").read_text(encoding="utf-8")
    marked = _INCIPIT.search(text)
    if marked:
        body = " ".join(line.strip() for line in marked.group("body").splitlines() if line.strip())
        return body or None
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    if start is None:
        return None
    para: list[str] = []
    for line in lines[start + 1 :]:
        stripped = line.strip()
        if not stripped:
            if para:
                break
            continue
        if not para and _NOT_PROSE.match(stripped):
            return None
        para.append(stripped)
    return " ".join(para) or None


def emphasis(rendered: str) -> str:
    """Italics `_x_` or `*x*`, which `inline_markdown` leaves as they are."""
    return re.sub(r"(?<![\w*])([_*])(?=\S)([^_*<]+?)(?<=\S)\1(?![\w*])", r"<em>\2</em>", rendered)


def plain_text(markdown: str) -> str:
    """Inline Markdown reduced to text: links to their text, markers removed."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", markdown)
    text = re.sub(r"(\*\*|__|\*|_|`)(?=\S)(.+?)(?<=\S)\1", r"\2", text)
    return re.sub(r"\s+", " ", text).strip()


def render_block(block: str) -> str:
    """Render a markdown block faithfully: prose in <p>, bullet lists in <ul>,
    and a lead-in plus list mixed within the same block."""
    parts: list[str] = []
    para: list[str] = []
    items: list[str] = []

    def flush_para() -> None:
        if para:
            parts.append(f"<p>{inline_markdown(' '.join(para))}</p>")
            para.clear()

    def flush_list() -> None:
        if items:
            lis = "".join(f"<li>{inline_markdown(item)}</li>" for item in items)
            parts.append(f"<ul>{lis}</ul>")
            items.clear()

    for raw in block.splitlines():
        line = raw.strip()
        match = re.match(r"^[-*]\s+(.*)$", line)
        if match:
            flush_para()
            items.append(match.group(1))
        elif line:
            flush_list()
            para.append(line)
    flush_para()
    flush_list()
    return "\n".join(parts)


def render_markdown(markdown: str) -> str:
    blocks = (block.strip() for block in markdown.split("\n\n"))
    return "\n".join(render_block(block) for block in blocks if block)


def pole_links(items: list[tuple[str, str]], label: str) -> str:
    if not items:
        return ""
    links = "\n".join(
        f'          <a href="{html.escape(href, quote=True)}">{inline_markdown(title)}</a>'
        for title, href in items
    )
    return f"""        <nav class="pole-links" aria-label="{html.escape(label, quote=True)}">
{links}
        </nav>"""


def goal_links(root: Path) -> list[tuple[str, str]]:
    """Each objective leads to its stable anchor in `goal.html`."""
    links = [(title, f"goal.html#{goal_anchor(key)}") for key, title in goal_titles(root).items()]
    return links + [(label("register"), "goal.html")]


# --- Sezioni ------------------------------------------------------------------


def goal_pole_html(root: Path) -> str:
    goal = register_intro(root, "goal")
    return f"""      <section class="pole pole-goal">
        <p class="kicker">{html.escape(label("goal"))}</p>
{render_markdown(goal)}
{pole_links(goal_links(root), label("goal"))}
      </section>"""


def world_pole_html(root: Path) -> str:
    world = register_intro(root, "world")
    return f"""      <section class="pole pole-world">
        <p class="kicker">{html.escape(label("world"))}</p>
{render_markdown(world)}
{pole_links([(label("register"), "world.html")], label("world"))}
      </section>"""


def proposals_html(root: Path) -> str:
    """The proposals awaiting the custodian, from the release: they stay reachable
    even after leaving the latest rounds, and the delegation register is one click away."""
    items = [
        f'          <li><a href="{html.escape(relative.removesuffix(".md") + ".html", quote=True)}">'
        f"{html.escape(task.title)}</a> — {inline_markdown(task.decide)}</li>"
        for relative, task in pending_proposals(root)
    ] or [f"          <li>{html.escape(label('no-pending'))}</li>"]
    links = (
        pole_links([(label("delegation"), "autonomy.html")], label("delegation"))
        if (root / "autonomy.md").exists()
        else ""
    )
    body = "\n".join(items)
    return f"""      <section class="pole proposte">
        <h2>{html.escape(label("pending"))}</h2>
        <ul>
{body}
        </ul>
{links}
      </section>"""


def card_html(key: str) -> str:
    href = SLOTS[key]
    desc = slot_description(key)
    return f"""          <div class="cycle-card" data-slot="{key}">
            <span class="cycle-key">{html.escape(key)}</span>
            <h3>
              <a class="card-title" href="{html.escape(href, quote=True)}">{html.escape(label(key))}</a>
            </h3>
            <small>{desc}</small>
          </div>"""


def cycle_html() -> str:
    columns = []
    for name, (direction, keys) in COLUMNS.items():
        cards = "\n".join(card_html(key) for key in keys)
        columns.append(
            f'          <div class="cycle-column">\n'
            f"            <h2>{html.escape(label(name))} "
            f'<span class="arc-dir">{html.escape(label(direction))}</span></h2>\n'
            f"{cards}\n          </div>"
        )
    grid = "\n".join(columns)
    return f"""      <section class="cycle" aria-label="{html.escape(label("cycle"), quote=True)}">
        <div class="cycle-grid">
{grid}
        </div>
      </section>"""


def provenance_html(provenance: dict[str, str] | None) -> str:
    """The built revision and the toolchain; without them the view declares itself a preview.

    The local build renders the working tree, changes and untracked files
    included: it attributes them to no commit (`kb/view.md`).
    """
    if not provenance:
        return (
            '\n    <footer class="provenance">\n'
            f"      <p>{html.escape(label('preview'))}</p>\n    </footer>"
        )
    tools = " · ".join(provenance[key] for key in ("pandoc", "prettier") if provenance.get(key))
    if provenance.get("canon"):
        tools = f"method {provenance['canon'][:12]} · {tools}"
    return (
        '\n    <footer class="provenance">\n'
        f"      <p>Commit <code>{html.escape(provenance['commit'][:12])}</code>"
        f" · {html.escape(tools)}</p>\n    </footer>"
    )


def render(root: Path, deck: bool, provenance: dict[str, str] | None = None) -> str:
    title = readme_title(root)
    incipit = readme_incipit(root)
    meta = (
        f'\n    <meta name="description" content="{html.escape(plain_text(incipit), quote=True)}" />'
        if incipit
        else ""
    )
    lead = f'\n      <p class="lead">{emphasis(inline_markdown(incipit))}</p>' if incipit else ""
    # The deck is the artifact's curated story, not a stage: the home links it
    # as an entry of its own, and beside it the domain pages the repo declares.
    # The group home reads these from here (`group._PAGE_LINK`).
    entries = []
    if deck:
        entries.append(f'<a class="deck-link" href="presentation.html">{label("presentation")}</a>')
    entries += [
        f'<a class="deck-link page-link" href="{page}">{html.escape(text)}</a>'
        for text, page in home_pages()
    ]
    deck_link = f"\n      <p>{' '.join(entries)}</p>" if entries else ""
    return f"""<!doctype html>
<html lang="{project.LANGUAGE}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />{meta}
    <title>{html.escape(project.CODE)} · {html.escape(title)}</title>
    <link rel="stylesheet" href="assets/system-image.css" />
    <link rel="stylesheet" href="assets/theme.css" />
  </head>
  <body>
    <header class="hero">
      <p class="kicker">{html.escape(label("artifact"))}</p>
      <h1>{html.escape(title)}</h1>{lead}{deck_link}
    </header>

    <main>
{proposals_html(root)}
{goal_pole_html(root)}
{cycle_html()}
{world_pole_html(root)}
    </main>{provenance_html(provenance)}
  </body>
</html>
"""
