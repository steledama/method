# `eval compare` — the verdict against the Goal

Stage of [eval](SKILL.md), whose profile and common gate apply here; `<canon>` is
the root the profile declares.

**1. Gather the current context**

Read `goal.md`, `i3/verdicts.md` and every thread `i3/*.md`; then
`o1/plan.md` and the events since the last round: `python3 <canon>/o3/last_round.py`
gives the commit of the round, `git log --oneline <commit>..HEAD` the events,
all of them and not a fixed number. Without a previous round, the date of the
last review applies, with `--since`. The real signals are the outcomes of `perceive` and `interpret` of this round, the audit
(`<canon>/o3/kb_tools.py audit`, with `--root .` in an adopter), the signals
of `compare` in the profile and the `i1/` perceptions not yet evaluated.

**2. Five questions for every thread**

- **Is it still true?** Compare the verdict with the real signal (audit,
  marker, node), not with memory. A thread that contradicts its signal is
  updated in place before anything else. Read the **`o2/` file that feeds the
  thread** too: no other stage compares the two, and it is often the freshest
  and most cautious record (`<canon>/kb/verdict.md`).
- **Is it more certain than its material?** Look harder at the thread that
  sounds better than the others, more elegant, more quantified, more favorable:
  do the quantities that hold up the thesis carry their provenance? Has what the
  project produced **on its own** (outgoing mail, assessment of the source) been
  looked at? A thesis that falls with a derived figure is a conjecture to demote
  (`<canon>/kb/verdict.md`).
- **Is it still open?** Stable verdict, no tension and no other live function
  → the thread closes: file and entry in `i3/verdicts.md` removed, history in
  git. Files that keep current cursors or contracts stay; the alignment markers
  are governed by `/method`.
- **Is it still _one_ thread?** If it has grown multi-topic, propose the
  split; every thread holds a single tension.
- **Is it state, not log?** Prune historical paragraphs and dated sequences. A
  continuous signal reports the count, the first and the last capture and only
  the readings that moved the judgment (`<canon>/kb/compare.md`). A thread past
  the profile's threshold is compacted.

If the signal itself is wrong (audit, marker), the fix is a task: evaluation
never changes a signal nor touches up the verdict to fit it.

**3. Two-way coverage with `goal.md`**

- Every objective of the register has a **live signal** (thread, audit, marker)
  and, if there is an open tension, a thread that holds it. An objective without
  a signal is a measurement gap to declare in the register, not to hide. The
  register keeps pointers, not outcomes (`<canon>/kb/goal-register.md`):
  correcting one or declaring a gap follows the common gate.
- Every thread declares **which objective it measures** (`objective:` in the
  frontmatter, checked by the build; the index does not repeat it), and the
  provenance of its signal is not the objective. A thread that measures none is
  material for triage: either it reveals an objective missing from the register
  (propose it), or it is not a verdict and goes where its kind lives
  (`<canon>/kb/verdict.md`, «What a thread is»), its pending hypotheses kept
  reachable with horizon and check with source.
- Orphan signals (`i1/` perceptions that no thread evaluates, markers nobody
  reads) must be brought up.

**4. Cleanup of the plan (and of the tasks)**

The plan is a pure queue: table, dependencies, legend. Notes and «causes» that
are narrative of the state of the world (debriefs, readings, positions,
delivered foundations) migrate into the relevant thread — or into the `o2/`
task if they are operational context of execution. Same lens on the `o2/`
tasks: session journals are pruned at closing.

Run `python3 <canon>/o3/deadlines.py` (`<canon>/kb/recurrence.md`, «Check of
deadlines and recurrences»): a row `skipped` several times (the number in
parentheses counts the lost occurrences), or that for many occurrences produces
nothing, is a candidate for a lower cadence or for removal. The removal stays a
proposal.

Migrating is **merging, not deleting**: before pruning a copy, establish which of
the two carries the freshest fact, because it can be the copy, and who else
reads the one you are removing, machines included (`<canon>/kb/goal-register.md`,
`<canon>/kb/view.md`, «Derived implies verified»).

**5. Goal formation (the second mode of i3)**

Exogenous inputs that do not close known loops but open new ones (a perception
from an adopter that fits no objective, an imported theoretical frame) →
propose the new thread or the change to the register. Always as a proposal:
deciding what matters belongs to the custodian (`<canon>/kb/goal.md`).

**6. Apply within the delegation, propose beyond the boundary**

For every thread/objective make action (update/close/split/create, migrate
from the plan) and reason readable. The report of the round carries its trace,
one line for every thread with `objective:` and one for every objective of the
register: `<file name of the thread>: <holds, updated, closed> (<signal
used>)` and `objective N: <live signal or measurement gap>`. The signal is a
path, a SHA or a date with its channel; the memory of the previous round is
not a signal. Apply the outcomes authorized by the common gate; bring to the
custodian only the reserved points, with a concrete and reachable proposal.
Distinguish in the report applied changes and pending decisions. If there is
no matter, declare it and close according to the common gate.

**7. «Impacts on the plan» handoff**

A bullet list, not executed: every verdict changed in this round that implies
changes to `o1/plan.md`/`o2/` (priorities, waits dissolved, deadlines,
superseded tasks), as input for the downstream `exec plan`, which keeps its own
judgment. Every entry names the verdict and the reading that moved it
(`<canon>/kb/action-cycle.md`, «Go up before going down»). An `i1/` fact that
seems to ask for a change without a verdict covering it is not an impact: first
write the missing link. A correction of internal coherence, such as a stale
reference or a row that contradicts its own task, is cleanup of step 4 and needs
no verdict. If there is nothing to pass, say so explicitly.

Minimum: `goal.md`, `i3/verdicts.md` and every thread `i3/*.md`, each at least
to the question «is it still true?» against the signals of the round. The
trace of step 6 makes the judgment checkable, without proving that it holds.
