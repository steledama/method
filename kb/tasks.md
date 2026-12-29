---
status: mature
---

# Tasks

`o2/` holds the specification of the open tasks that need more context than
the row in `o1/plan.md`. The plan decides what comes first; the task file makes
visible expected result, real resources, constraints and success check. It is
temporary operational memory, not permanent knowledge.

Every file has a row in the plan and an entry in the single `o2/tasks.md`
index. The generator checks this correspondence. The minimal frontmatter is:

```yaml
---
summary: "Expected result in one sentence."
cycle: dev
---
```

`cycle` is `dev` or `runtime`. A task with a proposal waiting for the
custodian adds `decide: "The question in one sentence."`; the field is removed
when the custodian decides, and the home of the view lists the tasks that have
it (`kb/view-publishing.md`). There is no `status`: the existence of the file
indicates that the task is open; priority and dependency live in the plan. The
body describes the current state of the work, it does not accumulate session
journals.

At closing, stable content and decisions go up into the KB or the threads;
row, index and file are removed together, and with them every reference the
repository keeps to the task: the `w`/`p` gloss of the legend and the entries
of the domain registers that name it by title or path. A remaining reference is
old data that a round reads as alive. Markdown links to the removed file are
flagged by the KB audit, the legend by the plan's contract. Only the adopter
knows its domain registers, and declares them in its own closing procedure
and, where it can, checks them with a tool of its own (`nixos`, `df6af83`:
entry of the maintenance register still there six days after its task left the
plan). Before deleting operational copies in the World one checks that they
have lost autonomous meaning and that explicit target and authority exist.

Only tasks of custody of the method enter the `method` repository. The
punctual checks of an adopter arise in its own `o2/` and come back here only
when they produce a portable rule.

The `exec specify` skill assesses the internal quality of the tasks;
`exec plan` checks their presence, order and dependencies.

## Task and round

The recurring round administers the artifact: it runs the runtime, works
through the recurring queues of the domain, perceives and gives the verdicts.
What repeats belongs to the round, not to a task, and in the plan it lives in
the `## Recurrences` section (`recurrence`). The task is
extraordinary: one-off, it improves the artifact or brings a matter of the
domain to completion, and asks for decisions, deep dives or clarifications that
are taken with the custodian.

The round plans the tasks but does not execute them: a row of the plan does not
by itself authorize an act of the domain. A new piece of news, such as an
answer, a datum or a verdict, translates into planning: the round corrects a
piece of information in the task, updates its specification, changes its
priority and dependencies, closes a wait or a consumed task, creates a new one
or deletes a superseded one. If the notary's answer about the sale of a
property arrives by email, the round updates the specification of the sale
task and closes the wait, but does not answer the notary. The implementation,
the development and the acts on the World that the task prepares are carried
out when the custodian asks for the task, except those the autonomy register
assigns to the round.

What moves the planning is a verdict that a piece of news has moved
(`action-cycle`, «Go up before going down»). A still plan without new news is
the equilibrium, not a gap. An observation that the domain data already keeps
is not news to note in the task (`source-of-truth`, `pace-layering`). A choice
that belongs to the custodian is born in the task with the `decide:` field.

The equilibrium, however, is established on the wide window, not on the delta.
The round starts cold and looks above all at what came in since the last
round, so every round can do its own piece well while the whole misses what
repeats, what is still and what expires in weeks. That is why every round also
rereads a window wider than the delta:

- every live task, reread in full with the keys the round has just gathered
  (captures, readings, verdicts, objectives): the handoffs go from the
  verdicts to the tasks they noticed, and only the rereading crosses each
  task with each key. It costs tokens on every round, and it is the only
  way to see whether the whole queue still holds (custodian, 2026-12-03);
- the reports of the recent rounds, because a finding that comes back
  identical in several rounds without outcome is a ritual postponement: it
  becomes a step of a task, a rule or a signal to the custodian in the report;
- the custodian's decisions that have been still for days;
- the chain of nearby deadlines, read as a sequence;
- the series of the signals an objective declares, against the threshold,
  instead of the single day.

A `Next:` confirmed with healthy outcomes stays the equilibrium; a repeated
finding without outcome is not. The case that showed it: in `salute`, over
eight consecutive rounds, a blood test taken as booked was not, a decision of
the custodian stayed still for six days without being signaled and the days
without practice were seen one at a time (fork of `exec`, `dc60e47`).

Connections:

- [plan](plan.md)
- [recurrence](recurrence.md)
- [specify](specify.md)
- [perform](perform.md)
- [verdict](verdict.md)
- [world](world.md)
- [knowledge-base](knowledge-base.md)
- [view](view.md)
- [view-publishing](view-publishing.md)
- [source-of-truth](source-of-truth.md)
- [pace-layering](pace-layering.md)
- [action-cycle](action-cycle.md)
