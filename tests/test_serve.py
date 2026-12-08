"""Authentication and TLS of serve.py (`kb/view-publishing.md`, «Authentication»)."""

import base64
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "o3" / "view"))

import serve

SCRIPT = ROOT / "o3" / "view" / "serve.py"


def basic(password: str, user: str = "x") -> dict:
    token = base64.b64encode(f"{user}:{password}".encode()).decode()
    return {"Authorization": f"Basic {token}"}


class AuthTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "index.html").write_text("<p>view</p>", encoding="utf-8")
        publish = root / "pub"
        (publish / "releases" / "r1").mkdir(parents=True)
        (publish / "releases" / "r1" / "index.html").write_text("ok", encoding="utf-8")
        (publish / "current").write_text("r1", encoding="utf-8")
        (publish / "status.json").write_text('{"served_commit": "a"}', encoding="utf-8")
        view = type("H", (serve.ViewHandler,), {"password": b"segreto"})
        published = type("P", (serve.PublishedHandler,), {"root": publish, "password": b"segreto"})
        self.servers = []
        self.view = self.start(partial(view, directory=str(root)))
        self.published = self.start(published)

    def start(self, handler) -> str:
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.servers.append(server)
        return f"http://127.0.0.1:{server.server_address[1]}"

    def tearDown(self):
        for server in self.servers:
            server.shutdown()
            server.server_close()
        self.tmp.cleanup()

    def status(self, url: str, headers: dict | None = None, method: str = "GET") -> int:
        request = urllib.request.Request(url, headers=headers or {}, method=method)
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                return response.status
        except urllib.error.HTTPError as error:
            return error.code

    def test_without_password_401_with_challenge(self):
        request = urllib.request.Request(self.view + "/")
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, timeout=5)
        self.assertEqual(caught.exception.code, 401)
        self.assertIn("Basic", caught.exception.headers["WWW-Authenticate"])

    def test_right_password_any_user(self):
        self.assertEqual(self.status(self.view + "/", basic("segreto")), 200)
        self.assertEqual(self.status(self.view + "/", basic("segreto", "altro")), 200)
        self.assertEqual(self.status(self.view + "/", basic("segreto"), "HEAD"), 200)

    def test_wrong_or_malformed_refused(self):
        self.assertEqual(self.status(self.view + "/", basic("sbagliato")), 401)
        self.assertEqual(self.status(self.view + "/", {"Authorization": "Basic !!!"}), 401)
        self.assertEqual(self.status(self.view + "/", {"Authorization": "Bearer segreto"}), 401)
        self.assertEqual(self.status(self.view + "/", method="HEAD"), 401)

    def test_status_protected_too(self):
        self.assertEqual(self.status(self.published + "/_status"), 401)
        self.assertEqual(self.status(self.published + "/_status", basic("segreto")), 200)

    def test_without_password_open_as_before(self):
        open_handler = partial(serve.ViewHandler, directory=self.tmp.name)
        self.assertEqual(self.status(self.start(open_handler) + "/"), 200)


class StartTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_serve(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            timeout=20,
        )

    def test_password_on_lan_without_tls_refused(self):
        secret = self.dir / "pw"
        secret.write_text("segreto\n", encoding="utf-8")
        result = self.run_serve("--password-file", str(secret), "--port", "0")
        self.assertEqual(result.returncode, 2)
        self.assertIn("in clear", result.stderr)

    def test_tls_halves_refused(self):
        result = self.run_serve("--tls-cert", str(self.dir / "c.pem"))
        self.assertEqual(result.returncode, 2)

    def test_password_file_first_line(self):
        secret = self.dir / "pw"
        secret.write_text("segreto\nresto\n", encoding="utf-8")
        self.assertEqual(serve.read_password(secret), b"segreto")
        secret.write_text("\n", encoding="utf-8")
        with self.assertRaises(SystemExit):
            serve.read_password(secret)
        with self.assertRaises(SystemExit):
            serve.read_password(self.dir / "missing")

    def test_loopback(self):
        self.assertTrue(serve.loopback("127.0.0.1"))
        self.assertTrue(serve.loopback("localhost"))
        self.assertFalse(serve.loopback("0.0.0.0"))


@unittest.skipUnless(shutil.which("openssl"), "openssl not available")
class TlsTests(unittest.TestCase):
    def test_https_with_password(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            cert, key = folder / "c.pem", folder / "k.pem"
            subprocess.run(
                [
                    "openssl",
                    "req",
                    "-x509",
                    "-newkey",
                    "rsa:2048",
                    "-nodes",
                    "-days",
                    "1",
                    "-subj",
                    "/CN=localhost",
                    "-keyout",
                    str(key),
                    "-out",
                    str(cert),
                ],
                check=True,
                capture_output=True,
            )
            (folder / "index.html").write_text("ok", encoding="utf-8")
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(cert, key)
            handler = type("H", (serve.ViewHandler,), {"password": b"segreto"})
            server = ThreadingHTTPServer(("127.0.0.1", 0), partial(handler, directory=tmp))
            server.socket = context.wrap_socket(
                server.socket, server_side=True, do_handshake_on_connect=False
            )
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                client = ssl.create_default_context(cafile=str(cert))
                url = f"https://localhost:{server.server_address[1]}/"
                request = urllib.request.Request(url, headers=basic("segreto"))
                with urllib.request.urlopen(request, timeout=5, context=client) as response:
                    self.assertEqual(response.read(), b"ok")
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
