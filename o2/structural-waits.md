---
summary: "The structural answer to two cases of 2026-12-24 in which a wait was checked by the agent's attention: a `from:` field that the commit gate maps onto the decisions touching it, an arrival written as a `probe:` wherever the channel can be queried, and the list of the remaining arrivals printed by deadlines.py, in place of a window."
cycle: dev
---

# Structural waits

## Origin

Two cases of 2026-12-24, one class
([agent as user](../kb/agent-as-user.md), «The error is a perception»):

- [method](../i1/delegation-case-method-2026-12-24.md): a wait outlived the
  decision that removed who would produce its arrival. The decision lived in
  a task, the wait in the plan, and nothing mapped one onto the other;
- [economia](../i1/delegation-case-economia-2026-12-24.md): a wait whose
  arrival named a mail thread was read on the window of new mail, and the
  reply outside the window stayed unseen for five days.

The custodian asked for a structural answer, not a rule to reread
(2026-12-24); the design below was shown and approved that day.

## Design

1. **`from:`** — an optional field of a `w` gloss naming, with the names of
   `world.md`, the actors, hosts or channels its arrival depends on
   (`from: tt-sviluppo`), proper names only: «issue» appears in 14 of the
   last 30 commits of `method` (measured 2026-12-24), `tt-sviluppo` flags the
   revision commits `0a086ad` and `d72dbe3`. `commit_gate.py before` reads them and looks
   for each name in the lines the change adds or removes, outside
   `o1/plan.md`; a match prints the wait and the file, as feedback at the
   moment of the decision. A signal, not a block. Limit: it sees only the
   decisions written in the same repository.
2. **`probe:` for queryable objects** — the canon's contract is unchanged;
   an adopter whose arrival names an object its tools can query writes a
   `probe:` and adds the type to its evaluator. For `economia`, a `thread`
   type on its read-only mail tool: an act of that repository, proposed by
   message.
3. **The list of arrivals** — `deadlines.py` prints every `w` with
   `arrival:`, its task and its arrival, so that `perceive` starts from a
   given list rather than a window. The weakest of the three: it makes
   visible what to read and leaves the reading to the agent.

Discarded: a rule in `perceive` to check the named object (a sign), and an
obligation to declare what was read under «nothing new» (a procedure, made
mostly redundant by step 3).

## Hypothesis

The gate's match on names gives few enough false positives to be read, not
skipped. Refuted if rounds or commits routinely ignore its lines, or if a
wait whose source changed in the same repository passes unflagged. Review
after some weeks of use, by 2027-02-28, on the gate output quoted in commit
bodies and on the next delegation case of the class.

## Steps

1. ~~Canon~~ done 2026-12-24: `from:` in `kb/plan.md`, «Wake-up»; the
   gate's check (`touched_waits` in `o3/commit_gate.py`); the list in
   `o3/deadlines.py`; tests in `tests/test_commit_gate.py` and
   `tests/test_deadlines.py`.
2. `from:` on the waits of `method`: none today, the plan has only `p1`,
   held by the custodian; the first `w` born here declares it.
3. ~~Message to `economia`~~ sent 2026-12-24 on the custodian's request
   (session channel, message 36): the `thread` probe type on its read-only
   mail tool, an act of that repository; `from:` and the list of arrivals
   available with `/method`. The issue it had drafted was not opened, and it
   marked its case acquired (`1d3ae0b`). `economia` built the evaluator the same
   day (`economia` `4bccf0b`, read here: `o3/probe.py` with the single type
   `thread`, tests, a wait of its plan now a `probe:`, run first in its
   `perceive`).

## Completion criterion

Steps 1-3 done, and the review of the hypothesis read on real use.

Connections:

- [agent as user](../kb/agent-as-user.md)
- [plan](../kb/plan.md)
