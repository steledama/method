---
description: The execution arm of the cycle — exec [plan|specify|perform|all] — queue and priorities of the plan, internal quality of the o2 tasks, supervision of the o3 collection and acts covered by authorization
user-invocable: true
---

Perform the execution arm of the cycle, in the order of the stages: `plan` →
`specify` → `perform`. The argument selects the stage, the default is `all`
(the whole sequence). Every invoked stage runs at least its **minimum**, written
at the end of its section, and returns an explicit outcome; it can close in one
line («consistent queue, no intervention»). The commit that closes the round
carries one word per invoked stage, with `--allow-empty` if no file changed,
and, when `plan` ran, the next task (step 4 of `plan`) with the title of the
plan row:

```
Outcomes: plan=matter specify=empty perform=empty
Next: <task> (confirmed)
Next: <task> (changed, was <task>; <cause in a few words>)
Next: none (<reason>)
```

What counts as `matter`, the skipped stage, the closing and the moment of the
commit, common to `eval` and `exec`, are in `<canon>/kb/skill.md`, «Canonical skills
and stages». Use this skill at the start of a session to choose what to
tackle, and at its end when decisions or news may have moved priorities,
dependencies or tasks; after events of the World it runs after `eval`, on
fresh verdicts. This is the canonical protocol, shared by every repository
that adopts the method.

**Profile**: read `o3/skills/exec.md` when it exists, under the contract of
`<canon>/kb/skill.md`, «Canonical protocol and local profile». Its sections:

- **canon root**: written `<canon>` below;
- **events of step 3**: the events of the domain that move priorities or
  dependencies;
- **examples of the lenses of 3b**: what mandate, sequence and second-order
  effects look like in this repository;
- **wide window of 3c**: the signals and thresholds whose trend is read, the
  horizon of the chain of deadlines and the surfaces it is compared with, such
  as a calendar, and the channels of the waits that go through the custodian;
- **local conventions of the plan**: anchors of the glosses, column names,
  closing steps of a task;
- **criteria of `specify`**: what a task of this domain declares besides
  the four properties, such as host, command and expected outcome of an act;
- **acts and their limits**: which acts `perform` performs and where it stops,
  down to the file areas that allow each act;
- **group role**: what the stages add when the repository coordinates a
  group.

**Common gate, authority before the act**: read `autonomy.md` with the
authorizations of `CLAUDE.md` and the current request. Ordinary outcomes are
applied within `delegated-cycle`; what `delegation-boundary` reserves stays a
proposal, and only that point is suspended. This skill does not call others:
commit and push belong to `/commit`.

## `plan` — the queue

**Purpose.** The stage yields fewer, sharper tasks in a reasoned order: the
plan is the engine of the repository and re-evaluating it is where the round
lands. Closing a task is the best outcome a round can have. Hygiene, lenses
and the wide window are means to this end: a round can satisfy each step and
still leave the plan unexamined, if no task closes that could and the order is
inherited rather than re-derived (`nixos` round of 2026-12-08).

**1. Gather the current context**

Run in parallel:

```bash
git diff HEAD
git status --short
git log --oneline -5
```

Read `o1/plan.md`, the `goal.md` register and the recent threads in `i3/`;
the `o2/` files are read in full at step 1b.

Look for the **pending handoffs**: the «impacts on the plan» of an
`eval compare` just run and the i1 captures with o1 impacts not yet consumed.
They are input, not commands: consume them with judgment and declare the
divergences (e.g. a dependency that stays `world` even if the punctual wait is
dissolved).

**1b. Reread every task with the keys of the round**

Before touching the queue, reread in full every live `o2/` file, not its
frontmatter: the handoffs go from the verdicts to the tasks they noticed, so
no other step crosses every task with every key (custodian, 2026-12-03). The
keys are those the round has just gathered: new `i1/` captures, `i2/` readings
written or corrected, `i3/` verdicts, `goal.md`. For every task write one
line with an outcome and the key that moves it:

- **holds** — no key touches it, or the keys confirm it
- **specification to correct** — a fact or a reading has made a step, a
  constraint or a feedback stale: `specify` corrects it in this round
