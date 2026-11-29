"""Guardiano quantitativo delle skill: misure e controlli deterministici, nessun giudizio.

Il criterio vive nei nodi `skill`, `skill-composition` e `agent-as-user`; qui
si producono evidenze. Le skill si leggono da `.claude/skills/*/SKILL.md` (i
wrapper di altri harness rinviano lì); i permessi da `.claude/settings.json`
(sessione). Comandi e divieti si censiscono anche in `CLAUDE.md` e `AGENTS.md`. Il canone si trova dal symlink
`method/` dell'adottante; in `method` il canone è il repo stesso.

L'estrazione dei comandi è euristica: legge gli span di codice con almeno un
argomento e le righe dei blocchi di codice il cui primo token è un eseguibile.
I candidati vanno classificati, non corretti alla cieca.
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
SETTINGS = Path(".claude/settings.json")
ISTRUZIONI = (Path("CLAUDE.md"), Path("AGENTS.md"))
GATE = Path("o3/commit_gate.py")
GIORNI = 30

SPAN = re.compile(r"`([^`\n]+)`")
FENCE = re.compile(r"^```")
# La pipe va fra spazi: `prima|dopo` attaccato è l'alternativa di una forma
# d'uso, come `[--giro]` è l'opzione facoltativa; entrambe fanno un modello.
SEPARATORI = re.compile(r"\s*(?:&&|\|\||;)\s*|\s+\|\s+")
SEGNAPOSTO = re.compile(r"<[^>]+>|…|\.\.\.|\[-[^\]]*\]|(?<=\w)\|(?=\w)")
VARIABILE = re.compile(r"\$\{?\w+")
# Un gesto retto da una negazione annuncia un vincolo, non lo esegue: «senza `X`»,
# «non usare `X`», oppure «`X` … le fa negare». Le forme sono in italiano e in
# inglese: il canone è inglese, gli adottanti scrivono le skill nella loro lingua.
_VERBI_NEGATI = r"(?:use|run|launch|execute|call|invoke)"
ANNUNCIO_PRIMA = re.compile(
    r"(?<!\w)(né|senza|niente|mai|non usare|non usarl[oa]|non lanciare|non eseguire|non si concede"
    rf"|without|never(?:\s+{_VERBI_NEGATI})?|nor|no|do(?:\s+not|n't)(?:\s+{_VERBI_NEGATI})?)"
    r"\s+(?:(?:un|uno|una|il|lo|la|l'|i|gli|le|a|an|the)\s+)?$",
    re.IGNORECASE,
)
ANNUNCIO_DOPO = re.compile(
    r"^[^.;:]{0,40}\b(negat\w*|negar\w*|vietat\w*|denied|forbidden|prohibited|not allowed)",
    re.IGNORECASE,
)
COMPONE = re.compile(r"^\s+composes:\s*(.+)$")
CARTELLO = re.compile(
    r"\b(non usare|non usarl[oa]|non è concess[oa]|non sono concessi|è negat[oa]|sono negati"
    r"|vietat[oa]|mai usare|non lanciare|non eseguire"
    rf"|do(?:\s+not|n't)\s+(?:{_VERBI_NEGATI}\b|(?=`))|never\s+{_VERBI_NEGATI}\b"
    r"|(?:is|are)\s+(?:denied|not\s+(?:allowed|granted))|forbidden|prohibited)",
    re.IGNORECASE,
)
VERBO_CHIAMATA = re.compile(
    r"\b(esegui|eseguire|eseguendo|invoca|invocare|invocando|chiama|chiamare|chiamando"
    r"|lancia|lanciare|lanciando|avvia|avviare|avviando|segui|seguire|seguendo"
    r"|usa|usare|usando|passa a|passare a|delega a|delegare a"
    r"|runs?|running|invokes?|invoking|calls?|calling|launch(?:es)?|launching"
    r"|starts?|starting|follows?|following|uses?|using"
    r"|(?:hands?|handing) off to|delegates? to|delegating to|pass(?:es)? to|passing to)\b",
    re.IGNORECASE,
)
RIMANDO = re.compile(r"(?<![\w.])(?:\.\./)*(?:kb|o3|method)/[\w./-]+")
ESEMPIO_PROSSIMO = re.compile(r"^Next: (.+)$")
MOTIVO_CONFERMA = re.compile(
    r"(?:reason|review\w*|motivo|riesam\w*)[^.;]{0,60}(?:confirm|conferm)"
    r"|(?:confirm|conferm)\w*[^.;]{0,60}(?:reason|review|motivo|riesam)",
    re.IGNORECASE,
)
FUORI_DAL_TRAILER = re.compile(
    r"(?:non|mai) (?:nel trailer|fra le parentesi)|il trailer resta|va nel corpo"
    r"|(?:not|never) in the (?:trailer|parentheses)|goes in the body",
    re.IGNORECASE,
)
CAPOVERSO = re.compile(r"^\s*(?:[-*]|\d+\.)\s")
ESEGUIBILI_SHELL = {"git", "python3", "jq", "sed", "grep", "rg", "ls", "cat", "head", "tail"}


@dataclass
class Skill:
    nome: str
    path: Path
    righe: list[str]
    rami: list[tuple[str, list[str]]] = field(default_factory=list)
    compone: list[str] | None = None

    @property
    def accanto(self) -> int:
        return sum(len(righe) for _, righe in self.rami)

    def testi(self) -> list[tuple[str, list[str]]]:
        """SKILL.md col nome della skill, poi i file accanto come `skill/file`."""
        return [(self.nome, self.righe), *self.rami]


def composizione(righe: list[str]) -> list[str] | None:
    """Le skill dichiarate in `metadata: composes:` del frontmatter, o None."""
    if not righe or righe[0] != "---":
        return None
    in_metadata = False
    for riga in righe[1:]:
        if riga == "---":
            break
        if not riga.startswith((" ", "\t")):
            in_metadata = riga.startswith("metadata:")
        elif in_metadata and (match := COMPONE.match(riga)):
            return match.group(1).replace(",", " ").split()
    return None


def leggi_skill(root: Path) -> list[Skill]:
    trovate = []
    for path in sorted((root / SKILLS).glob("*/SKILL.md")):
        righe = path.read_text(encoding="utf-8").splitlines()
        # I rami portano procedura come SKILL.md: comandi, divieti e trailer si
        # controllano anche lì, o estrarre un ramo nasconderebbe i suoi gesti.
        rami = [
            (
                f"{path.parent.name}/{altro.relative_to(path.parent).as_posix()}",
                altro.read_text(encoding="utf-8", errors="replace").splitlines(),
            )
            for altro in sorted(path.parent.rglob("*"))
            if altro.is_file() and altro != path and altro.suffix in {".md", ".txt"}
        ]
        skill = Skill(path.parent.name, path, righe, rami)
        skill.compone = composizione(righe)
        trovate.append(skill)
    return trovate


def eseguibile(token: str) -> bool:
    if token in ESEGUIBILI_SHELL or token.startswith(("o3/", "./")):
        return True
    return bool(re.fullmatch(r"[a-z][\w.+-]*", token)) and shutil.which(token) is not None


def comandi(righe: list[str]) -> list[tuple[int, str]]:
    """(riga, comando) dagli span con argomenti e dalle righe dei blocchi di codice."""
    trovati: list[tuple[int, str]] = []
    in_blocco = False
    for numero, riga in enumerate(righe, 1):
        if FENCE.match(riga.strip()):
            in_blocco = not in_blocco
            continue
        candidati = [riga.strip()] if in_blocco else SPAN.findall(riga)
        for testo in candidati:
            if not testo or (not in_blocco and " " not in testo):
                continue
            primo = testo.split()[0]
            if eseguibile(primo):
                trovati.append((numero, testo))
    return trovati


def negati_in(path: Path) -> list[str]:
    """I deny `Bash(…)` dei permessi di sessione."""
    if not path.exists():
        return []
    dati = json.loads(path.read_text(encoding="utf-8")).get("permissions", {})
    return [v[5:-1] for v in dati.get("deny", []) if v.startswith("Bash(") and v.endswith(")")]


def corrisponde(comando: str, schema: str) -> bool:
    schema = schema.replace(":*", " *")
    if fnmatch.fnmatchcase(comando, schema):
        return True
    return schema.endswith(" *") and comando == schema[:-2]


def parti(comando: str) -> list[str]:
    testo = SEGNAPOSTO.sub("X", comando)
    pezzi = [p.strip() for p in SEPARATORI.split(testo) if p.strip()]
    # Uno script di o3/ scritto senza interprete si lancia come lo concedono i permessi.
    return [f"python3 {p}" if re.match(r"o3/\S+\.py\b", p) else p for p in pezzi]


def negato(comando: str, deny: list[str]) -> bool:
    return any(corrisponde(p, s) for p in parti(comando) for s in deny)


def tipo(comando: str, riga: str) -> str:
    """annuncio di un vincolo, modello con segnaposti, oppure comando."""
    prima_del_gesto = riga.split(f"`{comando}`")[0] if f"`{comando}`" in riga else ""
    dopo_il_gesto = riga.split(f"`{comando}`", 1)[-1] if f"`{comando}`" in riga else ""
    if ANNUNCIO_PRIMA.search(prima_del_gesto) or ANNUNCIO_DOPO.search(dopo_il_gesto):
        return "annuncio"
    if SEGNAPOSTO.search(comando) or VARIABILE.search(comando):
        return "modello"
    return "comando"


def chiamate(skill: Skill, nomi: set[str]) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """(dove, skill nominata), divise fra chiamate con un verbo e menzioni senza.

    `riga N` in SKILL.md, `skill/file:N` in un ramo. Il verbo si cerca nella riga
    e nella precedente: un capoverso va a capo prima del nome. Una menzione senza
    verbo può descrivere il contratto («lo chiude `/commit`») o essere un rinvio
    imperativo («— `/exec plan`»): resta un candidato da classificare.
    """
    con_verbo, senza = [], []
    for etichetta, righe in skill.testi():
        for numero, riga in enumerate(righe, 1):
            prima = righe[numero - 2] if numero > 1 else ""
            dove = f"riga {numero}" if etichetta == skill.nome else f"{etichetta}:{numero}"
            for nome in nomi - {skill.nome}:
                match = re.search(rf"`/{re.escape(nome)}\b", riga)
                if not match or ANNUNCIO_PRIMA.search(riga[: match.start()]):
                    continue
                verbo = VERBO_CHIAMATA.search(riga[: match.start()]) or (
                    numero > 1 and VERBO_CHIAMATA.search(prima.split(".")[-1])
                )
                (con_verbo if verbo else senza).append((dove, nome))
    return con_verbo, senza


def superfici(root: Path, skills: list[Skill]) -> list[tuple[str, list[str]]]:
    """Skill, rami e istruzioni della sessione."""
    fonti = [(e, r) for skill in skills for e, r in skill.testi()]
    for path in ISTRUZIONI:
        if (root / path).exists() and not (root / path).is_symlink():
            fonti.append((path.as_posix(), (root / path).read_text(encoding="utf-8").splitlines()))
    return fonti


def storia(root: Path, path: Path) -> tuple[int | None, int | None]:
    """Righe alla nascita e GIORNI fa, dalla storia git del file."""
    rel = str(path.relative_to(root))

    def git(*args: str) -> str:
        esito = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
        )
        return esito.stdout.strip() if esito.returncode == 0 else ""

    def righe_a(sha: str) -> int | None:
        testo = git("show", f"{sha}:{rel}") if sha else ""
        return len(testo.splitlines()) if testo else None

    nascita = git("log", "--diff-filter=A", "--format=%H", "--follow", "--", rel).splitlines()
    prima = git("log", "-1", f"--before={GIORNI}.days", "--format=%H", "--", rel)
    return righe_a(nascita[-1] if nascita else ""), righe_a(prima)


def canone_di(root: Path) -> Path | None:
    link = root / "method"
    if link.is_symlink() or link.is_dir():
        canone = link.resolve().parent
        if canone != root.resolve() and (canone / SKILLS).is_dir():
            return canone
    return None


def divergenza(skill: Skill, canone: Path | None) -> tuple[int, int] | None:
    if canone is None:
        return None
    originale = canone / SKILLS / skill.nome / "SKILL.md"
    if not originale.exists():
        return None
    diff = difflib.ndiff(originale.read_text(encoding="utf-8").splitlines(), skill.righe)
    aggiunte = rimosse = 0
    for riga in diff:
        aggiunte += riga.startswith("+ ")
        rimosse += riga.startswith("- ")
    return aggiunte, rimosse


def gate_prossimo(root: Path, canone: Path | None) -> re.Pattern[str] | None:
    path = (canone or root) / GATE
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location("commit_gate", path)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo.NEXT


def esempi_prossimo(righe: list[str]) -> list[tuple[int, str]]:
    """Esempi di trailer `Prossimo:` nei blocchi di codice e negli span."""
    trovati, blocco = [], False
    for numero, riga in enumerate(righe, 1):
        if FENCE.match(riga.strip()):
            blocco = not blocco
            continue
        candidati = [riga.strip()] if blocco else SPAN.findall(riga)
        for testo in candidati:
            if m := ESEMPIO_PROSSIMO.match(testo.strip()):
                trovati.append((numero, m.group(1)))
    return trovati


def prosa_prossimo(righe: list[str]) -> list[int]:
    """Capoversi in prosa che legano il motivo di una conferma al trailer
    senza dirlo fuori: invitano `(confermato: <motivo>)`, che il gate
    rifiuta, e un esempio in codice non li cattura."""
    trovati, blocco, inizio, testo = [], False, 0, ""

    def chiudi() -> None:
        if (
            "trailer" in testo
            and MOTIVO_CONFERMA.search(testo)
            and not FUORI_DAL_TRAILER.search(testo)
        ):
            trovati.append(inizio)

    for numero, riga in enumerate(righe, 1):
        if FENCE.match(riga.strip()):
            blocco = not blocco
        if blocco or FENCE.match(riga.strip()) or not riga.strip() or CAPOVERSO.match(riga):
            chiudi()
            inizio, testo = numero, ""
            if blocco or FENCE.match(riga.strip()) or not riga.strip():
                continue
        if not testo:
            inizio = numero
        testo += " " + riga.strip()
    chiudi()
    return trovati


def audit(root: Path) -> str:
    skills = leggi_skill(root)
    nomi = {s.nome for s in skills}
    deny_s = negati_in(root / SETTINGS)
    canone = canone_di(root)
    out = [f"## Skill di {root.resolve().name}", ""]

    out += ["### Dimensioni e rimandi", ""]
    for s in sorted(skills, key=lambda s: -len(s.righe)):
        piene = [r for r in s.righe if r.strip()]
        rimandi = sum(1 for r in piene if RIMANDO.search(r))
        nascita, prima = storia(root, s.path)
        parti_riga = [f"- {s.nome}: {len(s.righe)} righe"]
        if s.accanto:
            parti_riga.append(f"{s.accanto} nei file accanto")
        parti_riga.append(f"rimandi a kb/ o3/ method/ in {rimandi}/{len(piene)} righe piene")
        if nascita is not None:
            parti_riga.append(f"alla nascita {nascita}")
        if prima is not None:
            parti_riga.append(f"{GIORNI} giorni fa {prima}")
        if (diff := divergenza(s, canone)) is not None:
            parti_riga.append(f"rispetto al canone +{diff[0]} −{diff[1]}")
        out.append("; ".join(parti_riga))
    out.append("")

    out += ["### Comandi contro i permessi", ""]
    sezioni: dict[str, list[str]] = {"comando": [], "modello": [], "annuncio": []}
    fonti = superfici(root, skills)
    for etichetta, righe in fonti:
        for numero, comando in comandi(righe):
            vietato_s = negato(comando, deny_s)
            classe = tipo(comando, righe[numero - 1])
            voce = f"- {etichetta}:{numero} `{comando}`"
            if classe == "annuncio":
                if vietato_s:
                    continue
                stato = "nessun deny in sessione"
                sezioni["annuncio"].append(f"{voce} — {stato}: annuncio senza vincolo dietro?")
                continue
            note = ["negato in sessione"] * vietato_s
            if note:
                sezioni[classe].append(f"{voce} — {', '.join(note)}")
    out += sezioni["comando"] or ["- nessun comando scritto fuori dai permessi del suo contesto"]
    out += ["", "### Modelli", ""]
    out.append("Comandi con segnaposti o variabili: spesso testo descrittivo, a volte eseguiti.")
    out.append("")
    out += sezioni["modello"] or ["- nessuno fuori dai permessi"]
    out += ["", "### Vincoli annunciati", ""]
    out.append("Gesti nominati in contesto negativo: coerenti se il vincolo c'è, e non elencati.")
    out.append("")
    out += sezioni["annuncio"] or ["- tutti con il vincolo dietro"]
    out.append("")

    out += ["### Divieti scritti", ""]
    trovati = 0
    for etichetta, righe in fonti:
        for numero, riga in enumerate(righe, 1):
            if not CARTELLO.search(riga):
                continue
            spans = SPAN.findall(riga)
            if not spans:
                continue

            def retto(regole: list[str], spans: list[str] = spans) -> bool:
                return any(
                    negato(t, regole) if eseguibile(t.split()[0]) else any(t in d for d in regole)
                    for t in spans
                    if t.split()
                )

            if retto(deny_s):
                stato = "con deny"
            else:
                stato = "deny non trovato nella stessa grafia: vincolo altrove o lacuna"
            trovati += 1
            out.append(f"- {etichetta}:{numero} — {stato}: {riga.strip()[:140]}")
    if not trovati:
        out.append("- nessuno")
    out.append("")

    out += ["### Esempi di trailer contro il gate", ""]
    prossimo = gate_prossimo(root, canone)
    if prossimo is None:
        out.append(f"- `{GATE}` non trovato nel canone: esempi non controllati")
    else:
        fuori = [
            f"- {nome}:{numero} `Next: {valore}` — il gate lo rifiuta"
            for nome, righe in fonti
            for numero, valore in esempi_prossimo(righe)
            if not prossimo.match(valore)
        ]
        out += fuori or ["- tutti gli esempi di `Next:` passano il gate"]
    prosa = [
        f"- {nome}:{numero} — lega il motivo della conferma al trailer: "
        "il riesame va nel corpo e nel resoconto"
        for nome, righe in fonti
        for numero in prosa_prossimo(righe)
    ]
    out += prosa
    out.append("")

    out += ["### Composizione", ""]
    for s in skills:
        if s.compone is not None:
            out.append(f"- {s.nome} composes: {', '.join(s.compone)}")
    trovati = 0
    menzioni = []
    for s in skills:
        lista, senza = chiamate(s, nomi)
        if s.compone is not None:
            lista = [(n, nome) for n, nome in lista if nome not in s.compone]
            senza = [(n, nome) for n, nome in senza if nome not in s.compone]
            motivo = "composta che chiama skill non dichiarate"
        else:
            motivo = "base che chiama altre skill"
        if lista:
            trovati += 1
            dove = ", ".join(f"{nome} ({luogo})" for luogo, nome in lista)
            out.append(f"- {s.nome}: {motivo} → {dove}")
        if senza:
            menzioni.append(
                f"- {s.nome}: " + ", ".join(f"{nome} ({luogo})" for luogo, nome in senza)
            )
    if not any(s.compone is not None for s in skills) and not trovati:
        out.append("- nessuna composta dichiarata, nessuna chiamata fra skill")
    elif not trovati:
        out.append("- nessuna chiamata con verbo fuori dalle composizioni dichiarate")
    if menzioni:
        out += [
            "",
            "Menzioni senza verbo di chiamata: contratto descritto o rinvio da restituire come handoff.",
            "",
        ]
        out += menzioni
    out.append("")
    out.append(
        "Limiti: comandi, divieti e chiamate sono candidati estratti dal testo; "
        "la classificazione (vincolo o lacuna, base o composta) resta un giudizio. "
        "Sintassi che somiglia a un segnaposto senza esserlo, come `.#user@host` dei "
        "flake nix, resta fra i comandi."
    )
    return "\n".join(out)


def classifica(root: Path) -> str:
    """Righe di SKILL.md in method e negli adottanti di `world.md`, in ordine."""
    spec = importlib.util.spec_from_file_location("adottanti", root / "o3" / "adopters.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    repo = {"method": root, **modulo.adottanti(root / "world.md")}
    voci = []
    for nome, checkout in repo.items():
        for s in leggi_skill(checkout):
            voci.append((len(s.righe), nome, s.nome))
    righe = [f"- {nome} {skill} {n}" for n, nome, skill in sorted(voci, reverse=True)]
    return "\n".join(["## Classifica delle skill", "", *righe])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="comando", required=True)
    p_audit = sub.add_parser("audit", help="misure e controlli sulle skill del repo")
    p_audit.add_argument("--root", type=Path, default=Path("."))
    p_class = sub.add_parser("rank", help="lines of the skills in method and in the adopters")
    p_class.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args(argv)
    print(audit(args.root) if args.comando == "audit" else classifica(args.root))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
