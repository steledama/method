"""Il nucleo dell'audit KB lanciato dal canone su un altro repo.

Il repo di prova non copia `kb_tools.py`: dichiara un profilo
(`o3/kb_tools.toml`) e i controlli di dominio (`o3/kb_domain.py`).
"""

import json
import re
import runpy
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "o3" / "kb_tools.py"

CORE = runpy.run_path(str(TOOL))

NODE = "---\nstatus: mature\nmondo: {mondo}\n---\n\n# {name}\n\nConnections:\n\n- [{other}]({other}.md)\n"

DOMAIN = '''
def facts(root, core):
    """Un controllo che è codice: usa il nucleo col profilo applicato."""
    return {"nodi": len(core.doc_files(root)), "catalogo": core.CATALOG_NAME}


def inventory(root, core):
    return {"dominio": True}


def audit(root, core):
    return {"fatti": ["modulo senza nodo: rete"]}


COMMANDS = {"facts": facts, "inventory": inventory}
'''


def run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), "--root", str(root), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


class MarkdownLinksTest(unittest.TestCase):
    def test_esempi_fenced_e_blocco_non_chiuso(self):
        text = """[Prima](prima.md)
````markdown
[Esempio](esempio.md)
```
[Ancora nel blocco](interno.md)
~~~~
````
   ~~~ markdown
[Altro esempio](altro.md)
   ~~~~
[Dopo](dopo.md)
```
[Blocco non chiuso](incompleto.md)
"""
        self.assertEqual(CORE["markdown_links"](text), ["prima.md", "dopo.md"])

    def test_chiusura_con_testo_non_chiude(self):
        text = "~~~\n[Uno](uno.md)\n~~~ testo\n[Due](due.md)\n~~~\n[Reale](reale.md)"
        self.assertEqual(CORE["markdown_links"](text), ["reale.md"])

    def test_backtick_nella_info_non_apre_un_blocco(self):
        text = "``` info ` non valida\n[Reale](reale.md)"
        self.assertEqual(CORE["markdown_links"](text), ["reale.md"])


class KbToolsRootTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "kb").mkdir()
        (self.root / "o3").mkdir()
        for name, other, mondo in (("alfa", "beta", "casa"), ("beta", "alfa", "lavoro")):
            (self.root / "kb" / f"{name}.md").write_text(
                NODE.format(name=name, other=other, mondo=mondo), encoding="utf-8"
            )
        (self.root / "kb" / "indice.md").write_text(
            "# Indice\n\n- [alfa](alfa.md)\n- [beta](beta.md)\n", encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def profile(self, text: str) -> None:
        (self.root / "o3" / "kb_tools.toml").write_text(text, encoding="utf-8")

    def audit(self) -> dict:
        result = run(self.root, "audit", "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_audit_distingue_esempi_da_link_veri(self):
        self.profile('catalog = "kb/indice.md"\n')
        (self.root / "CLAUDE.md").write_text(
            "```markdown\n[Esempio](esempio.md)\n```\n[Rotto](mancante.md)\n"
        )
        node = self.root / "kb" / "alfa.md"
        node.write_text(node.read_text() + "\n~~~\n[Falso](falso.md)\n~~~\n")
        data = self.audit()
        self.assertEqual(data["non_node_broken_links"], ["CLAUDE.md -> mancante.md"])
        self.assertEqual(data["broken_links"], [])
        self.assertEqual(data["total_links"], 2)

    def test_gate_detects_the_audit_report_for_a_real_broken_link(self):
        self.profile('catalog = "kb/indice.md"\n')
        (self.root / "CLAUDE.md").write_text("[Broken](missing.md)\n", encoding="utf-8")
        report = run(self.root, "audit")
        self.assertEqual(report.returncode, 0, report.stderr)
        config = tomllib.loads((TOOL.parent / "commit_gate.toml").read_text())
        patterns = [check["fails_if"] for check in config["check"] if "fails_if" in check]
        self.assertTrue(patterns)
        for pattern in patterns:
            self.assertRegex(report.stdout, re.compile(pattern, re.MULTILINE))
            self.assertIsNone(re.search(pattern, "- 0 structural problems", re.MULTILINE))

    def test_terms_ignore_configured_footer_and_use_english_keys(self):
        self.profile('catalog = "kb/indice.md"\nconnections = "Links"\n')
        for name in ("alfa", "beta", "gamma"):
            (self.root / "kb" / f"{name}.md").write_text(
                f"# {name}\n\norchard orchard\n\nLinks:\n\nfooterword footerword\n"
            )
        result = run(self.root, "terms")
        self.assertEqual(result.returncode, 0, result.stderr)
        terms = json.loads(result.stdout)
        self.assertIn({"term": "orchard", "files": 3, "occurrences": 6}, terms)
        self.assertNotIn("footerword", [item["term"] for item in terms])

    def test_terms_skip_english_and_italian_function_words_and_plurals(self):
        self.profile('catalog = "kb/indice.md"\n')
        (self.root / "kb" / "orchard.md").write_text("# orchard\n\nx\n")
        for name in ("alfa", "beta", "gamma"):
            (self.root / "kb" / f"{name}.md").write_text(
                f"# {name}\n\n" + "without because orchards questo grafting\n" * 2
            )
        result = run(self.root, "terms")
        self.assertEqual(result.returncode, 0, result.stderr)
        terms = [item["term"] for item in json.loads(result.stdout)]
        self.assertIn("grafting", terms)
        for word in ("without", "because", "orchards", "questo"):
            self.assertNotIn(word, terms)

    def test_json_interfaces_use_english_connection_and_node_fields(self):
        self.profile('catalog = "kb/indice.md"\n')
        audit = self.audit()
        self.assertIn("connections_count", audit)
        self.assertNotIn("connessioni_count", audit)
        migration = json.loads(run(self.root, "migration").stdout)
        self.assertIn("connections", migration)
        self.assertNotIn("connessioni", migration)
        backlinks = json.loads(run(self.root, "backlinks", "alfa.md").stdout)
        self.assertEqual(backlinks["node"], "kb/alfa.md")
        self.assertNotIn("nodo", backlinks)

    def test_catalogo_e_cluster_ignorano_blocchi_di_esempio(self):
        self.profile('catalog = "kb/indice.md"\n')
        (self.root / "kb" / "indice.md").write_text(
            "# Catalogo\n## Veri\n- [Alfa](alfa.md)\n- [Beta](beta.md)\n"
            "```markdown\n## Finti\n- [Falso](inesistente.md)\n- [Alfa](alfa.md)\n```\n"
        )
        data = self.audit()
        self.assertEqual(data["catalog_links"], 2)
        self.assertEqual(data["catalog_broken"], [])
        self.assertEqual(data["clusters_total"], 1)
        self.assertEqual(list(data["cluster_out_counts"]), ["Veri"])

    def test_verifica_il_repo_indicato_non_il_canone(self) -> None:
        self.assertEqual(self.audit()["total_nodes"], 3)

    def test_il_profilo_dichiara_catalogo_e_facet(self) -> None:
        self.profile(
            'catalog = "kb/indice.md"\n\n[facets.mondo]\nvalues = ["casa"]\nrequired = true\n'
        )
        data = self.audit()
        self.assertEqual(data["total_nodes"], 2)
        self.assertEqual(data["catalog_missing_nodes"], [])
        self.assertTrue(any("beta" in item for item in data["facet_violations"]))

    def test_chiavi_strutturali_nella_lingua_del_repo(self) -> None:
        self.profile(
            'catalog = "kb/indice.md"\nconnections = "Connections"\n\n'
            '[maturity]\nkey = "status"\nvalues = ["accepted", "superseded"]\n'
        )
        for name, other, status in (("alfa", "beta", "accepted"), ("beta", "alfa", "rejected")):
            (self.root / "kb" / f"{name}.md").write_text(
                f"---\nstatus: {status}\n---\n\n# {name}\n\nConnections:\n\n- [{other}]({other}.md)\n",
                encoding="utf-8",
            )
        data = self.audit()
        self.assertEqual(data["frontmatter_count"], 2)
        self.assertEqual(data["connections_count"], 2)
        self.assertEqual(data["total_links"], 2)
        self.assertEqual(
            data["facet_violations"],
            ["kb/beta.md: `status: rejected` fuori dominio ['accepted', 'superseded']"],
        )

    def test_inline_ammesso_se_anche_nel_footer(self) -> None:
        self.profile('catalog = "kb/indice.md"\n')
        alfa = self.root / "kb" / "alfa.md"
        alfa.write_text(alfa.read_text().replace("# alfa\n", "# alfa\n\nVedi [beta](beta.md).\n"))
        data = self.audit()
        self.assertEqual(data["body_inline_links"], ["kb/alfa.md"])
        self.assertEqual(data["inline_outside_footer"], [])
        beta = self.root / "kb" / "beta.md"
        beta.write_text(
            beta.read_text().replace(
                "# beta\n", "# beta\n\n[Indice](indice.md) e [beta](beta.md).\n"
            )
        )
        self.assertEqual(self.audit()["inline_outside_footer"], ["kb/beta.md -> beta.md"])

    def test_maturita_fuori_dominio_col_default(self) -> None:
        self.profile('catalog = "kb/indice.md"\n')
        node = self.root / "kb" / "alfa.md"
        node.write_text(node.read_text().replace("status: mature", "status: finished"))
        self.assertTrue(
            any("status: finished" in item for item in self.audit()["facet_violations"])
        )

    def test_chiave_sconosciuta_nel_profilo_ferma(self) -> None:
        self.profile('catalogo = "kb/indice.md"\n')
        result = run(self.root, "audit")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("catalogo", result.stderr)

    def test_il_dominio_aggiunge_comandi_e_sostituisce_inventory(self) -> None:
        self.profile('catalog = "kb/indice.md"\n')
        (self.root / "o3" / "kb_domain.py").write_text(DOMAIN, encoding="utf-8")
        facts = json.loads(run(self.root, "facts").stdout)
        self.assertEqual(facts, {"nodi": 2, "catalogo": "kb/indice.md"})
        self.assertEqual(json.loads(run(self.root, "inventory").stdout), {"dominio": True})
        self.assertIn("code_files_total", json.loads(run(self.root, "coverage").stdout))

    def test_i_controlli_di_dominio_entrano_nell_audit(self) -> None:
        (self.root / "o3" / "kb_domain.py").write_text(DOMAIN, encoding="utf-8")
        self.assertEqual(self.audit()["domain"], {"fatti": ["modulo senza nodo: rete"]})
        self.assertIn("[FATTI] modulo senza nodo: rete", run(self.root, "audit").stdout)

    def test_il_dominio_non_sostituisce_i_comandi_base(self) -> None:
        (self.root / "o3" / "kb_domain.py").write_text(
            "COMMANDS = {'audit': lambda root, core: {}}\n", encoding="utf-8"
        )
        result = run(self.root, "audit")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("audit", result.stderr)


if __name__ == "__main__":
    unittest.main()