- **to reorder** — priority or dependency moved: it enters step 3
- **to close** — consumed or superseded: it enters step 2
- **to confirm with the custodian** — the remaining step is the custodian's
  (a manual check, a physical act, a choice, a purchase) or a constraint
  depends on a choice of theirs that may have moved: it is a fact the
  custodian holds, not a decision of the agent. In a session round (`/cycle`
  always is) ask it during the round, before naming `Next:`; the answer moves
  the task to another outcome. Without an answer the question heads the
  report and the row keeps its place
- **to question** — a verdict cracks its reason to exist or its objective:
  it goes to the custodian in the report, or back to `eval` if the missing
  link is a reading or a verdict (step 4, «Go up before going down»)

A mostly-done task is a candidate to close, not a row that **holds**: name
what is missing and who holds it. A plan row without an `o2/` file is reread
in its row. Steps 2-4 consume these
outcomes; the full list goes in the report, the non-`holds` lines in the body
of the commit.

**2. Check the o1↔o2 consistency with the generator**

The plan×`o2/` contract is checked by the generator: run
`python3 <canon>/o3/view/build.py --check` (`--root .` in an adopter) and interpret its outcome — on a violated
contract it exits with the list of errors (`o2/` file without a plan row,
`o2/tasks.md` entry without a file, unindexed file, empty `Obj.` column,
frontmatter without `summary`). A simple plan row may have no `o2/` detail: the
file is needed when context is. Do not reimplement the matching by hand. What
the generator does not cover stays with judgment:

- `o3/` prescriptions tied to closed work do not stay in the collection — the
  detail is the jurisdiction of `perform`, here the pointer is enough
- tasks closed by a commit, a completed propagation or a created node do not
  stay open
- before closing a task, enumerate its known materializations on the surfaces
  declared in `world.md`, using the `o2/` file and any `o3/` prescription as
  the primary map; apply the test of meaning without the artifact
  (`<canon>/kb/world.md`): durable effects and evidence stay, consumed operational
  copies are candidates for cleanup. Do not scan the World generically and do
  not infer authority: without an exact target and authorization propose the
  removal and stop at the membrane
- `o1/plan.md` holds only this repository's work: a move that belongs to
  another repository is a proposal or a message, not a row (cf. `<canon>/kb/plan.md`)
- `## Direction` is compared with Goal, threads and queue at every round: it
  is rewritten only if goal, operational phase or route change; progress and
  next steps stay in the tasks. The declared phase is not deduced from the
  number of rows of the table: numbers of tasks and recurrences are clues, not
  a proof of maturity (`<canon>/kb/plan.md`)
- **task→objective direction**: every task serves an objective declared in
  the `goal.md` register (a task without an objective is a candidate for
  removal); the state of the work stays in the plan and in the threads,
  without copying it into the register. The opposite direction
  (objective→signal/thread) belongs to `eval compare`
- run `python3 <canon>/o3/deadlines.py` and do not redo the comparison of the
  dates by hand: exit 1 says something expired, handled here without stopping
  the commit. Its output, `## Recurrences`, `## Deadlines` and the glosses of
  the waits are handled as `<canon>/kb/recurrence.md`, `<canon>/kb/plan.md`
  («Time and sources») and `<canon>/kb/wait.md` («Wake-up») say: form findings
  are corrected in the plan, a «by…» deadline without the task that prepares it
  gets the task, a due `session` recurrence goes to the custodian in the report,
  and recurrences are not candidates for `Next:`

**3. Reassess state, dependencies and priorities**

Find events that can move priorities or create/remove dependencies: those
of the domain listed by the profile, and these, common to every repository:

- new source (`i1`) ingested or theoretical frame imported -> it can open draft
  nodes or restructurings
- drift between `i2/` and the nodes -> it can open an o2 realignment task
- the signal that reopens a `w` row has appeared among the captures -> the row
  goes back up among the ready ones and `Next:` changes with that signal as
  cause; a `p` row that waits only for an occurrence of the World becomes `w`
  with its signal (`<canon>/kb/wait.md`)
- the `by:` of a `w` or of a `p` has passed -> send a reminder (for the `p`,
  resume), reclassify or renew the term with the reason in the gloss; the row
  is signaled to the custodian in the report

**3b. Strategic reading of the moves**

Hygiene (steps 2-3) says whether the queue is consistent; not whether a move
**should be made**. For every move of ours the review would recommend, ask
three lenses — and if one lights up, the move can **be born as a `pause`**
instead of as the next task:

