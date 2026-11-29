---
cycle: runtime
---

# Delegation cases: moving abbinatore to `svezia`

Date: 2026-11-20 · Source: `abbinatore` `i1/casi-delega-2026-11-20.md` at
`4038a16`, read in the `~/abbinatore` checkout, and the `abbinatore` session's
Herdr forwarding at the custodian's request. Situations, behavior and checks
are reported by the adopter's agent; the `bi` session and the custodian appear
as reported. In the source repo the cases remain marked for forwarding until
recorded as acquired by `method`.

## Context

Moving abbinatore from AWS to `svezia`, conducted interactively by the
custodian with the `bi` and `nixos` sessions connected through Herdr. First
forwarded delegation cases from `abbinatore`, an adopter since 2026-11-16.

## Case 1: a partial check presented as complete

**Case.** Before authorizing `bi` on `ABBINATORE_EXPORT_DIR` (a decision
reserved to the custodian), the agent compared the November 9 files on
`ttadmin.it` with the export generated from the dump. It read the first diff
lines, counted 19 changed lines and reported that all 19 only added PC 311 W.
`bi` repeated the comparison per item: 11 of 19 lines also added other models,
up to 27. The custodian suspended approval; the agent cross-checked all 19
items against the activity register and found a consistent match or November 11
copy for each; only then was approval given. The error caused no act.

**Adopter's question.** «Only», «all» and «none» in a sampled comparison are
generalizations: `interpret` could treat them like «therefore».

**Facts alongside the case.**

- [interpret](../kb/interpret.md) already looks for generalizations from a few
  cases written as facts, but only in what a round writes or touches: tasks,
  threads and commit messages. This case was a chat report to the custodian and
  another session, outside that surface and outside a round.
- Another session's cross-check caught it, not a rule: one case only.

## Case 2: two Herdr sessions waiting for each other

**Case.** `bi` sent abbinatore a Herdr message, requested a reply at the bottom
of the pane and remained in `herdr agent wait` on abbinatore's pane. To avoid
interrupting `bi` mid-turn, abbinatore used `herdr agent wait` for `bi` to
become idle. The custodian broke a deadlock of several minutes by suggesting
they were waiting for each other: abbinatore ended its turn with the reply at
the bottom of its own pane, which `bi` read. Sending anyway was rejected: it
would have queued the message behind the custodian's text already in `bi`'s
input field.

**Adopter's question.** In [session-messaging](../kb/session-messaging.md),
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
