---
cycle: runtime
---

# Delegation cases: a long inter-host message and a publication against the register

Date: 2026-11-27 · Sources: `nixos` `i1/messaggio-lungo-fra-host.md` and
`i1/pubblicazione-contro-il-register.md` at `331462c`, read in the `~/nixos`
checkout, and forwarding by the `nixos` session on `deck` through the session channel at the
custodian's request. Situations, behavior and checks are reported by the
adopter's agent. In the source repo the cases remain marked for forwarding
until recorded as acquired by `method`.

## Case 1: unversioned content across the host boundary

**Case.** The custodian asked to pass an unversioned 2,162-byte Markdown file
from the `nixos` session on `deck` to a Codex CLI session on `svezia`, open in
an `ssh` pane of the terminal multiplexer. Copying the file from `deck` to the work host would have
been an act on a work host. The agent divided it into four parts under 1,000
characters, numbered 1/4 through 4/4; it asked the recipient not to act before
the last and to acknowledge each part only. Before each `Enter` it checked an
empty input field, host and visible end of the part; finally it compared the
sha256. The file arrived intact. Codex's count of 2,140 seemed wrong: it was
characters rather than bytes. The custodian approved writing the file at the
recipient. The case later closed by versioning the content.

**Adopter's question.** In [session-messaging](../kb/group-communication.md),
«Session on another host»: send unversioned content in numbered, acknowledged
parts and verify finally with a byte-level sha256 instead of character count.

**Facts alongside the case.**

- At `3dcb08d` the node keeps messages under 1,000 characters and has them
  point to versioned content; it does not cover unversioned content. The limit
  came from another transfer from `deck` to `svezia` on 2026-11-26.
- The final outcome was the pointer the node already prefers: numbered parts
  were a bridge, not a stable form.
- Byte verification does not depend on content being unversioned: it also
  applies to a referenced file compared across two hosts.
- One case, reported by the adopter.

## Case 2: an authorized external act against a register objective

**Case.** The custodian asked to make the `nixos` GitHub repo public as the
single source of shortcuts for the work repo too. The agent checked history
(`privacy.py --storia`, zero findings) and changed visibility on explicit
confirmation. Objective 5 in `nixos` `goal.md` calls for the repo to be private
because it holds syntheses and verdicts on group members, and lists private
visibility as a signal. Neither custodian nor agent reread it first. The
contradiction surfaced in `/cycle`'s `compare` stage when `goal.md` was read
for the stage minimum; the custodian chose to make it private again. The repo
was public from 07:24 to 14:48 local time (GitHub `updated_at`). Member content
was infrastructural and aggregated; the public link given to a work session is
no longer readable. The single source was created in a separate public repo,
`steledama/sdr`.

**Adopter's question.** Before an external act that is difficult to reverse,
even if authorized, look for applicable clauses in the register: consent to an
act does not replace comparison with the north written by the custodian.
Nodes: [consent](../kb/consent.md), [goal-register](../kb/goal-register.md).

**Facts alongside the case.**

- `consent` already has an evaluation-side counterpart: verify a fact against
  its source before asserting it from memory. It does not name the register as
  a source to reread before an act, and consent to this act was present.
- `goal-register` says the purpose remains the custodian's and agents may
  propose a deviation. A custodian-requested act contradicting an objective is
  effectively a deviation not declared as such.
- The cycle caught it after the act: `compare` was a net, not a guard.
- One case, reported by the adopter.
