"""Serves `view/` on the private networks: manual launch or permanent service.

The same command in every repository: `python3 o3/view/serve.py`, on Windows
`py o3\\view\\serve.py`, port 8000, Ctrl-C to close: it serves the preview
generated in `view/` from the working tree. The permanent service of the
privileged host launches this same script of the checkout with `--port` and
`--publish-root` (`kb/view-publishing.md`, «Publishing»). Standard library
only, so it runs on Windows hosts too. It publishes only the served folder,
which is closed on itself (`kb/view.md`, «Watertight compartment»): no
dotfiles and no folder listings. The port must be allowed by the host's
firewall toward the private networks only; the server does not touch it.

With `--publish-root DIR` it serves instead the version published by
`build.py --publish DIR`: the `current` pointer is reread at every request, so
a version swap needs no restart and a request already started ends on its
version. `/_status` renders `status.json`: served revision, last attempt and
any error. Without any valid version the server does not start, says why and
exits with code 3, distinct from the other errors; `--check` does only this
check (0 or 3), for example as the `ExecCondition` of a service.

With `--group BASE --instance NAME` it serves the site of a group (`group.py`):
`BASE/<repo>` is the publishing folder of each repository, `/` the home of the
group, `/<repo>/` the published version of that repository with its
`/_status`. The list of members is reread at every request from the published
version of the instance; without a valid version of the instance the server
does not start, as with `--publish-root`.

With `--password-file PATH` every route, `/_status` included, asks for HTTP
Basic authentication: any user name, the password is the first line of the
file, never a value in argv. With `--tls-cert` and `--tls-key` it serves HTTPS.
A password on a non-loopback address without TLS is refused: on the LAN it
would travel in clear. Behind a reverse proxy that terminates TLS the server
listens on loopback (`kb/view-publishing.md`, «Authentication»).
"""

from __future__ import annotations

import argparse
import base64
import binascii
import hmac
import io
import socket
import ssl
import sys
from functools import partial
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

# Launched with `runpy` (the `danea-auto` service on Windows) the folder of the
# script is not in `sys.path`.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import repo_root

VIEW = repo_root.activate() / "view"

import group

PORT = 8000
# Exit for «no valid version»: a service tells it from a crash.
NO_VALID_VERSION = 3
STATUS = "_status"


