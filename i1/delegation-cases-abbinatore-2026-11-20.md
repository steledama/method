---
cycle: runtime
---

# Delegation cases: moving abbinatore to `svezia`

Date: 2026-11-20 · Source: `abbinatore` `i1/casi-delega-2026-11-20.md` at
`4038a16`, read in the `~/abbinatore` checkout, and the `abbinatore` session's
forwarding through the session channel at the custodian's request. Situations, behavior and checks
are reported by the adopter's agent; the `bi` session and the custodian appear
as reported. In the source repo the cases remain marked for forwarding until
recorded as acquired by `method`.

## Context

Moving abbinatore from AWS to `svezia`, conducted interactively by the
custodian with the `bi` and `nixos` sessions connected through the session channel. First
forwarded delegation cases from `abbinatore`, an adopter since 2026-11-16.
Case 1, a sampled check reported as complete, was consumed on 2026-11-30 into
`kb/agent.md` and `kb/interpret.md` ([delegable
reconstruction](../i3/delegable-reconstruction.md)); its text is in Git.

## Case 2: two sessions waiting for each other

**Case.** `bi` sent abbinatore a session message, requested a reply at the bottom
of the pane and remained in the tool's wait on abbinatore's pane. To avoid
interrupting `bi` mid-turn, abbinatore used the same wait for `bi` to
become idle. The custodian broke a deadlock of several minutes by suggesting
they were waiting for each other: abbinatore ended its turn with the reply at
the bottom of its own pane, which `bi` read. Sending anyway was rejected: it
would have queued the message behind the custodian's text already in `bi`'s
input field.

**Adopter's question.** In [group-communication](../kb/group-communication.md),
read a `working` recipient's pane before waiting; if it is waiting for the
sender, leave the reply in one's own pane and end the turn.

**Facts alongside the case.**

- The local `session-messaging` protocol does not name a `working` recipient:
  it covers idle (`--wait --until working`) and `blocked`. Waiting for idle was
  the agent's choice, not a written rule.
- Replying at the bottom of the pane is already the inter-host channel form
  («Session on another host»), where the remote session cannot send: `bi` used
  it between two local sessions, and the node does not say it applies there.
- First deadlock reported on the channel: one case only.
