"""The group site: members from the instance's world, home and routes of serve.py."""

import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

BUILDERS = Path(__file__).resolve().parents[1] / "o3" / "view"
sys.path.insert(0, str(BUILDERS))

import build_system_image
import group
import project
import serve

WORLD = """# World

Intro.

## Members

- **[nixos](https://example.org/nixos)** — Host configuration — checkout `~/nixos`
- **salute** — Wellbeing

## Other

- **non-membro** — outside the section
"""


def publish(
    base: Path,
    name: str,
    title: str,
    accent: str = "#123456",
    deck: bool = False,
    members: list[dict] | None = None,
    status: dict | None = None,
    incipit: str | None = None,
) -> None:
    folder = base / name / "releases" / "r1"
    (folder / "assets").mkdir(parents=True)
    # As prettier renders it: the meta wraps between the attributes.
    meta = f'<meta\n      name="description"\n      content="{incipit}"\n    />' if incipit else ""
    (folder / "index.html").write_text(f'{meta}<title>{title}</title><a href="o1/plan.html">p</a>')
    (folder / "assets" / "theme.css").write_text(f":root {{\n  --accent: {accent};\n}}\n")
    (folder / "o1").mkdir()
    (folder / "o1" / "plan.html").write_text("plan")
    if deck:
        (folder / "presentation.html").write_text("deck")
    if members is not None:
        (folder / group.FILE).write_text(json.dumps({"language": "it", "members": members}))
    (base / name / "current").write_text("r1\n")
    (base / name / "status.json").write_text(json.dumps(status or {"ok": True}))


class MemberTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_section_read(self):
        (self.root / "world.md").write_text(WORLD)
        members = group.members(self.root)
        self.assertEqual([m.name for m in members], ["nixos", "salute"])
        self.assertEqual(members[0].description, "Host configuration")
        self.assertEqual(members[0].repo, "https://example.org/nixos")
        self.assertIsNone(members[1].repo)

    def test_wrapped_entry(self):
        (self.root / "world.md").write_text(
            "# W\n\n## Members\n\n- **[salute](u)** — Health of the\n  custodian —\n  checkout `~/salute`\n"
        )
        self.assertEqual(group.members(self.root)[0].description, "Health of the custodian")

    def test_without_section_not_an_instance(self):
        (self.root / "world.md").write_text("# World\n\nIntro.\n")
        self.assertIsNone(group.members(self.root))

    def test_empty_section_minimal_case(self):
        (self.root / "world.md").write_text("# World\n\nIntro.\n\n## Members\n\nNone.\n")
        self.assertEqual(group.members(self.root), [])

    def test_duplicate_refused(self):
        (self.root / "world.md").write_text("# W\n\n## Members\n\n- **a** — x\n- **a** — y\n")
        with self.assertRaises(SystemExit):
            group.members(self.root)

    def test_nested_fields_and_title(self):
        (self.root / "world.md").write_text(
            "# W\n\n## Members\n\nTitle: TT Artifacts\nIntroduction: List of the artifacts.\n\n"
            "- **bi** — Business Intelligence — checkout `~/bi`\n"
            "  - description: Gathers the sales data and makes\n"
            "    them consultable.\n"
            "- **danea-auto** — Automations\n"
            "  - address: http://10.0.0.4:8001/\n"
            "- **gestionale** — Danea Easyfatt\n"
            "  - outside method\n"
        )
        found = group.group(self.root)
        self.assertEqual(found.title, "TT Artifacts")
        self.assertEqual(found.intro, "List of the artifacts.")
        bi, danea, gestionale = found.members
        self.assertEqual(bi.description, "Business Intelligence")
        self.assertEqual(bi.text, "Gathers the sales data and makes them consultable.")
        self.assertEqual(danea.address, "http://10.0.0.4:8001/")
        self.assertFalse(danea.local)
        self.assertTrue(gestionale.outside)
        data = json.loads(group.manifest(found, "it"))
        self.assertEqual(data["title"], "TT Artifacts")
        self.assertEqual(data["introduction"], "List of the artifacts.")
        self.assertEqual(
            data["members"][2],
            {"name": "gestionale", "description": "Danea Easyfatt", "outside_method": True},
        )

    def test_invalid_fields_refused(self):
        for body in (
            "- **a** — x\n  - color: red\n",
            "- **a** — x\n  - address: danea2:8001\n",
            "- **a** — x\n  - outside method\n  - address: http://10.0.0.1/\n",
            "- **a** — x\n  - description: one\n  - description: two\n",
            "- **a** — x\n\n  - description: detached\n",
        ):
            (self.root / "world.md").write_text("# W\n\n## Members\n\n" + body)
            with self.subTest(body=body), self.assertRaises(SystemExit):
                group.group(self.root)

    def test_entry_without_bold_refused(self):
        (self.root / "world.md").write_text("# W\n\n## Members\n\n- a — x\n")
        with self.assertRaises(SystemExit):
            group.members(self.root)


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        publish(
            self.base,
            "casa",
            "Casa",
            "#db2777",
            members=[
                {"name": "nixos", "description": "Host"},
                {"name": "salute", "description": "Wellbeing"},
            ],
        )
        publish(self.base, "nixos", "NixOS", "#c2410c", deck=True)
        # `salute` is declared but not published yet.
        handler = type("H", (serve.GroupHandler,), {"base": self.base, "instance": "casa"})
        handler.log_message = lambda *args: None
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.tmp.cleanup()

    def get(self, path: str) -> tuple[int, str]:
        try:
            with urllib.request.urlopen(self.url + path) as response:
                return response.status, response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            error.close()
            return error.code, ""

    def test_home_lists_instance_and_members(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn('href="casa/"', body)
        self.assertIn('href="nixos/presentation.html"', body)
        self.assertIn("--accent: #c2410c", body)
        self.assertIn("non ancora pubblicato", body)
        self.assertNotIn('href="salute/"', body)
        self.assertNotIn("<iframe", body)

    def test_view_of_a_member(self):
        self.assertEqual(self.get("/nixos/o1/plan.html"), (200, "plan"))
        self.assertEqual(json.loads(self.get("/nixos/_status")[1]), {"ok": True})

    def test_routes_outside_the_group(self):
        self.assertEqual(self.get("/other/")[0], 404)
        self.assertEqual(self.get("/salute/")[0], 404)
        # A `..` stays confined in the member's version, it does not climb to the base.
        self.assertEqual(self.get("/nixos/../casa/current")[0], 404)
        self.assertEqual(self.get("/nixos/../../casa/current")[0], 404)
        self.assertEqual(self.get("/nixos/.git/config")[0], 404)

    def test_prefix_without_slash_redirects(self):
        status, body = self.get("/nixos")
        self.assertEqual(status, 200)
        self.assertIn("NixOS", body)

    def test_instance_alone(self):
        (self.base / "casa" / "releases" / "r1" / group.FILE).unlink()
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn('href="casa/"', body)
        self.assertNotIn("nixos", body)
        self.assertEqual(self.get("/nixos/")[0], 404)


class PageTests(unittest.TestCase):
    """`HOME_PAGES`: from project.py to the home, and from there to the group tile."""

    def declare(self, pages):
        previous = getattr(project, "HOME_PAGES", [])
        self.addCleanup(setattr, project, "HOME_PAGES", previous)
        project.HOME_PAGES = pages

    def test_tile_reads_what_the_home_renders(self):
        self.declare([("Sleep & practice", "dashboard.html")])
        index = build_system_image.render(BUILDERS.parents[1], True)
        self.assertEqual(group._pages(index), (("Sleep & practice", "dashboard.html"),))

    def test_no_pages_no_entries(self):
        self.declare([])
        self.assertNotIn("page-link", build_system_image.render(BUILDERS.parents[1], True))

    def test_page_outside_the_view_refused(self):
        for page in ("https://example.org/a.html", "../a.html", "/a.html", "a/../../b.html"):
            self.declare([("Page", page)])
            with self.subTest(page), self.assertRaises(SystemExit):
                build_system_image.home_pages()

    def test_tile_links_after_the_presentation(self):
        # As prettier wraps a long link; a path leaving the view is dropped.
        links = (
            '<a class="deck-link page-link" href="dash.html"\n  >Dash &amp;\n  more</a\n>'
            '<a class="deck-link page-link" href="javascript:x.html">Bad</a>'
        )
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            publish(base, "nixos", "NixOS", deck=True, members=[])
            index = base / "nixos" / "releases" / "r1" / "index.html"
            index.write_text(index.read_text() + links)
            body = group.home(base, "nixos")
        self.assertIn('<a href="nixos/dash.html">Dash &amp; more</a>', body)
        self.assertLess(body.index("nixos/presentation.html"), body.index("nixos/dash.html"))
        self.assertNotIn("Bad", body)


class CardTests(unittest.TestCase):
    """Title, coordinator, served version, members outside the method and remote."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.servers = []

    def tearDown(self):
        for server in self.servers:
            server.shutdown()
            server.server_close()
        self.tmp.cleanup()

    def remote(self) -> str:
        """Another host that serves its own published view, like danea2."""
        other = self.base / "elsewhere"
        publish(
            other,
            "danea-auto",
            "Danea Auto",
            "#7e22ce",
            deck=True,
            incipit="Automates Easyfatt &amp; more.",
            status={
                "ok": True,
                "served_commit": "c" * 40,
                "requested": "c" * 40,
                "served_date": "2026-11-20T09:00:00+01:00",
            },
        )
        handler = type("H", (serve.PublishedHandler,), {"root": other / "danea-auto"})
        handler.log_message = lambda *args: None
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.servers.append(server)
        return f"http://127.0.0.1:{server.server_address[1]}/"

    def test_full_home(self):
        address = self.remote()
        publish(
            self.base,
            "nixos",
            "NixOS",
            "#a16207",
            members=[
                {"name": "nixos", "description": "Host", "text": "Coordinates the group."},
                {
                    "name": "bi",
                    "description": "BI",
                    "text": "Gathers the sales data.",
                    "repo": "https://github.com/x/bi",
                },
                {"name": "danea-auto", "description": "Automations", "address": address},
                {
                    "name": "gestionale",
                    "description": "Danea Easyfatt",
                    "text": "The management software.",
                    "outside_method": True,
                    "repo": "https://github.com/x/gestionale",
                },
                {"name": "off", "description": "Down", "address": "http://127.0.0.1:9/"},
            ],
            status={"ok": True, "served_commit": "a" * 40, "requested": "a" * 40},
        )
        (self.base / "nixos" / "releases" / "r1" / group.FILE).write_text(
            json.dumps(
                {
                    "language": "it",
                    "title": "TT Artefatti",
                    "introduction": "Elenco degli artefatti del gruppo.",
                    "members": json.loads(
                        (self.base / "nixos" / "releases" / "r1" / group.FILE).read_text()
                    )["members"],
                }
            )
        )
        publish(
            self.base,
            "bi",
            "BI",
            "#0f766e",
            incipit="Incipit of the README of bi.",
            status={
                "ok": True,
                "served_commit": "b" * 40,
                "requested": "d" * 40,
                "served_date": "2026-11-25T10:08:17+01:00",
                "served_marker": {"method_version": "v0.4.0", "method_commit": "e" * 40},
            },
        )
        body = group.home(self.base, "nixos")
        self.assertIn("<title>TT Artefatti</title>", body)
        self.assertIn('<p class="intro">Elenco degli artefatti del gruppo.</p>', body)
        self.assertIn(
            '<a href="bi/">Artefatto</a> · <a href="https://github.com/x/bi">Repository</a>', body
        )
        self.assertIn('<p><a href="https://github.com/x/gestionale">Repository</a></p>', body)
        self.assertIn('<span class="badge">coordinatore del gruppo</span>', body)
        self.assertEqual(body.count("Coordinates the group."), 1)
        self.assertLess(body.index("Coordinates the group."), body.index("Incipit of the README"))
        # The incipit published by the view wins over the declared text.
        self.assertIn("Incipit of the README of bi.", body)
        self.assertNotIn("Gathers the sales data.", body)
        self.assertIn("Automates Easyfatt &amp; more.", body)
        self.assertIn("method <code>v0.4.0</code>", body)
        self.assertIn("commit pubblicato <code>bbbbbbb</code> · 2026-11-25", body)
        self.assertIn("richiesto ddddddd, non ancora pubblicato", body)
        # The remote member: link, deck and status read from its host.
        self.assertIn(f'href="{address}"', body)
        self.assertIn(f'href="{address}presentation.html"', body)
        self.assertIn("--accent: #7e22ce", body)
        self.assertIn("commit pubblicato <code>ccccccc</code> · 2026-11-20", body)
        # The member outside the method: static tile, no link.
        self.assertIn('<li class="member static">', body)
        self.assertIn('Danea Easyfatt <span class="outside">fuori metodo</span>', body)
        self.assertNotIn('href="gestionale/"', body)
        self.assertIn("stato non raggiungibile", body)
        self.assertEqual(group.names(self.base, "nixos"), {"nixos", "bi"})


if __name__ == "__main__":
    unittest.main()
