---
description: The execution arm of the cycle — exec [plan|specify|perform|all] — queue and priorities of the plan, internal quality of the o2 tasks, supervision of the o3 collection and acts covered by authorization
user-invocable: true
---

Perform the execution arm of the cycle, in the order of the stages: `plan` →
`specify` → `perform`. The argument selects the stage, the default is `all`
(the whole sequence). Every invoked stage returns an explicit outcome and can
**close in one line** when it has no matter («consistent queue, no
intervention»): the empty closing is a legitimate outcome, not a skipped step.

The outcome of every invoked stage is recorded in the commit that closes the
round, with a countable trailer (`matter` if the stage produced or changed
something, `empty` if it closed in one line; stages not invoked do not
appear):

```
Outcomes: plan=matter specify=empty perform=empty
```

As in `eval`, `empty` is the stage that ran with its **minimum**, at the end
of its section, without finding matter; the skipped stage stays out of the
trailer.

A round without changed files, when the commit is requested, is closed by
`/commit` with `--allow-empty` and the same trailer. The count is
`git log --format='%(trailers:key=Outcomes,valueonly)'`.

A round that invokes `plan` also records in the same commit the next task
(step 4 of `plan`), with the title of the plan row:

```
Next: <task> (confirmed)
Next: <task> (changed, was <task>; <cause in a few words>)
Next: none (<reason>)
```

It is the skill symmetrical to `eval`: this one keeps execution honest, that
one evaluation; the `goal.md` register is the hinge both check from opposite
sides. Use it at the start of a session when you must choose what to tackle,
and at the end of a session when methodological decisions, generalizations
emerged from the adopters or restructurings of nodes may have changed
priorities, dependencies or completeness of the tasks. After events of the
world it runs **last** in the post-event protocol (`eval` → `exec`):
priorities are reassessed on fresh verdicts, not stale ones. This is the
canonical copy of the skill: the adopters fork it and parametrize it on their
own domain signals.

**Common gate, authority before the act**: read `autonomy.md` together with
the operational authorizations of `CLAUDE.md` and the current request. In the
cycle delegated by the custodian the ordinary outcomes are applied without
intermediate confirmations, with verified sources and explicit uncertainty.
Changes of purposes, territory or autonomy criteria, acts outside the
delegation and decisive uncertainties the sources cannot resolve stay with the
custodian. Suspend only the point that requires a decision and continue the
independent work. Without an applicable delegation, propose; the color of the
impact grants no authority.

Close the requested scopes with the checks, the outcome per stage and the
commit proposal. This skill is a base and does not call other skills
(`kb/skill-composition.md`): commit and push, within the limits of
`CLAUDE.md`, are performed by `/commit` when the custodian or the composite
`/cycle` asks for them, and it writes the trailers from the outcomes received.
In the interactive session the moment of the commit is agreed with the
custodian (`kb/consent.md`): a cycle requested up to the commit includes it,
the following exchanges do not. In the joint cycle the order is `eval → exec →
commit`, without mandatory confirmations between the arcs; invoking a single
arc does not extend the scope. The final report distinguishes applied
decisions, reasons, uncertainties and pending proposals. The presence of the
custodian is not a ratification of every change; the trailers follow whoever
decided it.

## `plan` — the queue

**1. Gather the current context**

Run in parallel:

```bash
git diff HEAD
git status --short
git log --oneline -5
```

Read `o1/plan.md`, the `goal.md` register, the recent threads in `i3/` and the
`o2/` files needed to understand the open tasks. If the goal is only a health
check, you can limit yourself to the titles/frontmatter of the `o2/` files.

Look for the **pending handoffs**: the «impacts on the plan» of an
`eval compare` just run and the i1 captures with o1 impacts not yet consumed.
They are input, not commands: consume them with judgment and declare the
divergences (e.g. a dependency that stays `world` even if the punctual wait is
dissolved).

**2. Check the o1↔o2 consistency with the generator**

The plan×`o2/` contract is checked by the generator: run
`python3 o3/view/build.py --check` and interpret its outcome — on a violated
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
  (`kb/world.md`): durable effects and evidence stay, consumed operational
  copies are candidates for cleanup. Do not scan the World generically and do
  not infer authority: without an exact target and authorization propose the
  removal and stop at the membrane
- `o1/plan.md` stays lean: `method` is not a backlog board for the adopters
  (cf. `kb/plan.md`), its tasks are rare and concern only this repository