- **mandate/channel** — does the move bypass an agent or a channel with a
  mandate? («act through, ratify»)
- **sequence/information** — would an imminent use or conversation give a
  _read_ before we move? («evidence before structure»)
- **second-order effects** — does the move break a downstream consumer or
  change the incentives of a counterpart?

The profile gives each lens its examples in the domain.

It is the **plan-time** version of the i3 check that `/commit` does at commit
time: same invariant, different moment. The multi-actor richness (incentives,
neutral channels, timing of a negotiation) lives in the profile; the
invariant stays here.

**3c. Overall view**

The round starts cold and looks above all at the delta: what repeats, what is
still and what expires in weeks escapes it (`<canon>/kb/tasks.md`, «Task and
round»). Reread the wide window too:

- **rounds of the week**: the bodies of the round commits of the last 7 days
  (`git log --since="7 days ago" --grep="^docs(cycle)" --format="%h %ad%n%b" --date=short`).
  The bodies are needed: with `%s` only the subjects remain and the entries to
  count cannot be seen (4 rounds out of 10 in four repositories, November
  2026). An entry for the custodian, an anomaly, a hypothesis or an exclusion
  made by hand that comes back in three rounds without outcome is signaled to
  the custodian in the report, or becomes a step of a task or a rule: it is
  not repeated identical another day. The confirmation of `Next:` with healthy
  outcomes does not count: it is the equilibrium
- **still decisions**: a task with `decide:`, or with a step waiting for the
  custodian, still for more than 7 days is signaled to the custodian in the
  report, with the days of waiting
- **chain of the deadlines** at 45 days, or at the horizon of the profile,
  from the output of `<canon>/o3/deadlines.py` of step 2, read as a sequence
  and against the surfaces the profile names: a link without a task or
  without a date, or missing on one side, is a finding of step 2
- **channels of the waits**: an `arrival:` from a channel the round does not
  read for a missing permission or tool is not renewed silently: it is a gap
  to propose (`<canon>/kb/wait.md`, «Wake-up»)
- **trends**: where an objective declares a recurring signal and a threshold,
  read the series of the last two weeks, not the day. Which signals and which
  thresholds is said by the profile

What the wide window finds enters step 4 like any other fact, going up the
chain (`<canon>/kb/action-cycle.md`). Which trends and which channels count is said
by the profile.

**4. Apply within the delegation and name the next task**

Make the applied changes and the pending proposals readable — one entry per
task, with action (add/change/remove), priority and reason:

- **<task>** — <action>; priority <…>; <reason>

If there are no changes to propose, say so explicitly.

Then re-derive the whole order, not only the first row: one line per row on
why it sits where it sits, against dated arrivals (a wait resolving in a few
days), tasks that prepare others, cost of delay and the outcomes of step 1b:

- **<row>** — <position reason>

A ready row below waiting rows, a nearly-closed task below new work, or a row
whose reason does not hold its position is a smell: resolve it by reordering
`o1/plan.md`, or say why the position holds. The order you write is the
order of execution, so the recommended task is its consequence, not its
premise: normally the first ready row (`Dep.` at `—`) of the re-derived queue.
A session may have put a row at the top without touching the trailer. If you
recommend another row, the body of the commit names the skipped one and the
reason (urgency, cost/opportunity, a lens of step 3b). Then compare the recommended task with
the last `Next:` trailer of the history (the `Next:` line of
`python3 <canon>/o3/last_round.py`; without a previous trailer it is a change, with
cause «first trailer»):

- **confirmed**: say in one line, in the body of the commit and in the report,
  what you reexamined against the queue and why it holds; the trailer stays
  `(confirmed)`. A confirmation repeated for many rounds is not an anomaly:
  without news that moves the queue and with healthy runtime outcomes it is the
  equilibrium (`<canon>/kb/plan.md`);
- **changed**: name the previous task and the cause, going up the chain to the
  point that moved it (new perception, hypothesis refuted or confirmed in
  `i2/`, verdict of a thread, objective corrected in `goal.md`, dependency
  dissolved). A change without a named cause is an arbitrary reordering.

