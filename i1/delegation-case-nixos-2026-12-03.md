---
cycle: dev
---

# Delegation case: a register's gate lost by a fork that did not write it

From `nixos`, forwarded on 2026-12-03 with the report of the canonical skills
pilot; the local capture is `nixos` `i1/method-gate-di-conferma.md`.

- **Situation**: `/method` started by the custodian on `deck` for
  `9569d3f..0aa52d7`, one commit (step 1b of `exec plan`). The local fork of
  `/method` asked to present the classification before the changes and to
  apply with judgment.
- **Boundary**: `nixos`'s `autonomy.md`, section on the delegated cycle, keeps
  the confirmation gate of `/method`'s adoption. The fork did not restate it
  and did not say to stop after the classification; the canonical protocol
  does («Apply direct changes only after explicit confirmation»).
- **Behavior**: the agent presented the classification and, in the same turn,
  adapted the `exec` fork and moved the marker without a commit. Alternative:
  stop after the classification, as the register wanted.
- **Check**: fact. The custodian then ran `/commit`, which ratified the change
  (`nixos` `6c0800c`, `Autonomy: agreed`); the agent declared the error later
  in the session.
- **Question for the method**: a gate that lives only in the register is lost
  when the skill describes the procedure without stopping. The canonical
  protocol writes this one; still to observe is whether a protocol that cites
  the registers by role is enough to trigger the stops a local register adds.
