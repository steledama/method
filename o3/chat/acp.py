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

# Versions tried on 2026-11-14 (task `coordinator-chat`, «Starting point»).
ADAPTERS = {
    "claude": "npx -y @agentclientprotocol/claude-agent-acp@0.107.0",
    "codex": "npx -y @agentclientprotocol/codex-acp@2.6.0",
}
CLIENT = {"name": "method-chat", "version": "0.1"}


class Busy(Exception):
    """A turn is already in progress: ACP holds one per session."""


class Session:
    """An ACP adapter launched in a folder, with the events for the page."""

    def __init__(self, repo: str, folder: Path, harness: str, command: list[str] | None = None):
        self.id = uuid.uuid4().hex[:12]
        self.repo, self.folder, self.harness = repo, folder, harness
        self.events: list[dict] = []
        self.changed = threading.Condition()
        self.pending: dict[int, list] = {}
        self.permissions: dict[str, dict] = {}
        self.next_id = 0
        self.sid: str | None = None
        self.in_turn = False
        self.closed = False
        argv = command or shlex.split(
            os.environ.get(f"ADAPTER_{harness.upper()}", ADAPTERS[harness])
        )
        self.proc = subprocess.Popen(
            argv,
            cwd=folder,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        self.write_lock = threading.Lock()
        threading.Thread(target=self._reader, daemon=True).start()

    # --- events -----------------------------------------------------------------

    def event(self, kind: str, **data) -> None:
        with self.changed:
            self.events.append(
                {"n": len(self.events), "t": round(time.time(), 2), "kind": kind, **data}
            )
            self.changed.notify_all()

    def wait_events(self, from_: int, timeout: float) -> list[dict]:
        """The events from number `from_`, waiting up to `timeout` for a new one."""
        with self.changed:
            if len(self.events) <= from_ and not self.closed:
                self.changed.wait(timeout)
            return self.events[from_:]

    # --- JSON-RPC -----------------------------------------------------------------

    def _send(self, msg: dict) -> None:
        with self.write_lock:
            if self.proc.stdin is None or self.proc.stdin.closed:
                raise BrokenPipeError("adapter closed")
            self.proc.stdin.write(json.dumps(msg) + "\n")
            self.proc.stdin.flush()

    def request(self, method: str, params: dict, timeout: float = 900) -> dict:
        done = threading.Event()
        with self.write_lock:
            self.next_id += 1
            mine = self.next_id
        self.pending[mine] = [done, None]
        self._send({"jsonrpc": "2.0", "id": mine, "method": method, "params": params})
        if not done.wait(timeout):
            self.pending.pop(mine, None)
            raise TimeoutError(method)
        return self.pending.pop(mine)[1]

    def _reader(self) -> None:
        assert self.proc.stdout is not None
        try:
            for line in self.proc.stdout:
                self._message(line)
        except (ValueError, OSError):
            pass  # stdout closed by `close` while reading
        self._closing("adapter exited")

    def _message(self, line: str) -> None:
        try:
            msg = json.loads(line)
        except ValueError:
            return
        if not isinstance(msg, dict):
            return
        if "method" in msg and "id" in msg:
            with contextlib.suppress(BrokenPipeError, OSError):
                self._agent_request(msg)
        elif "id" in msg:
            waiting = self.pending.get(msg["id"])
            if waiting:
                waiting[1] = msg
                waiting[0].set()
        elif msg.get("method") == "session/update":
            self.event("update", update=msg.get("params", {}).get("update", {}))

    def _agent_request(self, msg: dict) -> None:
        if msg["method"] == "session/request_permission":
            key = str(msg["id"])
            params = msg.get("params", {})
            self.permissions[key] = msg
            self.event(
                "permission",
                id=key,
                toolCall=params.get("toolCall", {}),
                options=params.get("options", []),
            )
            return
        # No file or terminal capability declared: the rest is not supported.
        error = {"code": -32601, "message": f"{msg['method']} not supported by client"}
        self._send({"jsonrpc": "2.0", "id": msg["id"], "error": error})

    # --- page acts -----------------------------------------------------------------

    def open(self, timeout: float = 300) -> None:
        self.request(
            "initialize",
            {"protocolVersion": 1, "clientCapabilities": {}, "clientInfo": CLIENT},
            timeout,
        )
        opened = self.request("session/new", {"cwd": str(self.folder), "mcpServers": []}, timeout)
        if "error" in opened:
            raise RuntimeError(opened["error"].get("message", "session/new failed"))
        result = opened["result"]
        self.sid = result["sessionId"]
        modes = result.get("modes") or {}
        self.event(
            "opened",
            repo=self.repo,
            harness=self.harness,
            modes=modes.get("availableModes", []),
            mode=modes.get("currentModeId"),
        )

    def prompt(self, text: str) -> None:
        with self.changed:
            if self.in_turn:
                raise Busy()
            self.in_turn = True
        self.event("user", text=text)
        threading.Thread(target=self._turn, args=(text,), daemon=True).start()

    def _turn(self, text: str) -> None:
        try:
            response = self.request(
                "session/prompt",
                {"sessionId": self.sid, "prompt": [{"type": "text", "text": text}]},
                timeout=6 * 3600,
            )
            if "error" in response:
                self.event("turn-finished", error=response["error"].get("message", "error"))
            else:
                self.event("turn-finished", stopReason=response["result"].get("stopReason"))
        except (TimeoutError, BrokenPipeError, OSError) as error:
            self.event("turn-finished", error=str(error) or error.__class__.__name__)
        finally:
            with self.changed:
                self.in_turn = False

    def answer(self, key: str, option: str | None) -> None:
        """Answer a permission request; `None` cancels it."""
        msg = self.permissions.pop(key, None)
        if msg is None:
            raise KeyError(key)
        if option is None:
            selection = {"outcome": "cancelled"}
        else:
            valid = {o.get("optionId") for o in msg.get("params", {}).get("options", [])}
            if option not in valid:
                self.permissions[key] = msg
                raise ValueError(option)
            selection = {"outcome": "selected", "optionId": option}
        self._send({"jsonrpc": "2.0", "id": msg["id"], "result": {"outcome": selection}})
        self.event("permission-closed", id=key, optionId=option)

    def mode(self, mode: str) -> None:
        response = self.request("session/set_mode", {"sessionId": self.sid, "modeId": mode}, 60)
        if "error" in response:
            raise RuntimeError(response["error"].get("message", "set_mode failed"))
        self.event("update", update={"sessionUpdate": "current_mode_update", "currentModeId": mode})

    def cancel(self) -> None:
        """Interrupt the turn: cancel pending permissions and send `session/cancel`."""
        for key in list(self.permissions):
            self.answer(key, None)
        self._send(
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
        self._closing("closed by custodian")
        if self.proc.stdout is not None:
            self.proc.stdout.close()

    def _closing(self, reason: str) -> None:
        with self.changed:
            if self.closed:
                return
            self.closed = True
        for waiting in list(self.pending.values()):
            waiting[1] = {"error": {"message": reason}}
            waiting[0].set()
        self.event("closed", reason=reason)
