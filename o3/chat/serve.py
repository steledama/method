"""Coordinator chat: browser access to ACP sessions in group repositories.

    python3 method/../o3/chat/serve.py --instance ~/nixos [--port 8100]

The instance checkout and neighboring checkouts declared in its `## Members`
are offered as repos. The server accepts loopback Host headers only and, for
writes, a matching Origin or none. It listens only on loopback.

Routes: GET /, /repo, /sessions, /sessions/<id>/events?from=N; POST /sessions
and /sessions/<id>/{prompt,permission,mode,cancel,close}. Repo and harness
permissions remain in force; chat has no memory of its own.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import sys
import threading
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(QUI.parent / "view"))

import acp
import group

PORTA = 8100
PAGINA = QUI / "chat.html"
MASSIMO_CORPO = 1 << 20


def repo_del_gruppo(instance: Path) -> dict[str, Path]:
    """Nome → checkout: l'instance e i membri che hanno un checkout accanto."""
    trovati = {instance.name: instance}
    for membro in group.members(instance) or []:
        cartella = instance.parent / membro.name
        if (cartella / ".git").exists():
            trovati[membro.name] = cartella
    return trovati


def loopback(indirizzo: str) -> bool:
    if indirizzo == "localhost":
        return True
    try:
        return ipaddress.ip_address(indirizzo).is_loopback
    except ValueError:
        return False


