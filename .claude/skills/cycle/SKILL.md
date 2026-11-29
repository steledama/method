---
description: The joint cycle — cycle — a full round of the action cycle, eval all → exec all → commit, in session
user-invocable: true
metadata:
  composes: eval exec commit
---

Perform a full round of the action cycle: `eval all`, then `exec all`, then
`/commit`, invoking the repository's `eval`, `exec` and `commit` skills. It is
the **joint cycle** of [`autonomy.md`](../../../autonomy.md): truth before
priorities, priorities before the commit. The skill adds no stages or
judgments: it is the composite (`kb/skill-composition.md`), it decides order
and conditions and passes to `/commit` the outcomes of `eval` and `exec`,
which stay distinct and countable in the `Outcomes:` trailer (cf.
`kb/skill.md`, `kb/action-cycle.md`). This is the canonical copy: the adopters
fork it and parametrize it on their own domain.

The custodian starts the cycle in session, within `delegated-cycle`; the rules
of the session and the points reserved by `delegation-boundary` still apply.

- Invoke `eval all` and `exec all` with the Skill tool: reading their
  `SKILL.md` does not count as an invocation. On a harness without a Skill
  tool, like Codex, the reading indicated by the wrapper counts.
- A stage the round does not perform with its minimum is declared: it stays
  out of `Outcomes:` and the reason goes in the report.
- A domain procedure at the center of the round lives inside the stages, not
  in their place: read-only diagnosis is a channel of `perceive`, acts live in
  `perform`, after `compare` and `plan`, so that the verdict can still stop
  them (`nixos` round of 2026-11-08).
- The final report gives the outcomes of the stages, the next task and the
  points to signal to the custodian.