- `## Direction` is compared with Goal, threads and queue at every round: it
  is rewritten only if goal, operational phase or route change; progress and
  next steps stay in the tasks. The declared phase is not deduced from the
  number of rows of the table: numbers of tasks and recurrences are clues, not
  a proof of maturity (`kb/plan.md`)
- **task→objective direction**: every task serves an objective declared in
  the `goal.md` register (a task without an objective is a candidate for
  removal); the state of the work stays in the plan and in the threads,
  without copying it into the register. The opposite direction
  (objective→signal/thread) belongs to `eval compare`
- run `python3 o3/deadlines.py` (`kb/plan.md`, «Check of deadlines and
  recurrences»): chain at 45 days, window waits, past `by:` and form findings.
  Do not redo the comparison of the dates by hand. Exit 1 says something
  expired: it is handled here and does not stop the commit. A form finding is
  corrected in the plan
- `## Recurrences` (`kb/plan.md`, «Recurrences»): a `task` row whose date has
  arrived opens the ordinary task and advances; a due `session` row is
  signaled to the custodian in the report; a row without a procedure is a
  finding. They are not candidates for `Next:`
- `## Deadlines` and tactical windows: rows expired or consumed. A deadline
  that asks for a move of ours before the date has the task that prepares it:
  the «by…» row without a task is a finding, and the round creates the task
  because planning is delegated. Where the domain mirrors the deadlines on
  another surface, such as a calendar, the comparison goes both ways and tells
  the fixed commitment from the target date (`kb/plan.md`, «Time and
  sources»)
- wake-up of the waits (`kb/plan.md`, «Wake-up»): every `w` declares `probe:`
  or `arrival:`, every `w` and every `p` declares `by:`; a gloss without them
  is a finding to correct

**3. Reassess state, dependencies and priorities**

Find events that can move priorities or create/remove dependencies, which in
the `method` repository have a nature of their own:

- a generalization has settled in an adopting repository -> it can become a
  node, a base skill, a common tool or a review criterion here
- rename or move of a node -> check the intentional connections actually
  involved; each adopter's `/method` governs the local adoption, without
  central cleanups of inventories of the paths
- new source (`i1`) ingested or theoretical frame imported -> it can open draft
  nodes or restructurings
- drift between `i2/` and the nodes -> it can open an o2 realignment task
- expiry of a snapshot of the cross-repo observatory
- the signal that reopens a `w` row has appeared among the captures -> the row
  goes back up among the ready ones and `Next:` changes with that signal as
  cause; a `p` row that waits only for an occurrence of the World becomes `w`
  with its signal (`kb/plan.md`)
- the `by:` of a `w` or of a `p` has passed -> send a reminder (for the `p`,
  resume), reclassify or renew the term with the reason in the gloss; the row
  is signaled to the custodian in the report

**3b. Strategic reading of the moves**

Hygiene (steps 2-3) says whether the queue is consistent; not whether a move
**should be made**. For every move of ours the review would recommend, ask
three lenses — and if one lights up, the move can **be born as a `pause`**
instead of as the next task:

- **mandate/channel** — does the move bypass an agent or a channel with a
  mandate? In the `method` repository: writing directly in the files of an
  adopter instead of letting its `method` pull the canon bypasses the
  membrane («act through, ratify»).
- **sequence/information** — would an imminent use or conversation give a
  _read_ before we move? In the `method` repository: the real use of an
  adopter would give the evidence before carving the canon («evidence before
  structure»).
- **second-order effects** — does the move break a downstream consumer or
  change the incentives of a counterpart? In the `method` repository: a rename
  or a refactor of a node that breaks a generator or a link in the adopters.

It is the **plan-time** version of the i3 check that `/commit` does at commit
time: same invariant, different moment. The multi-actor richness (incentives,
neutral channels, timing of a negotiation) lives in the adopters' forks as a
domain adaptation; the invariant stays here.

**3c. Overall view**

