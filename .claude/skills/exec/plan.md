# `exec plan` — the queue

Stage of [exec](SKILL.md), whose profile and common gate apply here; `<canon>` is
the root the profile declares.

**Purpose.** Fewer, sharper tasks in a reasoned order; closing a task is the best
outcome (`<canon>/kb/plan.md`). The steps are means: if no task closes that
could, or the order is inherited rather than re-derived, the plan is unexamined.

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
frontmatter (`<canon>/kb/tasks.md`, «Task and round»). The keys are those the
round has just gathered: new `i1/` captures, `i2/` readings written or
corrected, `i3/` verdicts, `goal.md`. For every task write one line with an
outcome and the key that moves it:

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
in its row. Steps 2-4 consume these outcomes; the full list goes in the report,
the non-`holds` lines in the body of the commit.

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
- `## Direction` is compared with Goal, threads and queue at every round, and
  rewritten only if goal, operational phase or route change (`<canon>/kb/plan.md`,
  «Form»)
- **task→objective direction**: every task serves an objective declared in
  the `goal.md` register; a task without one is a candidate for removal. The
  opposite direction belongs to `eval compare`
- a completed task leaves `o1/plan.md`, `o2/` and its index together, with the
  references to it (`<canon>/kb/tasks.md`)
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

**3c. Overall view**

Reread the window wider than the delta too (`<canon>/kb/tasks.md`, «Task and
round»):

- **rounds of the week**: the bodies of the round commits of the last 7 days
  (`git log --since="7 days ago" --grep="^docs(cycle)" --format="%h %ad%n%b" --date=short`).
  Read the bodies, not the subjects alone: the entries to count are there. An
  entry for the custodian, an anomaly, a hypothesis or an exclusion made by hand
  that comes back in three rounds without outcome is signaled to the custodian
  in the report, or becomes a step of a task or a rule: it is not repeated
  identical another day. A `Next:` confirmed with healthy outcomes does not
  count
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
chain (`<canon>/kb/action-cycle.md`).

**4. Apply within the delegation and name the next task**

Titles stay short and consistent with the table; `Dep.` holds real dependencies,
not order preferences.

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
reason (urgency, cost/opportunity, a lens of step 3b). Then compare the
recommended task with the last `Next:` trailer of the history (the `Next:` line
of `python3 <canon>/o3/last_round.py`; without a previous trailer it is a
change, with cause «first trailer»):

- **confirmed**: say in one line, in the body of the commit and in the report,
  what you reexamined against the queue and why it holds; the trailer stays
  `(confirmed)`. Repeated for many rounds it is not an anomaly
  (`<canon>/kb/plan.md`, «Time and sources»);
- **changed**: name the previous task and the cause, going up the chain to the
  point that moved it (new perception, hypothesis refuted or confirmed in
  `i2/`, verdict of a thread, objective corrected in `goal.md`, dependency
  dissolved). A change without a named cause is an arbitrary reordering.

Every change to `o1/plan.md` and `o2/` moved by a new fact names, like `Next:`,
the reading and the verdict that moved it (`<canon>/kb/action-cycle.md`, «Go up
before going down»). If none covers an `i1/` fact, the change waits: first the
missing link is written, pointing to `eval`.

The `Next:` trailer goes in the commit that closes the round.
`commit_gate.py after` warns if it skips the first ready row: before the push,
a body that does not name the skipped row and the reason is corrected. Apply
to `o1/plan.md` and `o2/` within the delegation of the common gate; ask only on
the points that go beyond its boundary.

**5. Close with the inverse handoff «verdicts to reassess»**

List the tasks whose facts, seen from the execution side, refute or crack an
`i3/` thread. The list is normally empty; if it is not, signal it to the
custodian, without starting a second round.

Minimum: `o1/plan.md`, `goal.md`, every live `o2/` file reread at step 1b, the
last `Next:` trailer, the bodies of the rounds of the week of step 3c and `python3 <canon>/o3/view/build.py --check` (`--root .` in an adopter), where the
repository has the generator. Output: the step 1b list, the reasoned queue of
step 4 and the questions put to the custodian.
