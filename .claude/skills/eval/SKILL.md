---
name: eval
description:
  The evaluation arm of the cycle — eval [perceive|interpret|compare|all] —
  gathering raw material from the World, i2 syntheses with provenance and
  cascade, verdict of the i3 threads against goal.md and cleanup of the plan
user-invocable: true
---

Perform the evaluation arm of the cycle, in the order of the stages: `perceive`
→ `interpret` → `compare`. The argument selects the stage, the default is
`all` (the whole sequence). Every invoked stage runs at least its **minimum**,
written at the end of its section, and returns an explicit outcome; it can
close in one line («no new signal»). The commit that closes the round carries
one word per invoked stage, with `--allow-empty` if no file changed:

```
Outcomes: perceive=empty interpret=matter compare=matter
```

What counts as `matter`, the skipped stage, the closing and the moment of the
commit, common to `eval` and `exec`, are in `<canon>/kb/skill.md`, «Canonical skills
and stages». Use this skill when a round produces outcomes, at the start of a
strategic session, or when threads and notes grow out of control; after events
of the World, `eval` runs before `exec`: truth before priorities. This is the
canonical protocol, shared by every repository that adopts the method.

**Profile**: read `o3/skills/eval.md` when it exists, under the contract of
`<canon>/kb/skill.md`, «Canonical protocol and local profile». Its sections:

- **canon root**: written `<canon>` below;
- **channels of `perceive`**: where the World arrives, with cadence, command
  and feedback for each, and the tool that evaluates the `probe:`s if any;
- **cases of the delegation**: where they are captured and how they reach the
  canon, with the domain data they must leave out;
- **examples of provenance**: what measured, declared by third parties and
  derived look like in this domain, for `interpret`;
- **thresholds**: the numbers this repository fixes where the protocol
  leaves judgment, such as the size at which a thread or a hypothesis
  safeguard is compacted, with the stage that applies each;
- **surfaces of the cascade**: what besides the `i2/` syntheses is reread
  when a claim or a value falls, for `interpret`;
- **signals of `compare`**: what besides the audit the verdict reads;
- **domain constraints**: judgments this repository's evaluation never makes;
- **domain scopes**: the files of the scopes outside `all`, read only when
  invoked;
- **group role**: what the stages add when the repository coordinates a
  group.

**Common gate, authority before the act**: read `autonomy.md` with the
authorizations of `CLAUDE.md` and the current request. Ordinary outcomes are
applied within `delegated-cycle`; what `delegation-boundary` reserves stays a
proposal, and only that point is suspended. This skill does not call others:
commit and push belong to `/commit`.

## `perceive` — gathering the raw material

Valence-neutral: here the signal is captured. The i1→i2 boundary is the
attribution of meaning; the judgment against the Goal enters in Compare (i3).
Interpretation also suspends valence, keeping explanation and verdict apart.

1. Gather what arrives from the World through the channels of the profile,
   the outcomes already produced by `kb` (which stays a cross-cutting
   diagnostic capability: its diagnosis is acquired as a signal, not run
   implicitly from here) and the signals the custodian brings from another
   repository. Compare the incoming facts with
   the `arrival:` `w`s of the plan, using the declared channel as the map of
   the search; read the outcome of the `probe:`s from the tool of the
   repository that evaluates them, if there is one (`<canon>/kb/wait.md`,
   «Wake-up»).
2. Capture in `i1/` (item plus entry in `i1/perceptions.md`) **only** what is
   ephemeral or what for precision and duration asks for a stable reflex (cf.
   `<canon>/kb/perceive.md`): persistent raw material stays out, reachable from its
   source.
3. Gather the **cases of the delegation** (`autonomy.md`) that emerged in use
   since the last round: an ambiguous boundary, a stop, a reconstruction
   error, a criterion that was not enough, but also a successful autonomy with
   a check or a confirmation that proved useless. Every case carries in short
   prose situation, boundary (criterion and its version), behavior with the
   alternatives, check (fact, statement or interpretation; if missing, horizon
   and source of the review) and question for the method. A suggested
   criterion is a hypothesis, not an applicable rule. In the adopters the
   capture stays reachable in `i1/`, marked «to forward» until the canon
   acquires it by the way the profile declares; in the canon the cases
   arrive as i1 signals. No case is
   produced just to complete the round.
4. For every capture in `i1/` with a promotion threshold, count the cases from
   the source it declares and, once the threshold is reached, carry out the
   declared promotion. A threshold that cannot be counted is rewritten with N,
   M and the source if the cases give them; otherwise it becomes a proposal
   (`<canon>/kb/perceive.md`).
