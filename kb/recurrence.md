---
status: mature
---

# Recurrence

A recurrence is work that comes back. It answers «what returns, and has it been
done?». A task closes and disappears; a completed recurrence is rewritten with
the next date. This is the criterion: the row that, once the thing is done,
would come back is neither a task nor a deadline, and goes in `## Recurrences`,
the section of `o1/plan.md` that follows the task table. It holds for a daily
timer, a monthly check or a yearly obligation, with our clock or the World's.

Kept elsewhere, a recurrence costs in two ways. As an eternal `p` it is a task
that declares it will not close and occupies the queue (the yearly test of the
`nixos` seed). As a task redone at every occurrence it disappears between one
and the next (closed the 730 tax return of 2026, in the `economia` plan nothing
was left to recall the next one).

## Form

```markdown
| Next          | Cadence | Executor  | Obj. | Recurrence                 |
| ------------- | ------- | --------- | ---- | -------------------------- |
| config        | daily   | scheduler | 1    | [Check](procedure)         |
| 2027-11       | yearly  | session   | 2    | [Seed test](procedure)     |
| 2027-03       | yearly  | task      | 1    | [Tax return](procedure)    |
| by 2027-08-10 | yearly  | session   | 1    | [Car insurance](procedure) |
```

A scheduled recurrence points to the configuration, the source of the time,
without duplicating it in the plan. Actual execution is checked in the logs.

- `Next` is the next move, not the event: a day or the month alone, which
  counts as its last day. The bare date is our clock, `by` a term imposed by
  the World, `config` says that the clock belongs to a scheduler: the source of
  truth is the versioned config and the row does not replicate every next
  date. A marker of indicative date is not needed, and must not be introduced:
  the `~` spelling in `economia`, rewritten as `\~` in the file, hid from the
  check the rows that carried it;
- `Cadence` is one of `daily`, `weekly`, `monthly`, `quarterly`,
  `semiannual`, `yearly`, `biennial`. A new one enters when the case
  presents itself, because the check must know how to convert it into an
  interval;
- `Executor` says who closes the occurrence: `scheduler`, `round`, `session`
  (the «us» of the `p` in `wait`, custodian with agent) or `task`. It describes
  and does not authorize: the permission lives in the autonomy register, and a
  row of the plan never becomes a command. If the round performs only a part of
  the occurrence, the executor stays whoever closes it;
- `Obj.` holds as in the task table and cannot be empty: a recurrence never ends
  by itself, so it is the one that most needs to declare what it serves;
- `Recurrence` is the title with the link to the procedure: a row without a
  procedure is a finding, like an `by` without a task.

The table does not take prose. The procedure lives where it would live anyway,
in a skill, in `o3/` or in a `kb/` node, never in `o2/`, which is made of work
that ends. The procedure also declares where the trace of a completed
occurrence goes, usually `i1/` or the thread that consumes it. When the
portions of the World multiply, like the branches of a maintenance, the
cadences per entity live in declarative configuration next to the skill and the
plan keeps a single row.

Advancing `Next` is the act that closes the occurrence, in the same commit
as its trace. The last outcome therefore is not needed in the row: a past date
means not done, without having to tell a skipped thing from a forgotten row.

`Executor` also distinguishes the recurrences that are exhausted in one
session from those with preparatory moves. If the occurrence asks for waits or
decisions beyond one session, like the tax return, it is `task`: `Next` is
the day one starts and at that date `exec plan` opens an ordinary task, which
closes and disappears like any other. The term of that occurrence goes in
`## Deadlines` with its task, like every appointment set for an occurrence. The
row advances when the task is opened, because from then on the task and the
deadline are what to watch. A `task` row therefore carries no `by`.

`exec plan` opens the tasks of the `task` rows and signals to the custodian in
the report the `session` rows that are due. The `round` rows are performed by
`exec perform`, if the autonomy register assigns them. A recurrence is not a
candidate for `Next:`, which stays for the tasks. `eval compare` judges
those skipped several times and those that for many occurrences produce
nothing, candidates for a lower cadence or for removal: the relevance review is
the occurrence itself, so the row carries no `by:`.

The section is a second table of the plan: the parser of a fork that reads
every table as the task table must be adapted before adding it. `build.py
--check` verifies its form.

## Check of deadlines and recurrences

The check is a tool of the canon, `o3/deadlines.py`, that an adopter launches
from its own repository with the `method` checkout, like the `/commit` gate: a
tool per repository would end up reading the same grammar in different ways,
as happened to the `by:` with the month alone. The local profile
`o3/deadlines.toml` is optional and concerns only the form of the
`## Deadlines` rows: markers of closed rows; dates are ISO. States,
exit code and the ban on silent discards are not configurable. Local tools
stay with the domain entries, like the branches of a maintenance.

The check merges the two sections into a single chronological chain and gives
every row of `## Recurrences` a state: `due` from the date reached,
`skipped` when the date plus one cadence has also passed, that is
when a whole occurrence has been lost, with the number of lost occurrences.
There only a past `by` counts as expired: our past clock is printed without
touching the exit code, like a `by:`. In `## Deadlines` every past date counts
as expired, because the section holds only dates imposed by the World; a past
appointment is removed from the plan. The `config` rows have no date to
compare: if a round is missing the scheduler's logs say so, and they are a
channel of `perceive`.

A date of ours that must stay visible lives in the `by:`, not in
`## Deadlines`: a `by:` within the 45-day window enters the chain as an
upcoming review, without counting as a deadline and without touching the exit
code. If the day matters, the `by:` carries it written: with the month alone
the last day counts.

It is a signal, not a gate: it exits with 1 if there is an expired item, with 2
if it cannot read plan or profile, and it does not enter the commit checks.
`exec plan` and `eval compare` launch it.

The check never discards silently. Every entry of `## Deadlines` or of
`## Recurrences` is an interpreted date or a form finding, with the text of the
row, which like the other findings does not touch the exit code. It is the
class of the `economia` failure, where 8 rows were invisible without any
signal (2026-11-08). An entry of `## Deadlines` starts with the date, ISO with
the day or the month alone, possibly in bold and preceded by `by`, and a
`—` or a `→` separates it from the text.

Connections:

- [plan](plan.md)
- [wait](wait.md)
- [tasks](tasks.md)
- [skill](skill.md)
- [perceive](perceive.md)
- [perform](perform.md)
- [verdict](verdict.md)
- [view](view.md)