class ViewHandler(SimpleHTTPRequestHandler):
    # Set by `main` with --password-file: every request then needs it.
    password: bytes | None = None

    def do_GET(self):
        if self.authorized():
            super().do_GET()

    def do_HEAD(self):
        if self.authorized():
            super().do_HEAD()

    def authorized(self) -> bool:
        """True if no password is set or the request carries it; else answers 401."""
        if self.password is None:
            return True
        scheme, _, value = self.headers.get("Authorization", "").partition(" ")
        if scheme.lower() == "basic":
            try:
                _, _, given = base64.b64decode(value.strip(), validate=True).partition(b":")
            except (binascii.Error, ValueError):
                given = b""
            if hmac.compare_digest(given, self.password):
                return True
        self.send_response(HTTPStatus.UNAUTHORIZED)
        self.send_header("WWW-Authenticate", 'Basic realm="views", charset="UTF-8"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def send_head(self):
        path = unquote(urlsplit(self.path).path)
        if any(part.startswith(".") for part in path.split("/") if part):
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        return super().send_head()

    def list_directory(self, path):
        self.send_error(HTTPStatus.NOT_FOUND)


class PublishedHandler(ViewHandler):
    """Serves the version named by the pointer at the time of the request."""

    root: Path

    def __init__(self, *args, **kwargs):
        name = (self.root / "current").read_text(encoding="utf-8").strip()
        super().__init__(*args, directory=str(self.root / "releases" / name), **kwargs)

    def send_head(self):
        if urlsplit(self.path).path == f"/{STATUS}":
            try:
                data = (self.root / "status.json").read_bytes()
            except FileNotFoundError:
                self.send_error(HTTPStatus.NOT_FOUND)
                return None
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return io.BytesIO(data)
        return super().send_head()


class GroupHandler(ViewHandler):
    """The group site: the home at `/`, every repository under its own name."""

    base: Path
    instance: str

    def send_head(self):
        parts = urlsplit(self.path)
        path = unquote(parts.path)
        if path in {"/", "/index.html"}:
            return self.send_bytes(
                "text/html; charset=utf-8",
                group.home(self.base, self.instance).encode("utf-8"),
            )
        name, slash, rest = path.lstrip("/").partition("/")
        if name not in group.names(self.base, self.instance):
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        if not slash:
            # Without the slash the relative paths of the view would leave the prefix.
            self.send_response(HTTPStatus.MOVED_PERMANENTLY)
            self.send_header("Location", f"/{name}/" + (f"?{parts.query}" if parts.query else ""))
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        if rest == STATUS:
            try:
                data = (self.base / name / "status.json").read_bytes()
            except FileNotFoundError:
                self.send_error(HTTPStatus.NOT_FOUND)
                return None
            return self.send_bytes("application/json; charset=utf-8", data)
        folder = group.release(self.base, name)
        if folder is None:
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        target = folder / rest
        if rest and not rest.endswith("/") and target.is_dir():
            self.send_response(HTTPStatus.MOVED_PERMANENTLY)
            self.send_header("Location", f"/{name}/{rest}/")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        self.directory = str(folder)
        self.path = "/" + rest + (f"?{parts.query}" if parts.query else "")
        return super().send_head()

    def send_bytes(self, content_type: str, data: bytes):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        return io.BytesIO(data)


def served_folder(root: Path) -> Path:
    """The published version, or the exit with the diagnosis if there is no valid one."""
    try:
        name = (root / "current").read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        name = ""
    folder = root / "releases" / name
    if name and (folder / "index.html").exists():
        return folder
    status = root / "status.json"
    detail = status.read_text(encoding="utf-8") if status.exists() else "no attempt recorded"
    print(
        f"serve: no valid version in {root}; run build.py --publish {root}\n{detail}",
        file=sys.stderr,
    )
    raise SystemExit(NO_VALID_VERSION)


def read_password(path: Path) -> bytes:
    """The first line of the file; an empty or unreadable file stops the start."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise SystemExit(f"serve: password file unreadable: {error}") from error
    password = lines[0] if lines else ""
    if not password:
        raise SystemExit(f"serve: empty password in {path}")
    return password.encode("utf-8")


def loopback(bind: str) -> bool:
    return bind in {"localhost", "::1"} or bind.startswith("127.")


def lan_addresses() -> list[str]:
    """The addresses with which the other PCs reach this host."""
    addresses: set[str] = set()
    try:
        # No packet leaves: connect on UDP only chooses the outgoing interface.
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("192.0.2.1", 9))
            addresses.add(probe.getsockname()[0])
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            addresses.add(info[4][0])
    except OSError:
        pass
    return sorted(address for address in addresses if not address.startswith("127."))


def main() -> None:
    parser = argparse.ArgumentParser(description="Serves view/ on the private networks")
    parser.add_argument(
        "--root", type=Path, help="repository to serve, if not this script's (repo_root.py)"
    )
    parser.add_argument("--port", type=int, default=PORT, help=f"TCP port (default {PORT})")
    parser.add_argument(
        "--bind", default="0.0.0.0", help="listening address (default: all interfaces)"
    )
    parser.add_argument(
        "--publish-root", type=Path, help="serves the version published by build.py --publish"
    )
    parser.add_argument(
        "--group",
        type=Path,
        help="serves the group site: folder with one publication per repository (group.py)",
    )
    parser.add_argument("--instance", help="with --group: the instance that declares the members")
    parser.add_argument(
        "--password-file",
        type=Path,
        help="file whose first line is the password asked of every request (HTTP Basic)",
    )
    parser.add_argument("--tls-cert", type=Path, help="certificate (PEM) to serve HTTPS")
    parser.add_argument("--tls-key", type=Path, help="private key (PEM) of --tls-cert")
    parser.add_argument(
        "--check",
        action="store_true",
        help=f"with --publish-root: exits with 0 if a valid version exists, {NO_VALID_VERSION} if not",
    )
    args = parser.parse_args()

    if bool(args.group) != bool(args.instance):
        parser.error("--group and --instance go together")
    if args.group and args.publish_root:
        parser.error("--group and --publish-root are alternatives")
    if args.check and not (args.publish_root or args.group):
        parser.error("--check requires --publish-root or --group")
    if bool(args.tls_cert) != bool(args.tls_key):
        parser.error("--tls-cert and --tls-key go together")
    if args.password_file and not args.tls_cert and not loopback(args.bind):
        parser.error(
            "--password-file on a non-loopback address requires --tls-cert and --tls-key:"
            " the password would cross the network in clear"
        )
    context = None
    if args.tls_cert:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        try:
            context.load_cert_chain(args.tls_cert, args.tls_key)
        except (OSError, ssl.SSLError) as error:
            raise SystemExit(f"serve: certificate or key unusable: {error}") from error
    password = read_password(args.password_file) if args.password_file else None
    if args.group:
        base = args.group.resolve()
        folder = served_folder(base / args.instance)
        if args.check:
            print(f"serve: valid version of the instance {folder.name}")
            return
        folder = base
        handler = type(
            "Handler",
            (GroupHandler,),
            {"base": base, "instance": args.instance, "password": password},
        )
    elif args.publish_root:
        root = args.publish_root.resolve()
        folder = served_folder(root)
        if args.check:
            print(f"serve: valid version {folder.name}")
            return
        handler = type("Handler", (PublishedHandler,), {"root": root, "password": password})
    else:
        folder = VIEW
        if not (VIEW / "index.html").exists():
            raise SystemExit("serve: view/index.html missing, run build.py first")
        handler = partial(
            type("Handler", (ViewHandler,), {"password": password}), directory=str(VIEW)
        )
    with ThreadingHTTPServer((args.bind, args.port), handler) as server:
        if context:
            # The handshake happens in the request's thread, not in accept.
            server.socket = context.wrap_socket(
                server.socket, server_side=True, do_handshake_on_connect=False
            )
        scheme = "https" if context else "http"
        hosts = ["localhost"]
        if args.bind in {"0.0.0.0", ""}:
            hosts += lan_addresses() + [socket.gethostname()]
        elif args.bind not in {"127.0.0.1", "localhost"}:
            hosts = [args.bind]
        lock = " (password required)" if password else ""
        print(f"Views from {folder}{lock} — Ctrl-C to close", flush=True)
        for host in hosts:
            print(f"  {scheme}://{host}:{args.port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nClosed.")


if __name__ == "__main__":
    main()
