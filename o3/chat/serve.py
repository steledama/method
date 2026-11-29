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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "view"))

import acp
import group

PORT = 8100
PAGE = HERE / "chat.html"
MAX_BODY = 1 << 20


def group_repos(instance: Path) -> dict[str, Path]:
    """Name → checkout: the instance and the members with a checkout beside it."""
    found = {instance.name: instance}
    for member in group.members(instance) or []:
        folder = instance.parent / member.name
        if (folder / ".git").exists():
            found[member.name] = folder
    return found


def loopback(address: str) -> bool:
    if address == "localhost":
        return True
    try:
        return ipaddress.ip_address(address).is_loopback
    except ValueError:
        return False


class Chat(BaseHTTPRequestHandler):
    instance: Path
    sessions: dict[str, acp.Session]
    lock: threading.Lock
    commands: dict[str, list[str]] | None = None  # tests replace the adapters

    protocol_version = "HTTP/1.1"

    def log_message(self, format_, *args):  # SSE requests would be noise
        pass

    # --- guards ------------------------------------------------------------------

    def allowed(self, write: bool) -> bool:
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]")
        if not loopback(host):
            self.reply(HTTPStatus.FORBIDDEN, {"error": "Host is not loopback"})
            return False
        origin = self.headers.get("Origin")
        if write and origin is not None:
            expected = f"http://{self.headers.get('Host')}"
            if origin != expected:
                self.reply(HTTPStatus.FORBIDDEN, {"error": "Origin does not match"})
                return False
        return True

    def body(self) -> dict:
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            raise ValueError("request body too large")
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw or b"{}")
        except json.JSONDecodeError as error:
            raise ValueError(f"invalid JSON: {error}") from error
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        return data

    def reply(self, status: HTTPStatus, data, kind: str = "application/json; charset=utf-8"):
        payload = (
            data
            if isinstance(data, bytes)
            else json.dumps(data, ensure_ascii=False).encode("utf-8")
        )
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    # --- GET --------------------------------------------------------------------

    def do_GET(self):
        if not self.allowed(write=False):
            return
        parts = urlsplit(self.path)
        path = parts.path
        if path == "/":
            return self.reply(HTTPStatus.OK, PAGE.read_bytes(), "text/html; charset=utf-8")
        if path == "/repo":
            return self.reply(
                HTTPStatus.OK,
                {
                    "instance": self.instance.name,
                    "repo": list(group_repos(self.instance)),
                    "harness": list(acp.ADAPTERS),
                },
            )
        if path == "/sessions":
            return self.reply(
                HTTPStatus.OK,
                [
                    {"id": s.id, "repo": s.repo, "harness": s.harness, "closed": s.closed}
                    for s in self.sessions.values()
                ],
            )
        pieces = path.strip("/").split("/")
        if len(pieces) == 3 and pieces[0] == "sessions" and pieces[2] == "events":
            session = self.sessions.get(pieces[1])
            if session is None:
                return self.reply(HTTPStatus.NOT_FOUND, {"error": "unknown session"})
            from_ = int((parse_qs(parts.query).get("from") or ["0"])[0])
            return self.stream(session, from_)
        self.reply(HTTPStatus.NOT_FOUND, {"error": "unknown route"})

    def stream(self, session: acp.Session, from_: int):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        try:
            while True:
                new = session.wait_events(from_, timeout=15)
                if not new:
                    if session.closed:
                        return
                    self.wfile.write(b": alive\n\n")
                for event in new:
                    data = json.dumps(event, ensure_ascii=False)
                    self.wfile.write(f"id: {event['n']}\ndata: {data}\n\n".encode())
                    from_ = event["n"] + 1
                self.wfile.flush()
                if session.closed and from_ >= len(session.events):
                    return
        except (BrokenPipeError, ConnectionResetError):
            return

    # --- POST -------------------------------------------------------------------

    def do_POST(self):
        # The body is read before any refusal: left in the socket, it would be
        # read as the next request on the same connection.
        try:
            data = self.body()
        except ValueError as error:
            self.close_connection = True
            return self.reply(HTTPStatus.BAD_REQUEST, {"error": str(error)})
        if not self.allowed(write=True):
            return
        pieces = urlsplit(self.path).path.strip("/").split("/")
        if pieces == ["sessions"]:
            return self.new_session(data)
        if len(pieces) != 3 or pieces[0] != "sessions":
            return self.reply(HTTPStatus.NOT_FOUND, {"error": "unknown route"})
        session = self.sessions.get(pieces[1])
        if session is None:
            return self.reply(HTTPStatus.NOT_FOUND, {"error": "unknown session"})
        if session.closed and pieces[2] != "close":
            return self.reply(HTTPStatus.CONFLICT, {"error": "session closed"})
        try:
            match pieces[2]:
                case "prompt":
                    text = str(data.get("text", "")).strip()
                    if not text:
                        return self.reply(HTTPStatus.BAD_REQUEST, {"error": "empty prompt"})
                    session.prompt(text)
                case "permission":
                    option = data.get("optionId")
                    session.answer(str(data.get("id")), None if option is None else str(option))
                case "mode":
                    session.mode(str(data.get("mode")))
                case "cancel":
                    session.cancel()
                case "close":
                    session.close()
                case _:
                    return self.reply(HTTPStatus.NOT_FOUND, {"error": "unknown action"})
        except acp.Busy:
            return self.reply(HTTPStatus.CONFLICT, {"error": "a turn is already in progress"})
        except KeyError:
            return self.reply(
                HTTPStatus.NOT_FOUND, {"error": "permission unknown or already closed"}
            )
        except ValueError:
            return self.reply(HTTPStatus.BAD_REQUEST, {"error": "option not offered"})
        except (RuntimeError, TimeoutError, OSError) as error:
            return self.reply(HTTPStatus.BAD_GATEWAY, {"error": str(error)})
        self.reply(HTTPStatus.OK, {"ok": True})

    def new_session(self, data: dict):
        repo, harness = str(data.get("repo", "")), str(data.get("harness", ""))
        folders = group_repos(self.instance)
        if repo not in folders:
            return self.reply(HTTPStatus.BAD_REQUEST, {"error": f"«{repo}» is not a group repo"})
        if harness not in acp.ADAPTERS:
            return self.reply(HTTPStatus.BAD_REQUEST, {"error": f"harness «{harness}» unknown"})
        command = (self.commands or {}).get(harness)
        try:
            session = acp.Session(repo, folders[repo], harness, command)
        except OSError as error:
            return self.reply(
                HTTPStatus.BAD_GATEWAY, {"error": f"adapter failed to start: {error}"}
            )
        with self.lock:
            self.sessions[session.id] = session
        try:
            session.open()
        except (RuntimeError, TimeoutError, OSError) as error:
            session.close()
            return self.reply(HTTPStatus.BAD_GATEWAY, {"error": str(error), "id": session.id})
        self.reply(HTTPStatus.OK, {"id": session.id})


def main() -> None:
    parser = argparse.ArgumentParser(description="Coordinator chat, loopback only")
    parser.add_argument(
        "--instance", type=Path, required=True, help="checkout of the group's instance"
    )
    parser.add_argument("--port", type=int, default=PORT, help=f"TCP port (default {PORT})")
    parser.add_argument("--bind", default="127.0.0.1", help="loopback address (default 127.0.0.1)")
    args = parser.parse_args()
    if not loopback(args.bind):
        parser.error("chat listens only on loopback until authentication is available")
    instance = args.instance.expanduser().resolve()
    if group.members(instance) is None:
        parser.error(f"{instance}: world.md without «## Members», not a group instance")
    handler = type(
        "Handler", (Chat,), {"instance": instance, "sessions": {}, "lock": threading.Lock()}
    )
    with ThreadingHTTPServer((args.bind, args.port), handler) as server:
        server.daemon_threads = True
        print(
            f"Group chat: {instance.name}: http://{args.bind}:{args.port}/ — Ctrl-C to close",
            flush=True,
        )
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            for session in list(handler.sessions.values()):
                session.close()
            print("\nClosed.")


if __name__ == "__main__":
    main()
