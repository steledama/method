---
status: draft
---

# Session messaging

The channel through which an agent session passes a message to another open
session, at the custodian's request. The method wants it agnostic with respect
to harness and model: the population of agents includes Claude Code, Codex and
any other agent in a terminal, and a native channel of a single harness would
cover only a part of it, tying the method to a vendor. The current tool is
Herdr, the terminal multiplexer that recognizes the agents in the panes and
exposes them with the `herdr` CLI; the messaging tools internal to the harness
are not used for this purpose, even when they are available.

The message arrives as a prompt in the recipient's pane: it is text, not a
structured object, and the answer does not come back by itself, it is read
from the pane. The channel therefore serves to pass a piece of information or
a punctual request. A coordination that must last beyond the conversation
lives in the versioned collections — an `o2/` task, an `i3/` thread, an `i1/`
capture — and the message only signals it.

The link does not move authority. The recipient keeps the rules,
authorizations and delegation of its own repository; the sender gains no new
permissions on other repositories, hosts or acts on the World by being able to
write in another pane, and never answers an approval dialog on behalf of the
recipient.

## Protocol

- sending requires the custodian's explicit request; the message declares from
  which session it is forwarded;
- the session checks that it is inside Herdr with
  `test "${HERDR_ENV:-}" = 1`; if it fails it stops and reports it;
- it reads `herdr --skill` once per session and the help of the installed CLI
  for the current syntax;
- it derives the recipient from the JSON of `herdr agent list`, checking
  directory, agent and state; no fixed pane ID in the instructions, because
  IDs follow the panes and are not reused;
- it reads `herdr agent read <pane-id> --source visible` to confirm that the
  recipient is the one requested and ready to receive; the harness
  conversation IDs and the Herdr pane IDs are distinct identifiers, and a
  conversation ID provided by the custodian is compared when visible;
- the `visible` reading may not show the recipient's input field: in that case
  it is checked with `--source detection`, and a field that cannot be seen
  counts as not empty;
- if the recipient's input field is not empty, the text may be a message
  written and not yet sent, by the custodian or by another sender: sending
  would merge it with the message or make it go off. In textual form it cannot
  be told apart from a harness suggestion, which a send replaces. The pane is
  reread with `--format ansi`. Where the rendering of the suggestion is
  verified for the recipient's harness, a text with that rendering is a
  suggestion and is sent; any other text stops the sending and goes back to
  the custodian. The criterion follows the rendering, not the version, which
  for Claude Code changes every few days: the field of a Claude Code agent
  counts as empty if, right after the prompt, the text is all in the dim
  attribute (`ESC[2m` … `ESC[0m`); a single character outside the dim is
  enough to stop the sending. It is rechecked with the custodian only when the
  rendering changes; the last confirmation is from 2026-11-03 on 2.1.316,
  `nixos` and `method` panes. For Codex CLI 0.163.0, confirmed by the
  custodian on 2026-10-25, the empty field shows the generic suggestion
  `Ask Codex to do anything` in dim after the `›` prompt, which a send
  overwrites; the `›` lines higher up in the pane are messages already sent
  from the history, not the field. Without verification the prudent rule
  applies: any text in the input field stops the sending. The exception is the
  reading that arrives without color codes, where a suggestion and a written
  text get confused: in that case one sends anyway. The custodian decided it on
  2026-11-08, on `danea2` (Windows) with Herdr 0.9.5 and Claude Code 2.1.319;
- an agent `blocked` has an open dialog: it is read and one goes back to the
  custodian, without approving it;
- it sends with `herdr agent prompt <pane-id> "<message>"`; on an idle agent it
  adds `--wait --until working --timeout 10000`, because the send confirmation
  does not prove that the turn started; after a timeout or an error it rereads
  state and pane before retrying, so as not to send twice;
- if the sandbox blocks the Herdr socket it asks for escalation for the single
  command needed.

## Session on another host

The custodian can open with `ssh`, in a pane of the local Herdr, an agent
session running on another host. Herdr sees the pane but does not recognize
the agent, because the local process is `ssh`: `herdr agent list` does not list
it and `herdr agent prompt` cannot be used. The pane commands remain, and the
protocol holds with these substitutions:

- the recipient is derived from `herdr pane list`, and the identity (host,
  directory, agent) is confirmed by reading the pane with `herdr pane read`;
- the input field is checked with `herdr pane read --format ansi`: the
  sequence arrives intact from the remote terminal, so the rule of the dim
  suggestion holds identically;
- the pane is not tied to the host: the custodian can close the session and
  open another one, even on a different host, in the same pane. Host and
  directory are reread from the status line before every send, not only the
  first;
- one sends with `herdr pane send-text <pane-id> "<message>"` followed by
  `herdr pane send-keys <pane-id> Enter`, and confirms the start of the turn
  with `herdr pane wait-output --match <text>`, which requires a text or an
  expression to wait for. If it does not find the text in the allotted time,
  the state is derived by rereading the pane, not by resending;
- the text crosses SSH in blocks, and a long message can stop halfway: on
  2026-11-26, from deck to Codex CLI 0.171.0 on svezia, of 3663 characters
  about 3060 arrived, as `[Pasted Content N chars]` placeholders of about 1000
  each. The message therefore stays under 1000 characters and points to the
  versioned content (nodes, files, commits) instead of transcribing it. Before
  the `Enter` the field is reread until the end of the text appears; an
  incomplete text is not sent. Clearing the field stays with the custodian,
  because the key that does it (Ctrl+C in Codex and Claude Code) closes the
  agent when the field is empty;
- the agent states are not there: there is no `working`, `blocked` or
  `--wait`. An approval dialog on the other side is not signaled and can be
  seen only by reading the pane, before sending and before considering the
  turn closed; for Claude Code the end of the turn is derived from the absence
  of `esc to interrupt`, of the spinner and of pending calls, with the input
  field empty again; waiting is a loop that rereads the pane until the
  condition holds;
- the answer is read from the pane, as in the local case.

The channel between hosts goes one way only. The remote session runs outside
the sender's Herdr: it does not see its panes and cannot write to it, so it
does not answer with a send, but leaves the answer in its own pane, where the
sender reads it. Whoever opens the `ssh` pane holds the conversation, while
the other side only answers. A sender who wants an answer asks for it in
compact form, to be read at the bottom of the pane. When reading, the long
blocks compressed by the remote harness are not expanded.

The channel also allows working on a repository that has no checkout on the
sender's host. The remote session reads, evaluates and checks in its own
checkout, with its own rules, and the sender receives the outcome without
keeping a parallel clone, which would age and duplicate authority. Questions
that serve to compare or decide are sent read-only and declare it. An act on
the remote repository stays with the remote session and its custodian.

The link crosses a host but does not move authority: the remote session keeps
the rules and delegation of its own repository and its own host. First
successful sends on 2026-11-09, from `nixos` on norvegia to a `bi` session on
svezia. On 2026-11-12, from `nixos` on deck to a session on norvegia in the
work repository, the channel was tested as access to a repository without a
local checkout: comparison of the versions with the home hosts and assessment
of the effect of an update cadence on the server.

## In the adopting repository

`CLAUDE.md` keeps a short section that points to this node and adds the local
clause: which delegations of the repository the link does not extend
(production, releases, sends, hosts, other repositories). The protocol is not
copied: it lives here and is updated once.

Connections:

- [agent](agent.md)
- [consent](consent.md)
- [claude](claude.md)
- [cognitive-system](cognitive-system.md)
- [tasks](tasks.md)
- [verdict](verdict.md)
- [agent-as-user](agent-as-user.md)