5. Outcome: what came in, what was captured and why, what stays out.

Minimum: the channels of step 1.

## `interpret` — distilling into syntheses

Oriented by the goals on relevance, neutral on valence (cf. `<canon>/kb/goal.md`).
Three obligations on the `i2/` syntheses:

- **Provenance of the quantities** (cf. `<canon>/kb/verdict.md`): a number that enters
  a synthesis declares whether it is measured, declared by third parties or
  derived from statements, with the profile's examples of provenance. A
  derived quantity is not a keystone.
- **Backward cascade**: when a claim changes or falls, look for the `i2/`
  syntheses that used it and correct them — first the explicit references,
  then the semantic candidates to check, then the surfaces of the cascade
  the profile names. Recognizing every implicit
  dependency is not promised: what was not checked is declared.
- **Home material first**: the `o2/` file, the outgoing correspondence, the
  credibility assessment already written in the KB must be read before the
  new synthesis. They are evidence of what the project decided, wrote or
  assessed; they do not on their own prove the external facts they report.

The rules for the next two gestures are in `<canon>/kb/interpret.md`.

**Pending hypotheses**: read the `i2/` index, the threads reached by
`i3/verdicts.md`, the `## Deadlines` and the `## Recurrences` of
`o1/plan.md` and the open bets of `i2/nostradamus-corner.md` when it exists
(`<canon>/kb/nostradamus-corner.md`), following the references to the hypotheses even when there are
no new signals. For each, check whether the event or the review has arrived
and whether the available check meets the criterion; tell apart missing data,
expired review and resolved hypothesis, and bring the corrections into the
dependent readings. Propose the safeguard where it is missing, without filling
an empty collection. A review that does not move the hypothesis updates only
its count and the pointer to the last capture; a safeguard grown into a
chronicle, or past the profile's threshold, is compacted at the first round
that touches it. Declare which
hypotheses you reexamined and what remains unchecked.

**Hypotheses formed in the round**: reread what the round wrote or touched,
the commit message and the final report included, looking for the form, not
the intention: a «because», a «therefore», a prediction, «only», «all» or
«none» said of a sample. A derivation declares the provenance «derived»
(`<canon>/kb/verdict.md`); a hypothesis goes into its safeguard with claim,
provenance, what would refute it and horizon, never into an `o2/` task; a
refuted one is quoted and marked refuted. Hypotheses already written in the
touched files are treated the same way, without sweeps of the archive. A round
that forms, confirms or refutes a hypothesis records `interpret=matter`, even
if the text arises elsewhere.

Outcome: which syntheses were born or changed, against which material they
were checked, which hypotheses were born, confirmed or refuted, which claims
stay unchecked and are declared as such.

Minimum: the `i2/` syntheses that the news of the round touches, or the `i2/`
index when it touches none, and the rereading of the hypotheses formed in the
round.

## `compare` — the verdict against the Goal

**1. Gather the current context**

Read `goal.md`, `i3/verdicts.md` and every thread `i3/*.md`; then
`o1/plan.md` and the events since the last round: `python3 <canon>/o3/last_round.py`
gives the commit of the round (subject `docs(cycle)` with `Outcomes:`) without
spellings to quote, `git log --oneline <commit>..HEAD` the events, all of
them. A fixed-number window loses the custodian's work between two rounds
(`nixos`, 2026-11-08: 35 commits against `-15`). Without a previous round, the
date of the last review applies, with `--since`. The real signals are the
outcomes of `perceive` and `interpret` of this round, the audit
(`<canon>/o3/kb_tools.py audit`, with `--root .` in an adopter), the signals
of `compare` in the profile and the `i1/` perceptions not yet evaluated.

**2. Five questions for every thread**

- **Is it still true?** Compare the verdict with the real signal (audit,
  marker, node), not with memory. A thread that contradicts its signal must be
  updated in place before anything else. Among the signals is the **`o2/` file
  that feeds the thread**: `exec plan` looks at plan↔`o2/`, this stage looks at
  thread↔signals, and thread↔`o2/` belongs to nobody else — it is often the
  freshest and most cautious record, and the thread that is more optimistic
  than its own task already has its refutation at home (`<canon>/kb/verdict.md`).
- **Is it more certain than its material?** On the thread that sounds better
  than the others — more elegant, more quantified, more favorable — take one
  step more, not one less: do the quantities that hold up the thesis carry
  their provenance (measured / declared by third parties / derived from
  statements)? Has what the project produced **on its own** (outgoing mail,
  assessment of the source already in the KB) been looked at? A thesis that
  falls if a derived figure falls is not a verdict: it is a conjecture to
  demote.
