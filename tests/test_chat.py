"""The coordinator chat: ACP sessions, permissions and the server's guards.

The adapter is fake (`FAKE_ADAPTER` below): it speaks ACP on stdin and stdout
like `claude-agent-acp`, so the chat mechanics are tested without a harness or
a subscription. Run with python3 -m unittest discover -s tests.
"""

import http.client
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

CHAT = Path(__file__).resolve().parents[1] / "o3" / "chat"
sys.path.insert(0, str(CHAT))

import acp

# `serve` is also the views' server (`o3/view/serve.py`), which other tests
# import under that name: the chat is loaded under a name of its own.
_spec = importlib.util.spec_from_file_location("chat_serve", CHAT / "serve.py")
serve = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(serve)

FAKE_ADAPTER = textwrap.dedent(
    """
    import json, sys
    def write(m):
        sys.stdout.write(json.dumps(m) + "\\n"); sys.stdout.flush()
    def update(u):
        write({"jsonrpc": "2.0", "method": "session/update", "params": {"sessionId": "s1", "update": u}})
    waiting = None
    for line in sys.stdin:
        m = json.loads(line)
        method = m.get("method")
        if method == "initialize":
            write({"jsonrpc": "2.0", "id": m["id"], "result": {"protocolVersion": 1}})
        elif method == "session/new":
            modes = {"currentModeId": "default", "availableModes": [{"id": "default", "name": "Default"}, {"id": "plan", "name": "Plan"}]}
            write({"jsonrpc": "2.0", "id": m["id"], "result": {"sessionId": "s1", "modes": modes}})
        elif method == "session/set_mode":
            write({"jsonrpc": "2.0", "id": m["id"], "result": {}})
        elif method == "session/prompt":
            waiting = m["id"]
            update({"sessionUpdate": "agent_message_chunk", "content": {"type": "text", "text": "echo: " + m["params"]["prompt"][0]["text"]}})
            update({"sessionUpdate": "tool_call", "toolCallId": "t1", "title": "Writes a.txt", "kind": "edit", "status": "pending"})
            diff = {"type": "diff", "path": "a.txt", "oldText": "one", "newText": "two"}
            options = [{"optionId": "si", "name": "Allow", "kind": "allow_once"}, {"optionId": "no", "name": "Reject", "kind": "reject_once"}]
            write({"jsonrpc": "2.0", "id": 900, "method": "session/request_permission",
                    "params": {"sessionId": "s1", "toolCall": {"toolCallId": "t1", "content": [diff]}, "options": options}})
            write({"jsonrpc": "2.0", "id": 901, "method": "fs/read_text_file", "params": {}})
        elif m.get("id") == 900:
            outcome = m["result"]["outcome"]
            update({"sessionUpdate": "tool_call_update", "toolCallId": "t1", "status": "completed" if outcome.get("optionId") == "si" else "failed"})
            write({"jsonrpc": "2.0", "id": waiting, "result": {"stopReason": "end_turn" if outcome.get("optionId") else "cancelled"}})
        elif method == "session/cancel":
            pass
    """
)