class Chat(BaseHTTPRequestHandler):
    instance: Path
    sessions: dict[str, acp.Sessione]
    blocco: threading.Lock
    comandi: dict[str, list[str]] | None = None  # i test sostituiscono gli adattatori

    protocol_version = "HTTP/1.1"

    def log_message(self, formato, *args):  # le richieste SSE sarebbero rumore
        pass

    # --- presidi -----------------------------------------------------------------

    def ammessa(self, scrittura: bool) -> bool:
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]")
        if not loopback(host):
            self.rispondi(HTTPStatus.FORBIDDEN, {"error": "Host is not loopback"})
            return False
        origine = self.headers.get("Origin")
        if scrittura and origine is not None:
            atteso = f"http://{self.headers.get('Host')}"
            if origine != atteso:
                self.rispondi(HTTPStatus.FORBIDDEN, {"error": "Origin does not match"})
                return False
        return True

    def corpo(self) -> dict:
        lunghezza = int(self.headers.get("Content-Length") or 0)
        if lunghezza > MASSIMO_CORPO:
            raise ValueError("request body too large")
        grezzo = self.rfile.read(lunghezza)
        try:
            dati = json.loads(grezzo or b"{}")
        except json.JSONDecodeError as error:
            raise ValueError(f"invalid JSON: {error}") from error
        if not isinstance(dati, dict):
            raise ValueError("expected a JSON object")
        return dati

    def rispondi(self, stato: HTTPStatus, dati, kind: str = "application/json; charset=utf-8"):
        corpo = (
            dati
            if isinstance(dati, bytes)
            else json.dumps(dati, ensure_ascii=False).encode("utf-8")
        )
        self.send_response(stato)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    # --- GET --------------------------------------------------------------------

    def do_GET(self):
        if not self.ammessa(scrittura=False):
            return
        parti = urlsplit(self.path)
        path = parti.path
        if path == "/":
            return self.rispondi(HTTPStatus.OK, PAGINA.read_bytes(), "text/html; charset=utf-8")
        if path == "/repo":
            return self.rispondi(
                HTTPStatus.OK,
                {
                    "instance": self.instance.name,
                    "repo": list(repo_del_gruppo(self.instance)),
                    "harness": list(acp.ADATTATORI),
                },
            )
        if path == "/sessions":
            return self.rispondi(
                HTTPStatus.OK,
                [
                    {"id": s.id, "repo": s.repo, "harness": s.harness, "closed": s.closed}
                    for s in self.sessions.values()
                ],
            )
        pezzi = path.strip("/").split("/")
        if len(pezzi) == 3 and pezzi[0] == "sessions" and pezzi[2] == "events":
            sessione = self.sessions.get(pezzi[1])
            if sessione is None:
                return self.rispondi(HTTPStatus.NOT_FOUND, {"error": "unknown session"})
            da = int((parse_qs(parti.query).get("from") or ["0"])[0])
            return self.flusso(sessione, da)
        self.rispondi(HTTPStatus.NOT_FOUND, {"error": "unknown route"})

    def flusso(self, sessione: acp.Sessione, da: int):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        try:
            while True:
                nuovi = sessione.attendi(da, timeout=15)
                if not nuovi:
                    if sessione.closed:
                        return
                    self.wfile.write(b": viva\n\n")
                for evento in nuovi:
                    dati = json.dumps(evento, ensure_ascii=False)
                    self.wfile.write(f"id: {evento['n']}\ndata: {dati}\n\n".encode())
                    da = evento["n"] + 1
                self.wfile.flush()
                if sessione.closed and da >= len(sessione.events):
                    return
        except (BrokenPipeError, ConnectionResetError):
            return

    # --- POST -------------------------------------------------------------------

    def do_POST(self):
        # Il corpo si legge prima di ogni rifiuto: lasciato nel socket, sarebbe
        # letto come la richiesta seguente della stessa connessione.
        try:
            dati = self.corpo()
        except ValueError as error:
            self.close_connection = True
            return self.rispondi(HTTPStatus.BAD_REQUEST, {"error": str(error)})
        if not self.ammessa(scrittura=True):
            return
        pezzi = urlsplit(self.path).path.strip("/").split("/")
        if pezzi == ["sessions"]:
            return self.nuova(dati)
        if len(pezzi) != 3 or pezzi[0] != "sessions":
            return self.rispondi(HTTPStatus.NOT_FOUND, {"error": "unknown route"})
        sessione = self.sessions.get(pezzi[1])
        if sessione is None:
            return self.rispondi(HTTPStatus.NOT_FOUND, {"error": "unknown session"})
        if sessione.closed and pezzi[2] != "close":
            return self.rispondi(HTTPStatus.CONFLICT, {"error": "session closed"})
        try:
            match pezzi[2]:
                case "prompt":
                    text = str(dati.get("text", "")).strip()
                    if not text:
                        return self.rispondi(HTTPStatus.BAD_REQUEST, {"error": "empty prompt"})
                    sessione.prompt(text)
                case "permission":
                    opzione = dati.get("optionId")
                    sessione.rispondi(
                        str(dati.get("id")), None if opzione is None else str(opzione)
                    )
                case "mode":
                    sessione.mode(str(dati.get("mode")))
                case "cancel":
                    sessione.cancel()
                case "close":
                    sessione.close()
                case _:
                    return self.rispondi(HTTPStatus.NOT_FOUND, {"error": "unknown action"})
        except acp.Occupata:
            return self.rispondi(HTTPStatus.CONFLICT, {"error": "a turn is already in progress"})
        except KeyError:
            return self.rispondi(
                HTTPStatus.NOT_FOUND, {"error": "permission unknown or already closed"}
            )
        except ValueError:
            return self.rispondi(HTTPStatus.BAD_REQUEST, {"error": "option not offered"})
        except (RuntimeError, TimeoutError, OSError) as error:
            return self.rispondi(HTTPStatus.BAD_GATEWAY, {"error": str(error)})
        self.rispondi(HTTPStatus.OK, {"ok": True})

    def nuova(self, dati: dict):
        repo, harness = str(dati.get("repo", "")), str(dati.get("harness", ""))
        cartelle = repo_del_gruppo(self.instance)
        if repo not in cartelle:
            return self.rispondi(HTTPStatus.BAD_REQUEST, {"error": f"«{repo}» is not a group repo"})
        if harness not in acp.ADATTATORI:
            return self.rispondi(HTTPStatus.BAD_REQUEST, {"error": f"harness «{harness}» unknown"})
        comando = (self.comandi or {}).get(harness)
        try:
            sessione = acp.Sessione(repo, cartelle[repo], harness, comando)
        except OSError as error:
            return self.rispondi(
                HTTPStatus.BAD_GATEWAY, {"error": f"adapter failed to start: {error}"}
            )
        with self.blocco:
            self.sessions[sessione.id] = sessione
        try:
            sessione.apri()
        except (RuntimeError, TimeoutError, OSError) as error:
            sessione.close()
            return self.rispondi(HTTPStatus.BAD_GATEWAY, {"error": str(error), "id": sessione.id})
        self.rispondi(HTTPStatus.OK, {"id": sessione.id})


def main() -> None:
    parser = argparse.ArgumentParser(description="Coordinator chat, loopback only")
    parser.add_argument(
        "--instance", type=Path, required=True, help="checkout of the group's instance"
    )
    parser.add_argument("--port", type=int, default=PORTA, help=f"TCP port (default {PORTA})")
    parser.add_argument("--bind", default="127.0.0.1", help="loopback address (default 127.0.0.1)")
    args = parser.parse_args()
    if not loopback(args.bind):
        parser.error("chat listens only on loopback until authentication is available")
    instance = args.instance.expanduser().resolve()
    if group.members(instance) is None:
        parser.error(f"{instance}: world.md without «## Members», not a group instance")
    gestore = type(
        "Gestore", (Chat,), {"instance": instance, "sessions": {}, "blocco": threading.Lock()}
    )
    with ThreadingHTTPServer((args.bind, args.port), gestore) as server:
        server.daemon_threads = True
        print(
            f"Group chat: {instance.name}: http://{args.bind}:{args.port}/ — Ctrl-C to close",
            flush=True,
        )
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            for sessione in list(gestore.sessions.values()):
                sessione.close()
            print("\nClosed.")


if __name__ == "__main__":
    main()
