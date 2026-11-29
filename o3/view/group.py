"""The group site: the members of the instance and the home that lists them.

A group is an instance of the method plus the repositories it coordinates. The
instance declares them in its own `world.md`, in a `## Members` section with
one entry per repository and the name of the checkout in bold:

    ## Members

    Title: Home
    Introduction: The artifacts and repositories of the home.

    - **[salute](https://github.com/...)** — Personal wellbeing and health
    - **economia** — Financial management
      - address: http://10.0.0.4:8001/
    - **gestionale** — Danea Easyfatt
      - outside method
      - description: Three or four lines on what it does, wrapped
        freely.

The `Title:` line gives the name of the site (without it, «Group <instance>»),
`Introduction:` the sentence under the title. The link on the bold name is the
URL of the repository, which the tile offers as «Repository». The language of
the labels is `LANGUAGE` of the instance's `project.py`. The text of the tile
of a member of the method is the incipit of its README, which its view
publishes (`build_system_image.readme_incipit`). Under every entry, optional
fields in a nested list: `description` (the text of the members outside the
method, and the fallback of whoever does not publish yet), `address` (the view
is served by another host: the tile links it there and reads its `/_status`),
`outside method` (a member of the group that does not adopt the method: a
static tile, without link or version). The addresses of internal services are
IPs, not host names: the mixed Windows/Linux network does not resolve them
all.

The build of the instance renders the list in `view/group.json` (`members`):
the served list also comes from a clean commit. A `world.md` without the
section is not a group instance and produces no file; an empty section is the
minimal case, the instance that serves itself alone.

`serve.py --group BASE --instance NAME` serves the site: `BASE/<repo>` is the
publishing folder of each repository (`build.py --publish`), `/` the home
composed here at every request, `/<repo>/` the published version of that
repository. Standard library only: it runs on Windows hosts too.
"""

from __future__ import annotations

import html
import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

FILE = "group.json"

