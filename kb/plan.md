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

The node is read in layers. «Form» is enough for a plan made only of tasks that
are ready or in sequence. «Wake-up» and «Window waits» are needed when a row
waits for something, `w` or `p`. «Recurrences» and «Check of deadlines and
recurrences» are needed when a row comes back or carries a date. «Time and
sources» says which date goes into which section.

It is a queue, not a history nor a backlog of the adopters. It holds only the
live work of the repository, ordered for execution. A finished task disappears
from the plan and from `o2/`; Git and the threads keep what deserves history.

## Form

The plan opens with `## Direzione`, before `## Task`: two or three sentences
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

The canonical table uses `Ciclo · Ob. · Task · Dip.` (in an English
repository `Cycle · Obj. · Task · Dep.`):

- `Ciclo`: `dev` or `runtime`, according to the world the task acts on;
- `Ob.`: number of the objective served in `goal.md`, or `S` for the
  development Goal; it cannot be empty;
- `Task`: unique title also used in references and in the `o2/tasks.md`
  index;
- `Dip.`: `—` if ready, `↳ <title>` if sequenced after another task, `w<n>` if
  the next move is external, `p<n>` if we hold it.

The order of the rows, together with the dependencies, expresses priority: no
identifying numbers or a dedicated column are needed. A fact lives in a single
representation; any details are in `o2/`, not in new columns.

Waits and pauses carry an index (`w1`, `p2`) that ties them to a short legend
under the table: the letter says who keeps the time — the world or us — and the
number is the address of the gloss. The index belongs to the wait, not to the
row: it is born with the first free number of its letter and stays unchanged as
long as the wait lives, however the row moves in the table; once the wait is
closed, the number becomes free again (with `p1`, `p2`, `p4` taken the next
pause is `p3`). A wait that changes letter takes the first free number of the
new one. So a reference in a commit or between sessions stays true as long as
the wait is open, while renumbering in table order would rename intact rows.
The legend follows the order of the numbers, declares cause and wake-up
condition and does not become a second journal. Indexes and glosses
correspond: a gloss without the row that carries its index in `Dip.` is the
remainder of a closed wait or of a task that left the plan, and must be
removed. An index without a gloss is a wait without a cause. `build.py
--check` flags both.

The letter is decided by who makes the next move, not by how much work is
left. A task with the code applied that waits for a real occurrence to
validate itself is `w`, even if it will then be up to us to check it: keeping
it `p` leaves it at the top and the rounds confirm it as next without there
being a move to make. That is why every `w` names the **signal** that reopens
it and how to recognize it («Wake-up»). The round looks for it; if it finds it,
the dependency dissolves, the row goes back up among the ready ones and the
`Prossimo:` changes with that signal as cause.

The «us» of the `p` is the custodian with the agent: a wait held by the
custodian, by the agent or by both is a `p`, because cognition is shared. The
agent asks for a rethink when a `p` does not make sense to it, otherwise it
stays still. A composite wait takes the letter of the first expected move, and
the alternative wake-up stays in the gloss.

## Wake-up

The gloss of a `w` declares how the wake-up is recognized, in one of two
forms:

- `probe:` a deterministic check, that is a thing to query and a condition,
  that a tool evaluates without the model (`probe: nixpkgs naps2 >= 8.6.0`).
  Beyond the cadence of the tool the arrival cannot slip by;
- `arrival:` the expected fact and the channel it comes from: email, journal,
  session, a log, a round (`arrival: esito della seduta, via diario o
sessione`). The round recognizes it by comparing the incoming facts with the
  arrival `w`s. If the channel goes through the custodian, the round cannot
  notice it by itself. If instead the round does not read the channel because
  it lacks a permission or a tool, such as a mailbox in which it writes drafts
  but does not read the replies, the blindness is a gap to propose
  (`agent-as-user`), not a `by:` to renew.

