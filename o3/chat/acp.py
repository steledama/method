"""ACP session for chat: adapter, events and permission requests.

Launch an ACP adapter in a repository, open a session and emit ordered events
for the page. The client declares no file or terminal capabilities: the agent
uses its own tools and permissions. Permission requests wait for the custodian;
there is no automatic response.

Each event has a sequence number `n`: `opened` carries `modes` and `mode`;
`user` carries `text`; `update` carries the ACP session update; `permission`
and `permission-closed` track a request; `turn-finished` carries `stopReason`
or `error`; `closed` carries `reason`. Standard library only.
"""

from __future__ import annotations

import contextlib
import json
import os
import shlex
import subprocess
import threading
import time
import uuid
from pathlib import Path

# Versioni provate il 2026-11-14 (task `chat-del-coordinatore`, «Punto di partenza»).
ADATTATORI = {
    "claude": "npx -y @agentclientprotocol/claude-agent-acp@0.107.0",
    "codex": "npx -y @agentclientprotocol/codex-acp@2.6.0",
}
CLIENTE = {"name": "chat-metodo", "version": "0.1"}


class Occupata(Exception):
    """Un turno è già in corso: ACP ne regge uno per sessione."""


class Sessione:
    """Un adattatore ACP lanciato in una cartella, con gli events per la pagina."""

    def __init__(self, repo: str, cartella: Path, harness: str, comando: list[str] | None = None):
        self.id = uuid.uuid4().hex[:12]
        self.repo, self.cartella, self.harness = repo, cartella, harness
        self.events: list[dict] = []
        self.cambio = threading.Condition()
        self.attese: dict[int, list] = {}
        self.permessi: dict[str, dict] = {}
        self.prossimo_id = 0
        self.sid: str | None = None
        self.in_turno = False
        self.closed = False
        argv = comando or shlex.split(
            os.environ.get(f"ADAPTER_{harness.upper()}", ADATTATORI[harness])
        )
        self.proc = subprocess.Popen(
            argv,
            cwd=cartella,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        self.scrittura = threading.Lock()
        threading.Thread(target=self._lettore, daemon=True).start()

    # --- events -----------------------------------------------------------------

    def evento(self, kind: str, **dati) -> None:
        with self.cambio:
            self.events.append(
                {"n": len(self.events), "t": round(time.time(), 2), "kind": kind, **dati}
            )
            self.cambio.notify_all()

    def attendi(self, da: int, timeout: float) -> list[dict]:
        """Gli events dal numero `da`, aspettandone uno nuovo fino a `timeout`."""
        with self.cambio:
            if len(self.events) <= da and not self.closed:
                self.cambio.wait(timeout)
            return self.events[da:]

    # --- JSON-RPC -----------------------------------------------------------------

    def _invia(self, msg: dict) -> None:
        with self.scrittura:
            if self.proc.stdin is None or self.proc.stdin.closed:
                raise BrokenPipeError("adapter closed")
            self.proc.stdin.write(json.dumps(msg) + "\n")
            self.proc.stdin.flush()

    def richiesta(self, metodo: str, params: dict, timeout: float = 900) -> dict:
        evento = threading.Event()
        with self.scrittura:
            self.prossimo_id += 1
            mio = self.prossimo_id
        self.attese[mio] = [evento, None]
        self._invia({"jsonrpc": "2.0", "id": mio, "method": metodo, "params": params})
        if not evento.wait(timeout):
            self.attese.pop(mio, None)
            raise TimeoutError(metodo)
        return self.attese.pop(mio)[1]

    def _lettore(self) -> None:
        assert self.proc.stdout is not None
        try:
            for riga in self.proc.stdout:
                self._messaggio(riga)
        except (ValueError, OSError):
            pass  # stdout chiuso da `close` mentre si leggeva
        self._chiusura("adapter exited")

    def _messaggio(self, riga: str) -> None:
        try:
            msg = json.loads(riga)
        except ValueError:
            return
        if not isinstance(msg, dict):
            return
        if "method" in msg and "id" in msg:
            with contextlib.suppress(BrokenPipeError, OSError):
                self._richiesta_agente(msg)
        elif "id" in msg:
            attesa = self.attese.get(msg["id"])
            if attesa:
                attesa[1] = msg
                attesa[0].set()
        elif msg.get("method") == "session/update":
            self.evento("update", update=msg.get("params", {}).get("update", {}))

    def _richiesta_agente(self, msg: dict) -> None:
        if msg["method"] == "session/request_permission":
            chiave = str(msg["id"])
            params = msg.get("params", {})
            self.permessi[chiave] = msg
            self.evento(
                "permission",
                id=chiave,
                toolCall=params.get("toolCall", {}),
                options=params.get("options", []),
            )
            return
        # Nessuna capacità dichiarata su file e terminale: il resto non è supportato.
        error = {"code": -32601, "message": f"{msg['method']} not supported by client"}
        self._invia({"jsonrpc": "2.0", "id": msg["id"], "error": error})

    # --- atti della pagina ----------------------------------------------------------

    def apri(self, timeout: float = 300) -> None:
        self.richiesta(
            "initialize",
            {"protocolVersion": 1, "clientCapabilities": {}, "clientInfo": CLIENTE},
            timeout,
        )
        opened = self.richiesta(
            "session/new", {"cwd": str(self.cartella), "mcpServers": []}, timeout
        )
        if "error" in opened:
            raise RuntimeError(opened["error"].get("message", "session/new failed"))
        risultato = opened["result"]
        self.sid = risultato["sessionId"]
        modes = risultato.get("modes") or {}
        self.evento(
            "opened",
            repo=self.repo,
            harness=self.harness,
            modes=modes.get("availableModes", []),
            mode=modes.get("currentModeId"),
        )

    def prompt(self, text: str) -> None:
        with self.cambio:
            if self.in_turno:
                raise Occupata()
            self.in_turno = True
        self.evento("user", text=text)
        threading.Thread(target=self._turno, args=(text,), daemon=True).start()

    def _turno(self, text: str) -> None:
        try:
            risposta = self.richiesta(
                "session/prompt",
                {"sessionId": self.sid, "prompt": [{"type": "text", "text": text}]},
                timeout=6 * 3600,
            )
            if "error" in risposta:
                self.evento("turn-finished", error=risposta["error"].get("message", "error"))
            else:
                self.evento("turn-finished", stopReason=risposta["result"].get("stopReason"))
        except (TimeoutError, BrokenPipeError, OSError) as error:
            self.evento("turn-finished", error=str(error) or error.__class__.__name__)
        finally:
            with self.cambio:
                self.in_turno = False

    def rispondi(self, chiave: str, opzione: str | None) -> None:
        """Risponde a una richiesta di permission; `None` la cancel."""
        msg = self.permessi.pop(chiave, None)
        if msg is None:
            raise KeyError(chiave)
        if opzione is None:
            esito = {"outcome": "cancelled"}
        else:
            valide = {o.get("optionId") for o in msg.get("params", {}).get("options", [])}
            if opzione not in valide:
                self.permessi[chiave] = msg
                raise ValueError(opzione)
            esito = {"outcome": "selected", "optionId": opzione}
        self._invia({"jsonrpc": "2.0", "id": msg["id"], "result": {"outcome": esito}})
        self.evento("permission-closed", id=chiave, optionId=opzione)

    def mode(self, mode: str) -> None:
        risposta = self.richiesta("session/set_mode", {"sessionId": self.sid, "modeId": mode}, 60)
        if "error" in risposta:
            raise RuntimeError(risposta["error"].get("message", "set_mode failed"))
        self.evento(
            "update", update={"sessionUpdate": "current_mode_update", "currentModeId": mode}
        )

    def cancel(self) -> None:
        """Interrompe il turno: cancel i permessi in attesa e manda `session/cancel`."""
        for chiave in list(self.permessi):
            self.rispondi(chiave, None)
        self._invia(
            {"jsonrpc": "2.0", "method": "session/cancel", "params": {"sessionId": self.sid}}
        )

    def close(self) -> None:
        if self.proc.poll() is None:
            try:
                self.proc.stdin.close()
                self.proc.wait(timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                self.proc.kill()
                self.proc.wait()
        self._chiusura("closed by custodian")
        if self.proc.stdout is not None:
            self.proc.stdout.close()

    def _chiusura(self, reason: str) -> None:
        with self.cambio:
            if self.closed:
                return
            self.closed = True
        for attesa in list(self.attese.values()):
            attesa[1] = {"error": {"message": reason}}
            attesa[0].set()
        self.evento("closed", reason=reason)
