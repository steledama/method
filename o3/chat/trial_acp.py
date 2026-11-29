"""ACP trial client from 2026-11-14, the starting point for chat.

Launch an ACP adapter (`claude-agent-acp` or `codex-acp`), open a session in a
directory and send prepared prompts, logging every message as JSON Lines. This
client tested in `casa` that ACP sessions behave like terminal sessions with
Claude Code and Codex (task `o2/coordinator-chat.md`, «Starting point»). It is
not the chat: there is no interface and prompts are prepared in advance.

Usage: python3 -I o3/chat/trial_acp.py <directory> <prompts.json> <log.jsonl> [mode]

Select the adapter with ADAPTER (default
`npx -y @agentclientprotocol/claude-agent-acp@0.107.0`); for Codex use
`ADAPTER="npx -y @agentclientprotocol/codex-acp@2.6.0"` and `CODEX_PATH`.
The prompts file is a list of objects `{"text", "reject", "mode"}`: a
permission request mentioning any `reject` word is rejected; others are allowed
once. `mode` changes the permission mode before the prompt. The client declares
no file or terminal capabilities, so the agent uses its own tools as in the
terminal. Standard library only.
"""

import json
import os
import subprocess
import sys
import threading
import time

DEFAULT_ADAPTER = "npx -y @agentclientprotocol/claude-agent-acp@0.107.0"


class Session:
    """An ACP adapter launched in a directory, with its log."""

    def __init__(self, directory, log, errors):
        self.log = log
        self.proc = subprocess.Popen(
            os.environ.get("ADAPTER", DEFAULT_ADAPTER).split(),
            cwd=directory,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=errors,
            text=True,
            bufsize=1,
        )
        self.next_id = 0
        self.pending = {}
        self.reject = []
        threading.Thread(target=self.reader, daemon=True).start()

    def write(self, kind, data):
        entry = {"t": round(time.time(), 2), "kind": kind, "data": data}
        self.log.write(json.dumps(entry, ensure_ascii=False) + "\n")
        self.log.flush()

    def send(self, msg):
        self.write("sent", msg)
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()

    def request(self, method, params, timeout=900):
        self.next_id += 1
        request_id = self.next_id
        event = threading.Event()
        self.pending[request_id] = [event, None]
        self.send({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})
        if not event.wait(timeout):
            raise TimeoutError(method)
        return self.pending.pop(request_id)[1]

    def permission(self, msg):
        params = msg["params"]
        text = json.dumps(params.get("toolCall", {}), ensure_ascii=False)
        kind = "reject_once" if any(word in text for word in self.reject) else "allow_once"
        choice = next(
            (option for option in params["options"] if option["kind"] == kind), params["options"][0]
        )
        self.write("permission", {"request": params, "choice": choice["optionId"]})
        outcome = {"outcome": "selected", "optionId": choice["optionId"]}
        self.send({"jsonrpc": "2.0", "id": msg["id"], "result": {"outcome": outcome}})

    def reader(self):
        for line in self.proc.stdout:
            try:
                msg = json.loads(line)
            except ValueError:
                self.write("non-json", line)
                continue
            if "method" in msg and "id" in msg:
                if msg["method"] == "session/request_permission":
                    self.permission(msg)
                else:
                    self.write("unhandled-request", msg)
                    error = {"code": -32601, "message": "not supported"}
                    self.send({"jsonrpc": "2.0", "id": msg["id"], "error": error})
            elif "id" in msg:
                self.write("response", msg)
                if msg["id"] in self.pending:
                    self.pending[msg["id"]][1] = msg
                    self.pending[msg["id"]][0].set()
            else:
                self.write("notification", msg)

    def set_mode(self, sid, mode):
        result = self.request("session/set_mode", {"sessionId": sid, "modeId": mode}, 60)
        print("set_mode", mode, ":", result.get("result", result.get("error")), flush=True)


def main(argv):
    directory, prompt_file, log_file = argv[1], argv[2], argv[3]
    with open(prompt_file, encoding="utf-8") as f:
        prompts = json.load(f)
    with (
        open(log_file, "w", encoding="utf-8") as log,
        open(log_file + ".stderr", "w", encoding="utf-8") as errors,
    ):
        session = Session(directory, log, errors)
        client = {"name": "method-trial", "version": "0.1"}
        session.request(
            "initialize", {"protocolVersion": 1, "clientCapabilities": {}, "clientInfo": client}
        )
        opened = session.request("session/new", {"cwd": directory, "mcpServers": []}, 300)
        if "error" in opened:
            print("session/new:", opened["error"])
            return 1
        sid = opened["result"]["sessionId"]
        print("session", sid, flush=True)
        if len(argv) > 4:
            session.set_mode(sid, argv[4])
        for index, prompt in enumerate(prompts, 1):
            session.reject[:] = prompt.get("reject", [])
            if prompt.get("mode"):
                session.set_mode(sid, prompt["mode"])
            text = [{"type": "text", "text": prompt["text"]}]
            result = session.request("session/prompt", {"sessionId": sid, "prompt": text})
            print(f"prompt {index}:", result.get("result", result.get("error")), flush=True)
        session.proc.stdin.close()
        session.proc.wait(timeout=30)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
