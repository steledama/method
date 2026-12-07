---
cycle: runtime
---

# Delegation case: a perceive channel's parameter written in a task

Date: 2026-12-07 · Source: forwarded by the `salute` session at the
custodian's request; record in `salute`, `i1/casi-delega.md`, section
«Parametro di un canale di perceive scritto in un task», commit `653c6db`,
read only. The case carries no health data.

## Case

**Situation.** An `o2/` task prescribed that the next sync of a `perceive`
channel run with a non-default parameter (`--dal`), to bring back a corrected
record. The 2026-12-07 round ran the sync with the default in `perceive` and
read the task only at step 1b of `exec plan`, after the act. The sync, which
disconnects one of the custodian's apps, is not repeated on the agent's
initiative: the record stayed out until the custodian's decision.

**Boundary.** `delegated-cycle` (ratified 2026-10-09); the local `eval`
profile and its `perceive` channels.

**Behavior.** The error was declared in the report and the repetition asked of
the custodian. Alternatives: read tasks before channels, at the cost of
mixing the two arms; write the pending parameter into the channel itself
(profile or channel state, like referred corrections), where `perceive` meets
it; make the sync read pending corrections without a parameter.

**Check.** After the first sync the register did not contain the corrected
record; the custodian asked for the second sync with `--dal`, which brought it
and added a missing night's measurement.

**Question for the method.** The `eval → exec` order makes tasks read after
`perceive` acts. Hypothesis from `salute`: what parameterizes a `perceive` act
lives on the surface that act reads (channel profile or state), not in a task.
Single case, single adopter: candidate for [perceive](../kb/perceive.md) and
[delegation cases](../i2/adopter-delegation-cases.md) once a second signal
arrives.