class TrialClientTest(unittest.TestCase):
    def test_trial_runs_prompt_and_rejects_matching_permission(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adapter = root / "adapter.py"
            adapter.write_text(FAKE_ADAPTER)
            prompts = root / "prompts.json"
            prompts.write_text(json.dumps([{"text": "hello", "reject": ["a.txt"], "mode": "plan"}]))
            log = root / "trial.jsonl"
            env = os.environ | {"ADAPTER": f"{sys.executable} {adapter}"}
            result = subprocess.run(
                [sys.executable, str(CHAT / "trial_acp.py"), str(root), str(prompts), str(log)],
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            entries = [json.loads(line) for line in log.read_text().splitlines()]
            permission = next(entry for entry in entries if entry["kind"] == "permission")
            self.assertEqual(permission["data"]["choice"], "no")
            self.assertTrue(
                any(
                    entry["data"].get("method") == "session/set_mode"
                    for entry in entries
                    if isinstance(entry["data"], dict)
                )
            )


class ChatPageTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is required to execute the chat page")
    def test_page_initializes_and_opens_a_session(self):
        script = r"""
const fs = require("fs"), vm = require("vm");
const html = fs.readFileSync(process.argv[1], "utf8");
const code = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements = new Map(), calls = [];
function element() {
  return {value: "", textContent: "", disabled: false, options: [], dataset: {},
    children: [], append(...nodes) { this.children.push(...nodes); this.firstChild = this.children[0]; },
    addEventListener() {}, scrollTo() {}};
}
const document = {getElementById(id) { if (!elements.has(id)) elements.set(id, element()); return elements.get(id); },
  createElement() { return element(); }, body: {scrollHeight: 0}};
const window = {innerHeight: 100, scrollY: 0, scrollTo() {}};
async function fetch(path, options) {
  calls.push([path, options.method]);
  const data = path === "/repo" ? {instance: "home", repo: ["home"], harness: ["claude"]}
    : options.method === "POST" ? {id: "s1"} : [];
  return {ok: true, json: async () => data};
}
class EventSource { close() {} }
vm.runInNewContext(code, {document, window, fetch, EventSource, console});
setTimeout(async () => {
  await elements.get("open").onclick();
  if (!calls.some(([path, method]) => path === "/sessions" && method === "POST")) process.exit(1);
}, 0);
"""
        result = subprocess.run(
            ["node", "-e", script, str(CHAT / "chat.html")],
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


class GroupTests(unittest.TestCase):
    """The instance and the members with a checkout beside it."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.instance = base / "home"
        for name in ("home", "nixos"):
            (base / name / ".git").mkdir(parents=True)
        (self.instance / "world.md").write_text(
            "# W\n\nIntro.\n\n## Members\n\n- **nixos** — host\n- **salute** — no checkout\n"
        )
        self.fake = base / "adapter.py"
        self.fake.write_text(FAKE_ADAPTER)

    def tearDown(self):
        self.tmp.cleanup()

    def test_repos_with_a_checkout(self):
        self.assertEqual(list(serve.group_repos(self.instance)), ["home", "nixos"])


class SiteTests(GroupTests):
    def setUp(self):
        super().setUp()
        handler = type(
            "G",
            (serve.Chat,),
            {
                "instance": self.instance,
                "sessions": {},
                "lock": threading.Lock(),
                "commands": {h: [sys.executable, "-I", str(self.fake)] for h in acp.ADAPTERS},
            },
        )
        self.handler = handler
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.server.daemon_threads = True
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        for session in self.handler.sessions.values():
            session.close()
        self.server.shutdown()
        self.server.server_close()
        super().tearDown()

    def call(self, method, path, data=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        body = None if data is None else json.dumps(data)
        h = {"Content-Type": "application/json"} | (headers or {})
        conn.request(method, path, body, h)
        r = conn.getresponse()
        data = r.read()
        conn.close()
        return r.status, json.loads(data) if data and r.getheader("Content-Type", "").startswith(
            "application/json"
        ) else data

    def wait_for(self, session, kind, timeout=10):
        end = time.time() + timeout
        while time.time() < end:
            found = [e for e in session.events if e["kind"] == kind]
            if found:
                return found[-1]
            time.sleep(0.02)
        self.fail(f"no {kind} event: {[e['kind'] for e in session.events]}")

    def test_page_and_repos(self):
        status, body = self.call("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn(b"Group chat", body)
        status, info = self.call("GET", "/repo")
        self.assertEqual(info["repo"], ["home", "nixos"])

    def test_turn_with_allowed_permission(self):
        status, opened = self.call("POST", "/sessions", {"repo": "nixos", "harness": "claude"})
        self.assertEqual(status, 200, opened)
        session = self.handler.sessions[opened["id"]]
        self.assertEqual(self.wait_for(session, "opened")["modes"][1]["id"], "plan")
        self.assertEqual(
            self.call("POST", f"/sessions/{session.id}/prompt", {"text": "hello"})[0], 200
        )
        permission = self.wait_for(session, "permission")
        self.assertEqual(permission["toolCall"]["content"][0]["newText"], "two")
        # A second prompt during the turn is refused.
        self.assertEqual(
            self.call("POST", f"/sessions/{session.id}/prompt", {"text": "other"})[0], 409
        )
        # An option that was not offered does not pass.
        code, _ = self.call(
            "POST",
            f"/sessions/{session.id}/permission",
            {"id": permission["id"], "optionId": "maybe"},
        )
        self.assertEqual(code, 400)
        code, _ = self.call(
            "POST",
            f"/sessions/{session.id}/permission",
            {"id": permission["id"], "optionId": "si"},
        )
        self.assertEqual(code, 200)
        end = self.wait_for(session, "turn-finished")
        self.assertEqual(end["stopReason"], "end_turn")
        updates = [e["update"] for e in session.events if e["kind"] == "update"]
        self.assertIn("completed", [u.get("status") for u in updates])
        self.assertEqual(updates[0]["content"]["text"], "echo: hello")

    def test_cancel_closes_the_permission(self):
        _, opened = self.call("POST", "/sessions", {"repo": "home", "harness": "codex"})
        session = self.handler.sessions[opened["id"]]
        self.call("POST", f"/sessions/{session.id}/prompt", {"text": "x"})
        self.wait_for(session, "permission")
        self.assertEqual(self.call("POST", f"/sessions/{session.id}/cancel", {})[0], 200)
        self.assertEqual(self.wait_for(session, "turn-finished")["stopReason"], "cancelled")
        self.assertIsNone(self.wait_for(session, "permission-closed")["optionId"])

    def test_mode_and_close(self):
        _, opened = self.call("POST", "/sessions", {"repo": "home", "harness": "claude"})
        sid = opened["id"]
        self.assertEqual(self.call("POST", f"/sessions/{sid}/mode", {"mode": "plan"})[0], 200)
        self.assertEqual(self.call("POST", f"/sessions/{sid}/close", {})[0], 200)
        self.assertEqual(self.call("POST", f"/sessions/{sid}/prompt", {"text": "x"})[0], 409)
        # The stream of a closed session returns every event and ends.
        status, body = self.call("GET", f"/sessions/{sid}/events?from=0")
        self.assertEqual(status, 200)
        self.assertIn(b'"kind": "closed"', body)

    def test_repo_and_harness_outside_the_group(self):
        self.assertEqual(
            self.call("POST", "/sessions", {"repo": "salute", "harness": "claude"})[0], 400
        )
        self.assertEqual(
            self.call("POST", "/sessions", {"repo": "home", "harness": "other"})[0], 400
        )

    def test_host_and_origin_guards(self):
        self.assertEqual(self.call("GET", "/repo", headers={"Host": "evil.example"})[0], 403)
        foreign = {"Origin": "http://evil.example"}
        self.assertEqual(
            self.call("POST", "/sessions", {"repo": "home", "harness": "claude"}, foreign)[0],
            403,
        )
        own = {"Origin": f"http://127.0.0.1:{self.port}"}
        self.assertEqual(
            self.call("POST", "/sessions", {"repo": "salute", "harness": "claude"}, own)[0],
            400,
        )


class StartupTests(unittest.TestCase):
    def test_refuses_bind_outside_loopback(self):
        self.assertTrue(serve.loopback("127.0.0.1"))
        self.assertTrue(serve.loopback("::1"))
        self.assertTrue(serve.loopback("localhost"))
        self.assertFalse(serve.loopback("0.0.0.0"))
        self.assertFalse(serve.loopback("192.168.1.10"))


if __name__ == "__main__":
    unittest.main()
