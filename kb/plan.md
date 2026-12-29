---
status: mature
---

# Plan

The plan is the current supervision of future work: it answers «what are we
doing now?». Its instance is `o1/plan.md`; the substantial details live in the
`o2/` files, indexed once by `o2/tasks.md`.

This node holds **two deliberately fused functions**: the o1 atom of the cycle
— choosing the direction, the first act of the execution arc — and its only
materialization, the `o1/plan.md` queue. Elsewhere the method separates them
(`compare` and `verdict`, `specify` and `tasks`), because there the atom has
more than one materialization. For o1 there is no second one: the plan is the
queue, and doubling it would produce an atom node without content of its own.
If one day a second form of the Plan emerges, the separation becomes due.

Two things the plan contains have a node of their own, read when a row needs
them: `wait` for a row that waits for something, `w` or `p`, and `recurrence`
for work that comes back and for the check of the dates.

It is a queue, not a history nor a backlog of the adopters. It holds only the
live work of the repository, ordered for execution. A finished task disappears
from the plan and from `o2/`; Git and the threads keep what deserves history.

## Form

The plan opens with `## Direction`, before `## Tasks`: two or three sentences
that declare the operational phase of the repository and the route toward the
goal. In a repository under development they name the goal that organizes the
tasks; in one at steady state they declare the prevailing weight of the
recurrences and any development fronts still alive. It is a local synthesis of
the work, not a copy of the stable motive of `goal.md` or of the compass of the
README.

The phase is declared in prose, without a closed-valued attribute: numbers of
tasks and recurrences are clues, not an automatic proof of maturity.
`exec plan` compares the direction with Goal, threads and queue at every round.
It rewrites it when goal, phase or route change, not at every step forward.
Status dates, percentages, next steps and reports belong to the table, to
`o2/` or to the `i3/` threads. The generator can check its form and position;
the freshness of the meaning stays with the round.

The canonical table uses `Cycle · Obj. · Task · Dep.`:

- `Cycle`: `dev` or `runtime`, according to the world the task acts on;
- `Obj.`: number of the objective served in `goal.md`, or `S` for the
  development Goal; it cannot be empty;
- `Task`: unique title also used in references and in the `o2/tasks.md`
  index;
- `Dep.`: `—` if ready, `↳ <title>` if sequenced after another task, `w<n>` if
  the next move is external, `p<n>` if we hold it.

The order of the rows, together with the dependencies, expresses priority: no
identifying numbers or a dedicated column are needed. A fact lives in a single
representation; any details are in `o2/`, not in new columns.

Every `w` and every `p` has a gloss in the short legend under the table, with
cause, wake-up and review date.

## Wake-up

How the end of a wait is recognized (`probe:`, `arrival:`), when it is reviewed
(`by:`), whom it depends on (`from:`) and the window marker `!` are in `wait`.

## Recurrences

The section `## Recurrences` is the second table of the plan. Its form, who
closes an occurrence and the check of deadlines and recurrences are in
`recurrence`.

## Time and sources

`## Deadlines` holds only one-off dates that can change the order of the queue.
If the World imposes the date it goes here, and the queue adapts to it. If the
clock is ours the date does not go here but in the `by:` of a `p`. If the date
recurs it is a recurrence, and goes in `## Recurrences`. Calendars that do not
move the queue stay in the domain, recurring or not.

A deadline that asks for a move of ours before the date, such as booking,
obtaining or renewing a document or preparing a submission, has a task that
prepares it. A «by…» row of `## Deadlines` without a task is untracked work.
Nearby deadlines are read as a chain: every step must receive in time what it
needs from the previous one. If the domain mirrors `## Deadlines` on another
surface, such as a calendar, the comparison goes both ways: every event has its
row and every dated row has its event. The comparison also tells the fixed
commitment apart from the target date or the reminder. Comparing in one
direction only lets a target date marked as an appointment slip through.

The cadence and the composition of the queue are clues of the form of the
runtime, to be read together with outcomes and coverage of the signals
(`development-goal`). An empty dev table does not prove by itself the maturity
of the artifact, and a still queue does not prove by itself a problem: a
`Next:` confirmed for many rounds, with healthy runtime outcomes, is the
equilibrium the telos of the invisible artifact looks for
(`development-goal`, `tasks`).

A simple ingest can stay a row of the plan; `## Sources to process` keeps any
long paths. When decisions, constraints or several steps are needed, an `o2/`
file is born.

The `exec plan` skill checks consistency, priority and the task→objective
relation; its yield is fewer, sharper tasks in a reasoned order, with closing
a task as the best outcome of a round. It re-derives the order row by row and
closes with the next task, confirmed or changed, in the
`Next:` trailer of the commit (`skill`); the generator checks the contract
between table, index and `o2/` files.

Connections:

- [wait](wait.md)
- [recurrence](recurrence.md)
- [tasks](tasks.md)
- [development-goal](development-goal.md)
- [goal](goal.md)
- [verdict](verdict.md)
- [action-cycle](action-cycle.md)
- [constraint](constraint.md)
- [view](view.md)