The round starts cold and looks above all at the delta: what repeats, what is
still and what expires in weeks escapes it (`kb/tasks.md`, «Task and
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
- **chain of the deadlines** at 45 days, from the output of `o3/deadlines.py`
  of step 2, read as a sequence: a link without a task or without a date is a
  finding of step 2
- **channels of the waits**: an `arrival:` from a channel the round does not
  read for a missing permission or tool is not renewed silently: it is a gap
  to propose (`kb/plan.md`, «Wake-up»)
- **trends**: where an objective declares a recurring signal and a threshold,
  read the series of the last two weeks, not the day. Which signals and which
  thresholds is said by the adopter's fork

What the wide window finds enters step 4 like any other fact, going up the
chain (`kb/action-cycle.md`). In the `method` repository the window counts
above all the rounds and the still proposals; the domain trends live in the
forks.

**4. Apply within the delegation and name the next task**

Make the applied changes and the pending proposals readable — one entry per
task, with action (add/change/remove), priority and reason:

- **<task>** — <action>; priority <…>; <reason>

If there are no changes to propose, say so explicitly. Close by naming the
recommended task. Normally it is the first ready row of the plan (`Dep.` at
`—`), because the order of the rows is the order of execution: the review
starts from the queue, not from the previous round. A session may have put a
row at the top without touching the trailer. If you recommend another row, the
body of the commit names the skipped one and the reason (urgency,
cost/opportunity, a lens of step 3b). Then compare the recommended task with
the last `Next:` trailer of the history (the `Next:` line of
`python3 o3/last_round.py`; without a previous trailer it is a change, with
cause «first trailer»):

- **confirmed**: say in one line, in the body of the commit and in the report,
  what you reexamined against the queue and why it holds; the trailer stays
  `(confirmed)`. A confirmation repeated for many rounds is not an anomaly:
  without news that moves the queue and with healthy runtime outcomes it is the
  equilibrium (`kb/plan.md`);
- **changed**: name the previous task and the cause, going up the chain to the
  point that moved it (new perception, hypothesis refuted or confirmed in
  `i2/`, verdict of a thread, objective corrected in `goal.md`, dependency
  dissolved). A change without a named cause is an arbitrary reordering.

The same obligation holds for every change to `o1/plan.md` and `o2/` moved by
a new fact, not only for `Next:`: a corrected specification, a closed wait, a
task created or deleted name the reading and the verdict that moved them
(`kb/action-cycle.md`, «Go up before going down»). If an `i1/` fact seems to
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

Minimum: `o1/plan.md`, `goal.md`, the last `Next:` trailer, the bodies of the
rounds of the week of step 3c and `python3 o3/view/build.py --check`, where the
repository has the generator.

## `specify` — the internal quality of the tasks

Sharp boundary toward `plan`: `plan` looks at the correspondence and the order
of the rows (the plan as a queue, generator included), `specify` at the
internal quality of the `o2/` files — the correspondence is not checked twice.
For every live `o2/` file (or for those touched recently, if the round is
light):

- every substantial task has its file: a task that lives only as a plan row
  and is accumulating context is a missing `o2/` file
- the frontmatter is complete: `summary` (the hard check is done by the
  generator) and the `cycle` facet, read from the World the task acts on
- session journals are pruned at closing: the file carries the current state of
  the work, not the log of the sessions
- the **four key properties** as quality criteria (cf. `kb/specify.md`): the
  specification makes visible what the perform will have to do (visibility),
  declares how one will know it worked (feedback), maps the concepts of the
  task onto the real resources (mapping), and writes the constraints that
  prevent the wrong act (constraint)

Outcome: which files are fine, which have a defect and which one, or the
closing in one line.

Minimum: the `o2/` files the news of the round touches, or the frontmatter of
`o2/` when it touches none.

## `perform` — the act and its collection

Two planes, according to authorization:

- **The supervision of the `o3/` collection**: it keeps only what is alive —
  consumed prescriptions (act performed, or adopted by all the adopters) are
  pruned together with their entry in `o3/prescriptions.md` (cf.
  `kb/perform.md`); the registered tools are still executable (the entry
  points run); the propagation runbooks reflect the current canon, not a
  superseded stage.
- **The act itself**: when it is local, reversible and already authorized, it
  is actually performed; when it touches the World or requires new authority,
  the prescription is produced or validated and one stops at the boundary. In
  `method` the runtime World is the adopters: the typical act is the
  prescription, and whoever performs it is the adopter's `method` — o3
  prescribes, the adopter ratifies.

Outcome: state of the collection (live prescriptions and their freshness,
tools checked), acts performed or set up, or the closing in one line.

Minimum: the index of `o3/` (in `method` `o3/prescriptions.md`) and the acts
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