An arrival can cover the wait only in part. When the `w` waits for the answer
to a request of ours, whoever recognizes the arrival compares its content with
what the request asked, read from the message sent or from the gloss, which
keeps it reachable for this reason. Every uncovered part comes out explicitly:
it stays in the `arrival:` of the `w`, becomes a move of ours (a `p` or a
`decidere:`) or falls with the reason written, and the partial arrival is
signaled to the custodian in the report. An answer that dissolves the wait
without this comparison takes off the radar precisely the questions left open,
often the substantial ones (`economia` round, 2026-11-06: to a three-point
request the notary answers with only the list of documents, the wait closes
and the custodian recovers the two substantial points the next day).

Every `w` and every `p` also carries `by:`, the review date (`by: 2026-11-04`,
or the month alone, which counts as its last day). On a `w` that arrives from a
channel not read by the round it is a reminder deadline: past the date the
silence is the signal. Otherwise it is a relevance review, because the probe
guarantees that the arrival does not slip by, not that waiting for it still
makes sense. On a `p` it is the date by which we ask ourselves whether we still
keep it, and the question can involve the whole task.

When the term expires there are three outcomes: send a reminder (for a `p`,
resume), reclassify, or renew the `by:` with the reason in the gloss. Renewal
without a reason is the ritual postponement the term serves to prevent. The
reminder is an outward act and asks for the authority for that act: the
delegation of the cycle alone does not give it.

Terms are not deadlines: they are not in `## Scadenze` and do not count as
expired, but they enter the deadline check as review rows. The `!` stays
orthogonal: it says how much the wait costs, not how the wake-up is
recognized.

The canon fixes the contract of the probe (deterministic, boolean, without the
model) and not its syntax. The condition lives in the gloss, written in the
closed vocabulary of the tool that evaluates it: the types it knows, such as an
issue, a version in a package repository, a log line. The interpreter lives in
`o3/`, the cadence in the adopter's config. So the probe is born and dies with
its wait, and a row of the plan never becomes a command: the tool executes only
the types it knows, and the cycle stays with the tool's permission. A tool that
checks the waits takes only the `w`s with `probe:` and brings up the rows with
an expired `by:`.

A wait that no type of the vocabulary can query declares `arrival:` and
`perceive` recognizes it: a new type enters the tool only when the case
repeats. The legend is prose, and the formatter can wrap inside a condition:
whoever extracts `probe:` and `by:` first joins the continuation lines of the
gloss.

## Window waits

`Dip.` says what a task depends on, not how the cost of delay behaves, and
there are three different behaviors. The **flat** wait costs nothing: the
option stays identical. The **costly** wait costs increasingly but stays open
and can be recovered by paying — interest, penalties, voluntary corrections.
The **window** wait does not make the thing more expensive: it can make it
impossible.

The first two are already governed, because `## Scadenze` and `## Ricorrenze`
hold everything that has a date. The third is invisible by construction: its
characteristic is precisely not having one — a capacity to act that can fail, a
counterpart that can leave the scene, someone else's fact that cannot be
dated. No check that reasons by temporal distance will find it.

That is why the index can carry an appended `!` (`w2!`): the option can close
and not reopen. It means **perishable, not urgent**, and the distinction must
be held firm because it inverts the normal reading of the queue: a window can
have months ahead and still deserve watching, while a deadline already past can
legitimately stay waiting.

One marks what has a closure **without a calculable date** and on which there is
not yet a move on the agenda. If a date exists — a statute of limitations, a
forfeiture term — the place is `## Scadenze`, and marking it here would dilute
the signal: rarity is what makes it work.

The opposite direction holds too, and it is the outcome the marker must
provoke: as soon as the action that guards the window is put on the agenda,
**the date replaces the marker**, which is removed. The `!` serves as long as
one waits, and stopping waiting is the right way to make it disappear. A plan
in which it does not appear because every window has been put on the agenda is
a healthy plan, not a plan that forgot the mechanism.