The same obligation holds for every change to `o1/plan.md` and `o2/` moved by
a new fact, not only for `Next:`: a corrected specification, a closed wait, a
task created or deleted name the reading and the verdict that moved them
(`<canon>/kb/action-cycle.md`, «Go up before going down»). If an `i1/` fact seems to
ask for the change but no reading or verdict covers it, the change waits:
first the missing link is written, pointing to `eval`.

The `Next:` trailer goes in the commit that closes the round.
`commit_gate.py after` warns if it skips the first ready row: before the push,
a body that does not name the skipped row and the reason is corrected. Apply
to `o1/plan.md` and `o2/` within the delegation of the common gate; ask only on
the points that go beyond its boundary.

**5. Close with the inverse handoff «verdicts to reassess»**

Tasks whose facts, seen from the execution side, refute or crack an `i3/`
thread. If the post-event protocol was respected the list is normally
**empty** — the emptiness is the signal that truth went first, not a failure.
If it is not empty, signal it to the custodian: the return movement is the
exception to be justified, not an automatic second round.

Minimum: `o1/plan.md`, `goal.md`, every live `o2/` file reread at step 1b, the
last `Next:` trailer, the bodies of the rounds of the week of step 3c and `python3 <canon>/o3/view/build.py --check` (`--root .` in an adopter), where the
repository has the generator. Output: the step 1b list, the reasoned queue of
step 4 and the questions put to the custodian.

## `specify` — the internal quality of the tasks

Sharp boundary toward `plan`: `plan` looks at the correspondence and the order
of the rows (the plan as a queue, generator included), `specify` at the
internal quality of the `o2/` files — the correspondence is not checked twice.
`plan` asks whether a task is still right (step 1b), `specify` whether it is
written well: it works on the files that step 1b marked **specification to
correct** and on those `plan` created or changed, without rereading the
others. On them:

- every substantial task has its file: a task that lives only as a plan row
  and is accumulating context is a missing `o2/` file
- the frontmatter is complete: `summary` (the hard check is done by the
  generator) and the `cycle` facet, read from the World the task acts on
- session journals are pruned at closing: the file carries the current state of
  the work, not the log of the sessions
- the **four key properties** as quality criteria (cf. `<canon>/kb/specify.md`): the
  specification makes visible what the perform will have to do (visibility),
  declares how one will know it worked (feedback), maps the concepts of the
  task onto the real resources (mapping), and writes the constraints that
  prevent the wrong act (constraint), with the profile's criteria of
  `specify`

Outcome: which files are fine, which have a defect and which one, or the
closing in one line.

Minimum: the `o2/` files step 1b marked and those `plan` touched; with none,
the outcome is `empty`.

## `perform` — the act and its collection

Two planes, according to authorization:

- **The supervision of the `o3/` collection**: it keeps only what is alive —
  consumed prescriptions (act performed, or adopted by all the adopters) are
  pruned together with their entry in `o3/prescriptions.md` (cf.
  `<canon>/kb/perform.md`); the registered tools are still executable (the entry
  points run); the propagation runbooks reflect the current canon, not a
  superseded stage.
- **The act itself**: when it is local, reversible and already authorized, it
  is actually performed; when it touches the World or requires new authority,
  the prescription is produced or validated and one stops at the boundary.
  Which acts are which is said by the profile, under `autonomy.md`.

Outcome: state of the collection (live prescriptions and their freshness,
tools checked), acts performed or set up, or the closing in one line.

Minimum: the index of `o3/` (`o3/prescriptions.md`) and the acts
the autonomy register assigns to the round; a recurring domain procedure, like
`nixos`'s `/manutenzione`, is not the round: its diagnosis is a channel of
`perceive`, its acts live here, after `compare` and `plan` (`cycle`).

## Operational notes

- Keep the titles short and consistent with the existing table
- The `Dep.` column must reflect real dependencies, not order preferences
- Completed tasks are removed from `o1/plan.md` and `o2/`; the history stays in
  git, in the `i3/` threads and in the updated nodes
- The closing of a task coordinates any `o3/` prescription with the operational
  documents it produced in the World: `perform` keeps the collection honest,
  `plan` checks that no consumed copies remain on the declared surfaces
- After the review, return the outcome with the trailers of the invoked
  scopes, even when the round is empty, and the commit proposal for `/commit`