- **Is it still open?** Stable verdict, no tension and no other live function
  → the thread closes: file removed, entry removed from `i3/verdicts.md`,
  history in git. Files that keep current cursors or contracts stay; the
  alignment markers are governed by `/method`.
- **Is it still _one_ thread?** If it has grown multi-topic, propose the
  split; every thread holds a single tension.
- **Is it state, not log?** Prune historical paragraphs and dated sequences:
  the chronology is the git history of the file, not its body. A continuous
  signal reports the count, the first and the last capture and only the
  readings that moved the judgment, not a sentence or a link per round
  (`<canon>/kb/compare.md`). A thread past the profile's threshold is
  compacted.

**3. Two-way coverage with `goal.md`**

- Every objective of the register has a **live signal** (thread, audit,
  marker) and — if there is an open tension — a thread that holds it. An
  objective without a signal is a measurement gap to declare in the register,
  not to hide. The register points to the signal; outcome and state of the
  work stay in the threads and in the plan.
- Every thread declares **which objective it measures** (`objective:` in the
  frontmatter, checked by the build). A thread that measures no objective is
  material for triage: either it reveals an objective missing from the
  register (propose it), or it is not a verdict — a stable motivation to bring
  into the node, pending hypotheses to keep reachable with horizon and check
  with source in the relevant node or reading, follow-up of a prescription to
  leave to the audit (`<canon>/kb/verdict.md`, «What a thread is»). Do not confuse the
  provenance of the signal with the objective measured.
- Orphan signals (`i1/` perceptions that no thread evaluates, markers nobody
  reads) must be brought up.

**4. Cleanup of the plan (and of the tasks)**

The plan is a pure queue: table, dependencies, legend. Notes and «causes» that
are narrative of the state of the world (debriefs, readings, positions,
delivered foundations) migrate into the relevant thread — or into the `o2/`
task if they are operational context of execution. Same lens on the `o2/`
tasks: session journals are pruned at closing. It is the twin of the
«hygiene» step of `exec plan`, looked at from the opposite side.

Run `python3 <canon>/o3/deadlines.py` (`<canon>/kb/recurrence.md`, «Check of deadlines and
recurrences»): a row `skipped` several times, or that for many occurrences
produces nothing, is a candidate for a lower cadence or for removal. The
number in parentheses says how many occurrences it lost; the removal stays a
proposal.

Migrating is **merging, not deleting**: before pruning a copy, establish which
of the two carries the freshest fact. The natural assumption — the copy is
stale, the destination is true — does not always hold: in the `economia`
pruning (2026-07-28) in two cases out of eight it was the plan that carried
the most recent fact, and pruning blindly would have destroyed information.

Merging also looks at the **readers**, not only at the content: ask who else
reads the copy you are removing, machines included. In `method` the footer
`## Dettagli task` was a second index for the reader but the only key with
which the generator resolved a plan row to its `o2/`: once the footer was
pruned, the task view stayed empty for seventeen days without anything
breaking (`<canon>/kb/view.md`, «Derived implies verified»).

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
superseded tasks), as input for the downstream `exec plan`. Every entry names
the verdict and the reading that moved it (`<canon>/kb/action-cycle.md`, «Go up before
going down»). A correction of internal coherence, such as a stale reference or
a row that contradicts its own task, is cleanup of step 4, not an impact: it
needs no verdict. An `i1/` fact that seems to ask for a change to the plan without
a verdict covering it does not pass as an impact: first ask which reading
explains it and which verdict changes, and write the missing link. The handoff
is input, not command: the receiving scope keeps its judgment and declares the
divergences. If there is nothing to pass, say so explicitly.

Minimum: `goal.md`, `i3/verdicts.md` and every thread `i3/*.md`, each at least
to the question «is it still true?» against the signals of the round. The
minimum measures the reading: the trace of step 6 makes the judgment
checkable. Naming them does not prove that the judgment holds: that stays with
the sample reviews of the section of `autonomy.md` on supervision.

## Operational notes

- Closed threads are removed, not archived: the history stays in git.
- The frontmatter of the threads keeps `cycle` and `objective`; the
  `i3/verdicts.md` index does not repeat them.
- Evaluation never changes a signal (audit, marker): if the signal is wrong,
  the fix is a task, not a touch-up of the verdict.
- The `goal.md` register keeps the north and the pointers to the signals. Here
  its coverage is checked: correcting pointers or declaring a measurement gap
  follows the common gate; outcomes, measures and state of the work stay in the
  sources, in the threads and in the plan. New objectives or changes of the
  north go back to the custodian, without deducing them from the update of a
  snapshot.