The gloss of a `!` declares two things beyond cause and wake-up: **what closes
the window** and **what remains if it closes**. The second field is the one
that counts. Writing the fallback with its cost turns an anxiety into a
decision: one can choose to risk a window, one cannot choose it without knowing
what comes after.

The deadline check (`o3/deadlines.py`, cf. «Check of deadlines and
recurrences») brings up the marked rows at every run, without a distance
condition, without counting them as expired.

## Recurrences

A task closes and disappears, a completed recurrence is rewritten with the next
date. This is the criterion: the row that, once the thing is done, would come
back is neither a task nor a deadline and goes in `## Ricorrenze`, the section
of the plan that follows the task table. It holds for a daily timer, a monthly
check or a yearly obligation, with our clock or the World's.

Elsewhere it costs in two ways. As an eternal `p` it is a task that declares it
will not close and occupies the queue (the yearly test of the `nixos` seed). As
a task redone at every occurrence it disappears between one and the next
(closed the 730 tax return of 2026, in the `economia` plan nothing was left to
recall the next one).

```markdown
| Prossima         | Cadenza    | Esecutore | Ob. | Ricorrenza                  |
| ---------------- | ---------- | --------- | --- | --------------------------- |
| config           | quotidiano | scheduler | 1   | [Controllo](procedura)      |
| 2027-11          | annuale    | sessione  | 2   | [Prova del seed](procedura) |
| 2027-03          | annuale    | task      | 1   | [Redditi](procedura)        |
| entro 2027-08-10 | annuale    | sessione  | 1   | [RC auto](procedura)        |
```

A scheduled recurrence points to the configuration, the source of the time,
without duplicating it in the plan. Actual execution is checked in the logs.

- `Prossima` is the next move, not the event: a day or the month alone, which
  counts as its last day. The bare date is our clock, `entro` a term imposed by
  the World, `config` says that the clock belongs to a scheduler: the source of
  truth is the versioned config and the row does not replicate every next
  date. A marker of indicative date is not needed, and must not be introduced:
  the `~` spelling in `economia`, rewritten as `\~` in the file, hid from the
  check the rows that carried it;
- `Cadenza` is one of `quotidiano`, `settimanale`, `mensile`, `trimestrale`,
  `semestrale`, `annuale`, `biennale`. A new one enters when the case
  presents itself, because the check must know how to convert it into an
  interval;
- `Esecutore` says who closes the occurrence: `scheduler`, `giro`, `sessione`
  (the «us» of the `p`, custodian with agent) or `task`. It describes and does
  not authorize: the permission lives in the autonomy register, and a row of
  the plan never becomes a command. If the round performs only a part of the
  occurrence, the executor stays whoever closes it;
- `Ob.` holds as in the task table and cannot be empty: a recurrence never ends
  by itself, so it is the one that most needs to declare what it serves;
- `Ricorrenza` is the title with the link to the procedure: a row without a
  procedure is a finding, like an `entro` without a task.

The table does not take prose. The procedure lives where it would live anyway,
in a skill, in `o3/` or in a `kb/` node, never in `o2/`, which is made of work
that ends. The procedure also declares where the trace of a completed
occurrence goes, usually `i1/` or the thread that consumes it. When the
portions of the World multiply, like the branches of a maintenance, the
cadences per entity live in declarative configuration next to the skill and the
plan keeps a single row.

Advancing `Prossima` is the act that closes the occurrence, in the same commit
as its trace. The last outcome therefore is not needed in the row: a past date
means not done, without having to tell a skipped thing from a forgotten row.

`Esecutore` also distinguishes the recurrences that are exhausted in one
session from those with preparatory moves. If the occurrence asks for waits or
decisions beyond one session, like the tax return, it is `task`: `Prossima` is
the day one starts and at that date `exec plan` opens an ordinary task, which
closes and disappears like any other. The term of that occurrence goes in
`## Scadenze` with its task, like every appointment set for an occurrence. The
row advances when the task is opened, because from then on the task and the
deadline are what to watch. A `task` row therefore carries no `entro`.