_SECTION = re.compile(r"^## Members[ \t]*\n(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
_ENTRY = re.compile(
    r"^- \*\*(?:\[(?P<link>[^\]]+)\]\((?P<url>[^)]*)\)|(?P<plain>[^*]+))\*\*(?P<rest>.*)$"
)
# Lines of the section that apply to the whole site, outside the entries.
_HEADER = re.compile(r"^(?P<key>Title|Introduction):[ \t]*(?P<value>\S.*?)[ \t]*$")
_URL = re.compile(r"https?://\S+")
_FIELD = re.compile(r"^(?P<key>[a-z][a-z ]*?)(?::[ \t]*(?P<value>.*))?$")
FIELDS = {"description", "address", "outside method"}
# A remote view that does not answer must not stop the home.
TIMEOUT = 2.0
NAME = re.compile(r"[a-z0-9][a-z0-9._-]*")

LABELS = {
    "it": {
        "title": "Gruppo",
        "instance": "coordinatore del gruppo",
        "outside": "fuori metodo",
        "canon": "method",
        "commit": "commit pubblicato",
        "repo": "Repository",
        "pending": "richiesto {sha}, non ancora pubblicato",
        "failed": "ultima pubblicazione fallita",
        "unreachable": "stato non raggiungibile",
        "views": "Artefatto",
        "presentation": "Presentazione",
        "unpublished": "non ancora pubblicato",
        "intro": "Gli artefatti e i repository del gruppo.",
        "chat": "Chat di coordinamento",
        "chat_open": "Apri a tutta pagina",
        "chat_note": "Raggiungibile solo dal PC che la ospita: ascolta su loopback.",
    },
    "en": {
        "title": "Group",
        "instance": "group coordinator",
        "outside": "outside the method",
        "canon": "method",
        "commit": "published commit",
        "repo": "Repository",
        "pending": "requested {sha}, not published yet",
        "failed": "last publication failed",
        "unreachable": "status unreachable",
        "views": "Artifact",
        "presentation": "Presentation",
        "unpublished": "not published yet",
        "intro": "The artifacts and repositories of the group.",
        "chat": "Coordination chat",
        "chat_open": "Open full page",
        "chat_note": "Reachable only from the host PC: it listens on loopback.",
    },
}


@dataclass(frozen=True)
class Member:
    name: str
    description: str
    text: str = ""
    address: str | None = None
    outside: bool = False
    repo: str | None = None

    @property
    def local(self) -> bool:
        """Served by this site, under `/<name>/`."""
        return not self.outside and self.address is None

    def data(self) -> dict:
        data: dict = {"name": self.name, "description": self.description}
        if self.text:
            data["text"] = self.text
        if self.address:
            data["address"] = self.address
        if self.outside:
            data["outside_method"] = True
        if self.repo:
            data["repo"] = self.repo
        return data


@dataclass(frozen=True)
class Group:
    title: str | None
    members: list[Member]
    intro: str | None = None


def _error(text: str) -> SystemExit:
    return SystemExit(f"world.md, «Members»: {text}")


def group(root: Path) -> Group | None:
    """Title and members declared in the instance's `world.md`, or None if it is not one."""
    world = root / "world.md"
    if not world.exists():
        return None
    match = _SECTION.search(world.read_text(encoding="utf-8"))
    if not match:
        return None
    title = intro = None
    # Entries: [line of the entry, {field: value}]. The formatter wraps long
    # lines: indented ones continue the entry or the open field.
    entries: list[tuple[list[str], dict[str, str]]] = []
    current: tuple[list[str], dict[str, str]] | None = None
    field: str | None = None
    for line in match.group("body").splitlines():
        stripped = line.strip()
        if line.startswith("- "):
            current = ([stripped], {})
            entries.append(current)
            field = None
        elif stripped and line.startswith((" ", "\t")):
            if current is None:
                raise _error(f"indented line outside an entry — «{stripped}»")
            head, fields = current
            if stripped.startswith("- "):
                parsed = _FIELD.match(stripped[2:].strip())
                key = parsed.group("key") if parsed else None
                if key not in FIELDS:
                    raise _error(f"unknown field — «{stripped}»")
                if key in fields:
                    raise _error(f"field «{key}» repeated — «{head[0]}»")
                fields[key] = (parsed.group("value") or "").strip()
                field = key
            elif field:
                fields[field] = f"{fields[field]} {stripped}".strip()
            else:
                head[0] += " " + stripped
        else:
            # An empty line or the prose of the section close the entry.
            current, field = None, None
            header = _HEADER.match(stripped)
            if header and header.group("key") == "Title":
                title = header.group("value")
            elif header:
                intro = header.group("value")
    found: list[Member] = []
    for (line,), fields in entries:
        entry = _ENTRY.match(line)
        if not entry:
            raise _error(f"entry without a bold name — «{line}»")
        name = (entry.group("link") or entry.group("plain")).strip()
        if not NAME.fullmatch(name):
            raise _error(f"«{name}» is not the name of a checkout")
        if any(member.name == name for member in found):
            raise _error(f"«{name}» appears twice")
        description = entry.group("rest").strip().removeprefix("—").strip()
        description = description.split(" — ")[0].strip()
        outside = "outside method" in fields
        if outside and fields["outside method"]:
            raise _error(f"«outside method» takes no value — «{name}»")
        address = fields.get("address")
        if address is not None and not re.fullmatch(r"https?://\S+", address):
            raise _error(f"«{name}»: the address is not an http URL — «{address}»")
        if outside and address:
            raise _error(f"«{name}»: a member outside the method has no view address")
        if "description" in fields and not fields["description"]:
            raise _error(f"«{name}»: empty description")
        # The link on the name is the URL of the repository; a non-http one is not offered.
        url = (entry.group("url") or "").strip()
        url = url if _URL.fullmatch(url) else ""
        found.append(
            Member(name, description, fields.get("description", ""), address, outside, url or None)
        )
    return Group(title, found, intro)


def members(root: Path) -> list[Member] | None:
    """The members declared in the instance's `world.md`, or None if it is not an instance."""
    found = group(root)
    return None if found is None else found.members


def manifest(found: Group | list[Member], language: str) -> str:
    """The content of `view/group.json`."""
    if isinstance(found, list):
        found = Group(None, found)
    data: dict = {"language": language}
    if found.title:
        data["title"] = found.title
    if found.intro:
        data["introduction"] = found.intro
    data["members"] = [m.data() for m in found.members]
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


# --- Server side -------------------------------------------------------------------


def release(base: Path, name: str) -> Path | None:
    """The published version served for `name`, or None if there is no valid one."""
    try:
        current = (base / name / "current").read_text(encoding="utf-8").strip()
    except (FileNotFoundError, NotADirectoryError):
        return None
    folder = base / name / "releases" / current
    if current and (folder / "index.html").is_file():
        return folder
    return None


def read(base: Path, instance: str) -> tuple[str, Group]:
    """Language, title and members from the instance's published list; no list, no members."""
    folder = release(base, instance)
    path = folder / FILE if folder else None
    if not path or not path.is_file():
        return "en", Group(None, [])
    data = json.loads(path.read_text(encoding="utf-8"))
    found = []
    for m in data.get("members", []):
        if not NAME.fullmatch(m.get("name", "")):
            continue
        address = m.get("address")
        if address and not _URL.fullmatch(address):
            address = None
        repo = m.get("repo")
        if repo and not _URL.fullmatch(repo):
            repo = None
        found.append(
            Member(
                m["name"],
                m.get("description", ""),
                m.get("text", ""),
                address,
                bool(m.get("outside_method")),
                repo,
            )
        )
    language = data.get("language", "en")
    title = data.get("title") or None
    intro = data.get("introduction") or None
    return (language if language in LABELS else "en"), Group(title, found, intro)


def names(base: Path, instance: str) -> set[str]:
    """The served prefixes: the instance and the members served by this site."""
    return {instance} | {m.name for m in read(base, instance)[1].members if m.local}


_TITLE = re.compile(r"<title>(.*?)</title>", re.DOTALL)
_ACCENT = re.compile(r"--accent:\s*(#[0-9a-fA-F]{6})")
_INCIPIT = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"')


@dataclass(frozen=True)
class Card:
    """What the home shows of the served version of a member."""

    title: str | None = None
    accent: str | None = None
    incipit: str | None = None
    deck: bool = False
    status: dict | None = None
    reached: bool = True


def _from_texts(index: str | None, theme: str | None) -> tuple[str | None, str | None, str | None]:
    """Title, accent and README incipit, as the view publishes them."""
    title = _TITLE.search(index) if index else None
    accent = _ACCENT.search(theme) if theme else None
    incipit = _INCIPIT.search(index) if index else None
    return (
        html.unescape(title.group(1).strip()) if title else None,
        accent.group(1) if accent else None,
        html.unescape(incipit.group(1)).strip() or None if incipit else None,
    )


def _card(base: Path, name: str) -> Card:
    """Title, accent, deck and publishing status of a member served here."""
    try:
        status = json.loads((base / name / "status.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, NotADirectoryError, json.JSONDecodeError):
        status = None
    folder = release(base, name)
    if folder is None:
        return Card(status=status)
    theme = folder / "assets" / "theme.css"
    title, accent, incipit = _from_texts(
        (folder / "index.html").read_text(encoding="utf-8"),
        theme.read_text(encoding="utf-8") if theme.is_file() else None,
    )
    return Card(title, accent, incipit, (folder / "presentation.html").is_file(), status)


def _get(url: str, method: str = "GET") -> str | None:
    try:
        request = urllib.request.Request(url, method=method)
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, OSError, ValueError):
        return None


def _remote(address: str) -> Card:
    """The card of a member served by another host, read from its site."""
    root = address if address.endswith("/") else address + "/"
    index = _get(root)
    if index is None:
        return Card(reached=False)
    raw = _get(root + "_status")
    try:
        status = json.loads(raw) if raw else None
    except json.JSONDecodeError:
        status = None
    title, accent, incipit = _from_texts(index, _get(root + "assets/theme.css"))
    deck = _get(root + "presentation.html", "HEAD") is not None
    return Card(title, accent, incipit, deck, status if isinstance(status, dict) else None)


def _short(sha: object) -> str | None:
    return sha[:7] if isinstance(sha, str) and sha else None


def _version(card: Card, labels: dict[str, str]) -> str:
    """Canon marker, served commit and date; highlighted if it is not the requested one."""
    if not card.reached:
        return f'<p class="version warn">{html.escape(labels["unreachable"])}</p>'
    status = card.status or {}
    parts = []
    marker = status.get("served_marker")
    if isinstance(marker, dict):
        version = marker.get("method_version") or _short(marker.get("method_commit"))
        if version:
            parts.append(f"{html.escape(labels['canon'])} <code>{html.escape(str(version))}</code>")
    served = _short(status.get("served_commit"))
    if served:
        text = f"{html.escape(labels['commit'])} <code>{html.escape(served)}</code>"
        date = status.get("served_date")
        if isinstance(date, str) and date:
            text += f" · {html.escape(date[:10])}"
        parts.append(text)
    line = f'<p class="version">{" · ".join(parts)}</p>' if parts else ""
    warnings = []
    requested = status.get("requested")
    if isinstance(requested, str) and requested and requested != status.get("served_commit"):
        warnings.append(labels["pending"].format(sha=_short(requested)))
    if status.get("ok") is False:
        warnings.append(labels["failed"])
    if warnings:
        line += f'<p class="version warn">{html.escape(" · ".join(warnings))}</p>'
    return line


def _code(text: str) -> str:
    """Markdown inline code, the only kind the descriptions carry."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def home(base: Path, instance: str, chat: str | None = None) -> str:
    """The home of the group: the instance and the members, each toward its views.

    With `chat`, the address of the coordinator's chat (`o3/chat/serve.py`), the
    home embeds it in a frame. The chat listens only on loopback: the frame works
    from the browser of the host PC, elsewhere it stays empty.
    """
    language, found = read(base, instance)
    labels = LABELS[language]
    cards = []
    # The instance can also declare itself, for the description: it stays at the
    # top and served here, whatever field the entry carries.
    own = next((m for m in found.members if m.name == instance), None)
    coordinator = Member(
        instance,
        own.description if own else "",
        own.text if own else "",
        repo=own.repo if own else None,
    )
    others = [m for m in found.members if m.name != instance]
    for member in [coordinator, *others]:
        name = html.escape(member.name)
        tags = []
        if member is coordinator:
            tags.append(f'<span class="badge">{html.escape(labels["instance"])}</span>')
        repo = (
            f'<a href="{html.escape(member.repo, quote=True)}">{html.escape(labels["repo"])}</a>'
            if member.repo
            else ""
        )
        text = member.text or member.description
        description = f"<p>{_code(html.escape(text))}</p>" if text else ""
        if member.outside:
            heading = (
                html.escape(member.description) if member.description else f"<code>{name}</code>"
            )
            if member.description and member.text:
                description = f"<p>{_code(html.escape(member.text))}</p>"
            elif member.description:
                description = ""
            tags.append(f'<span class="outside">{html.escape(labels["outside"])}</span>')
            cards.append(
                '      <li class="member static">\n'
                f"        <h2>{heading} {' '.join(tags)}</h2>\n"
                f"        {description}{f'<p>{repo}</p>' if repo else ''}\n"
                "      </li>"
            )
            continue
        if member.address:
            card = _remote(member.address)
            href = member.address if member.address.endswith("/") else member.address + "/"
        else:
            card = _card(base, member.name)
            href = f"{member.name}/"
        href = html.escape(href, quote=True)
        # The README incipit, published by the view, wins over the text declared
        # in the instance: that stays the fallback of whoever does not publish.
        if card.incipit:
            description = f"<p>{html.escape(card.incipit)}</p>"
        style = f' style="--accent: {card.accent}"' if card.accent else ""
        heading = html.escape(card.title) if card.title else f"<code>{name}</code>"
        anchors = []
        if card.title is not None or not card.reached:
            anchors.append(f'<a href="{href}">{html.escape(labels["views"])}</a>')
        if card.title is not None and card.deck:
            anchors.append(
                f'<a href="{href}presentation.html">{html.escape(labels["presentation"])}</a>'
            )
        if repo:
            anchors.append(repo)
        links = f"<p>{' · '.join(anchors)}</p>" if anchors else ""
        if card.title is None and card.reached:
            links = f'<p class="missing">{html.escape(labels["unpublished"])}</p>' + links
        tag = f" {' '.join(tags)}" if tags else ""
        cards.append(
            f'      <li class="member"{style}>\n'
            f"        <h2>{heading}{tag}</h2>\n"
            f"        {description}{_version(card, labels)}{links}\n"
            "      </li>"
        )
    group_title = found.title or f"{labels['title']} {instance}"
    chat_section = ""
    if chat:
        address = html.escape(chat, quote=True)
        chat_section = (
            '      <section class="chat">\n'
            f"        <h2>{html.escape(labels['chat'])}"
            f' <a href="{address}" target="_blank" rel="noopener">{html.escape(labels["chat_open"])}</a></h2>\n'
            f'        <iframe src="{address}" title="{html.escape(labels["chat"], quote=True)}"></iframe>\n'
            f'        <p class="note">{html.escape(labels["chat_note"])}</p>\n'
            "      </section>\n"
        )
    return f"""<!doctype html>
<html lang="{language}">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{html.escape(group_title)}</title>
    <style>
      :root {{ color-scheme: light dark; --ink: #1f2937; --muted: #6b7280; --bg: #f9fafb; --card: #ffffff; --line: #e5e7eb; --warn: #b45309; }}
      @media (prefers-color-scheme: dark) {{ :root {{ --ink: #e5e7eb; --muted: #9ca3af; --bg: #111827; --card: #1f2937; --line: #374151; --warn: #fbbf24; }} }}
      body {{ margin: 0; padding: 2rem 1rem; background: var(--bg); color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }}
      main {{ max-width: 46rem; margin: 0 auto; }}
      h1 {{ margin: 0 0 .25rem; }}
      .intro {{ color: var(--muted); margin: 0 0 1.5rem; }}
      ul {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 1rem; }}
      .member {{ background: var(--card); border: 1px solid var(--line); border-left: 6px solid var(--accent, var(--muted)); border-radius: 8px; padding: 1rem 1.25rem; }}
      .member h2 {{ font-size: 1.15rem; margin: 0 0 .25rem; }}
      .member p {{ margin: .25rem 0; }}
      .badge {{ display: inline-block; font-size: .75rem; font-weight: 600; vertical-align: middle; color: #fff; background: var(--accent, var(--muted)); border-radius: 999px; padding: .1rem .6rem; }}
      .outside {{ display: inline-block; font-size: .75rem; font-weight: 600; vertical-align: middle; color: var(--muted); border: 1px solid var(--line); border-radius: 999px; padding: .05rem .55rem; }}
      .static {{ border-left-style: dashed; }}
      .version {{ color: var(--muted); font-size: .85rem; }}
      .warn {{ color: var(--warn); font-weight: 600; }}
      .missing {{ color: var(--muted); font-style: italic; }}
      a {{ color: var(--accent, inherit); font-weight: 600; }}
      .chat {{ margin: 0 0 1.5rem; }}
      .chat h2 {{ font-size: 1.15rem; margin: 0 0 .5rem; display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; }}
      .chat h2 a {{ font-size: .85rem; }}
      .chat iframe {{ display: block; width: 100%; height: 75vh; border: 1px solid var(--line); border-radius: 8px; background: var(--card); }}
      .note {{ color: var(--muted); font-size: .85rem; margin: .25rem 0 0; }}
    </style>
  </head>
  <body>
    <main>
      <h1>{html.escape(group_title)}</h1>
      <p class="intro">{html.escape(found.intro or labels["intro"])}</p>
{chat_section}      <ul>
{chr(10).join(cards)}
      </ul>
    </main>
  </body>
</html>
"""
