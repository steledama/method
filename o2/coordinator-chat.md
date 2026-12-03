---
summary: "A group-site chat opening ACP sessions with Claude Code or Codex in a group repo: messages, tool calls and approvals with diffs, with repo governance unchanged. The group coordinator's first executable work."
cycle: dev
---

# Coordinator chat

## Origin

Opened by the custodian on 2026-11-14 after an ACP chat trial in `casa` (task
closed that day, in Git). This is the group coordinator's first executable work
(task closed 2026-11-24, in Git): work with agents via chat from the group site
instead of a terminal, with the repo as the base. On 2026-11-24 the custodian
chose the method's own route: it does not run on Hermes, OpenClaw or Buzz, but
keeps the entry point (site and chat) and leaves the harness outside, reached
via ACP. The comparison study and seven-layer map closed that day
(`integrazione-runtime` task, in Git). Two needs from the study remain: reach
`danea2`, an ACP harness on Windows, via SSH; and installation for people
other than the custodian, moved to
[beyond a single custodian](beyond-single-custodian.md).

## Starting point

The trial client, [`o3/chat/trial_acp.py`](../o3/chat/trial_acp.py): Python
using only the standard library, launches an ACP adapter, opens a session in a
directory, sends prompts and responds to permission requests.

The trial in `casa` on `deck`, with `claude-agent-acp` 0.107.0 and `codex-acp`
2.6.0, showed:

- **Claude Code** loads the repo and global `CLAUDE.md`, sees and loads skills,
  respects `.claude/settings.json` `deny` rules, writes no memory and commits
  through the `/commit` gate. In `default` mode writes arrive at the client as
  `session/request_permission`, with tool, input and diff; a denial stops the
  agent without effects.
- **Codex** loads the repo's `AGENTS.md` and independently reads referenced
  files, sees skills as `$commit` and loads their wrapper, and commits through
  the gate. In `read-only`, a write arrives as a permission request; denial
  ends the turn.
- **The same client** worked with both without changing a line.
- Transcripts remain where each harness leaves them, as a record.

Not tested: a full `/cycle`. `casa` was deleted on 2026-11-23 and `nixos`
coordinates the home group since: the server now opens on it
(`serve.py --instance ~/nixos`), and the full `/cycle` waits for `nixos`'s
skills from the canon, the second pilot after `sdr`
([skills from the canon](skills-from-canon.md), «Decision of 2026-11-30»).

## Expected result

A chat page on the group site from which the custodian:

- chooses a group repo and harness and opens a session in its directory;
- writes and reads messages as they arrive;
- sees tool calls and the agent's plan;
- responds to permission requests with a button while seeing the diff;
- changes permission mode among those declared by the harness.

Repo views update from its working tree and commits, as they do today.

## Constraints

- **Governance does not change.** Chat talks to the harness and does not
  replace it: the agent makes changes, commits pass through `/commit` with gate
  and trailers, permissions remain those of the repo and harness.
- **No new source.** Chat has no memory of its own; transcripts belong to the
  harness. Recollection with declared access belongs to the coordinator
  («Memory»), not this task.
- **Standard library**, like `o3/view/`, to run on Windows too. Code lives in
  the canon in `o3/chat/` and every group site uses it without copying it.
- **Access.** Anyone reaching chat can make an agent act on group repos using
  the custodian's subscription. The first release listens only on `localhost`;
  exposing it on private networks like the views first requires authentication,
  a custodian decision.

## Two harness differences to resolve

- **Where prohibitions live.** `.claude/settings.json` `deny` rules apply only
  to Claude Code; Codex has its own sandbox, approvals and execution rules (the
  trial's `accept_execpolicy_amendment` option illustrates this). Decide whether
  the repo declares prohibitions in one place from which harness rules derive,
  or chat shows which protection applies to the selected harness.
- **Permission modes.** Claude Code declares `default`, `acceptEdits`, `plan`,
  `auto`, `bypassPermissions`; Codex declares `read-only`, `workspace-write`,
  `agent`, `agent-full-access`. The agent proposes that chat show modes the
  adapter declares in `session/new` (`availableModes`), without inventing a
  mapping between harnesses.

Outside chat, Codex memory on `deck` was found active on 2026-11-14 and disabled
that day by `nixos` (`ed43f24`, `o3/modules/home/codex.nix`), with
`features.memories`, `memories.generate_memories` and `memories.use_memories`
set to `false` in `~/.codex/config.toml`. The custodian later removed
`~/.codex/memories/` and `memories_1.sqlite`, which contained nothing durable.

## Steps

1. ~~Minimal server for `casa` on `localhost`~~ done 2026-11-20:
   `o3/chat/serve.py --istanza ~/casa` (today `--instance ~/nixos`), port 8100, with `acp.py` and
   `chat.html`. Server-Sent Events, permissions pending custodian choice with
   diff, adapter-declared modes, interruption and closure; `Host` and `Origin`
   safeguards against pages from other sites. Live-tested with
   `claude-agent-acp` 0.107.0 in `casa`: session, modes, streaming response,
   `end_turn`. The command shown is the historical trial spelling.
2. ~~Repo and harness choice~~ done 2026-11-20: instance and `## Members` with
   a checkout beside the instance.
3. The two harness differences.
4. Relationship with the views site: two services for now because views are on
   private networks without authentication and chat stays on loopback; combine
   after step 5. The code is already alongside in the canon. On 2026-11-22,
   at the custodian's request when opening home on `deck` itself, the group site
   gained `--chat <address>` and embeds chat in a home panel, with a full-page
   link: it works from `deck`'s browser (tested with a session opened and
   closed in the panel); elsewhere the panel remains empty and nothing is
   exposed. Chat is a user service in `nixos` (`6f23d99`, `chat-gruppo-casa`
   on `127.0.0.1:8100`, never in the firewall), passing `--chat` to the `casa`
   site: both a `claude` and a `codex` session were tested there. The unit
   now serves the `nixos` instance (`o3/modules/home/presentations.nix`).
5. Access: authentication, then exposure on private networks.
6. A full `/cycle` from chat in `nixos`, after its pilot of skills from the
   canon.

Inter-session coordination remains open: Herdr does not see sessions opened by
chat (see the originating task).

## Completion criterion

The custodian works from chat in a home-group repo with both harnesses,
including approvals, and a full `/cycle` has passed through it. ACP lessons
are promoted to a `kb/` node.

## Connections

- [Group memory](group-memory.md): the chat log among recollection episodes.
- [view-publishing](../kb/view-publishing.md): serving views and the private
  network boundary.
