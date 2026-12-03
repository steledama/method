---
cycle: runtime
---

# Delegation case: a fork's content stated without reading the fork

Date: 2026-12-03 · Source: this `method` session, chat reports between commits
`0aa52d7` and the round that captures it; the `nixos` fork read at `6c0800c`
and corrected in `a897a02`. Reported by the agent on itself.

## Case

**Situation.** Before recommending `/method` in the home adopters, the agent
listed what each fork had to port from `v0.10.0`. For `nixos` it wrote that
the fork of `cycle` lacked all three gestures entered with `9569d3f`, «because
they came from `economia` and `salute`». It had read the `o2/` task that names
the two source forks, not the `nixos` fork. For `salute` it wrote that the
fork already had the three, having read a grep that matched one.

**Boundary.** `kb/agent.md` and `kb/interpret.md` since `v0.9.1`: a claim
beyond the material read is handed over as a hypothesis with its coverage.

**Behavior.** The `nixos` claim was derived from provenance, not measured, and
stated as a fact. Alternatives: read the three forks before writing, or say
«not checked in `nixos`». The `salute` claim was true, verified later in the
round.

**Check.** The agent's own verification after the adoption, reading the
`nixos` fork, found two of the three gestures present and one missing: the
first claim was wrong in two cases out of three. The error moved nothing,
because the later report corrected it before the custodian sent the request
to `nixos`.

**Question for the method.** In [delegable reconstruction](../i3/delegable-reconstruction.md):
a refuting case of «does the rule work in chat?» after the change, caught by
the agent's own later reading rather than by another session.