`exec plan` opens the tasks of the `task` rows and signals to the custodian in
the report the `sessione` rows that are due. The `giro` rows are performed by
`exec perform`, if the autonomy register assigns them. A recurrence is not a
candidate for `Prossimo:`, which stays for the tasks. `eval compare` judges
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
`## Scadenze` rows: date formats beyond ISO and markers of closed rows. States,
exit code and the ban on silent discards are not configurable. Local tools
stay with the domain entries, like the branches of a maintenance.

The check merges the two sections into a single chronological chain and gives
every row of `## Ricorrenze` a state: `dovuta` (due) from the date reached,
`saltata` (skipped) when the date plus one cadence has also passed, that is
when a whole occurrence has been lost, with the number of lost occurrences.
There only a past `entro` counts as expired: our past clock is printed without
touching the exit code, like a `by:`. In `## Scadenze` every past date counts
as expired, because the section holds only dates imposed by the World; a past
appointment is removed from the plan. The `config` rows have no date to
compare: if a round is missing the scheduler's logs say so, and they are a
channel of `perceive`.

A date of ours that must stay visible lives in the `by:`, not in
`## Scadenze`: a `by:` within the 45-day window enters the chain as an
upcoming review, without counting as a deadline and without touching the exit
code. If the day matters, the `by:` carries it written: with the month alone
the last day counts.

It is a signal, not a gate: it exits with 1 if there is an expired item, with 2
if it cannot read plan or profile, and it does not enter the commit checks.
`exec plan` and `eval compare` launch it.

The check never discards silently. Every entry of `## Scadenze` or of
`## Ricorrenze` is an interpreted date or a form finding, with the text of the
row, which like the other findings does not touch the exit code. It is the
class of the `economia` failure, where 8 rows were invisible without any
signal (2026-11-08). An entry of `## Scadenze` starts with the date, ISO with
the day or the month alone, possibly in bold and preceded by `entro`, and a
`—` or a `→` separates it from the text.

## Time and sources

`## Scadenze` holds only one-off dates that can change the order of the queue.
If the World imposes the date it goes here, and the queue adapts to it. If the
clock is ours the date does not go here but in the `by:` of a `p`. If the date
recurs it is a recurrence, and goes in `## Ricorrenze`. Calendars that do not
move the queue stay in the domain, recurring or not.

A deadline that asks for a move of ours before the date, such as booking,
obtaining or renewing a document or preparing a submission, has a task that
prepares it. An «entro…» row of `## Scadenze` without a task is untracked work.
Nearby deadlines are read as a chain: every step must receive in time what it
needs from the previous one. If the domain mirrors `## Scadenze` on another
surface, such as a calendar, the comparison goes both ways: every event has its
row and every dated row has its event. The comparison also tells the fixed
commitment apart from the target date or the reminder. Comparing in one
direction only lets a target date marked as an appointment slip through.

The cadence and the composition of the queue are clues of the form of the
runtime, to be read together with outcomes and coverage of the signals
(`development-goal`). An empty dev table does not prove by itself the maturity
of the artifact, and a still queue does not prove by itself a problem: a
`Prossimo:` confirmed for many rounds, with healthy runtime outcomes, is the
equilibrium the telos of the invisible artifact looks for
(`development-goal`, `tasks`).

A simple ingest can stay a row of the plan; `## Fonti da elaborare` keeps any
long paths. When decisions, constraints or several steps are needed, an `o2/`
file is born.

The `exec plan` skill checks consistency, priority and the task→objective
relation, and closes with the next task, confirmed or changed, in the
`Prossimo:` trailer of the commit (`skill`); the generator checks the contract
between table, index and `o2/` files.

Connections:

- [tasks](tasks.md)
- [development-goal](development-goal.md)
- [goal](goal.md)
- [verdict](verdict.md)
- [action-cycle](action-cycle.md)
- [constraint](constraint.md)
- [view](view.md)
