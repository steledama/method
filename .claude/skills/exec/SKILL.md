---
description: The execution arm of the cycle — exec [plan|specify|perform|all] — queue and priorities of the plan, internal quality of the o2 tasks, supervision of the o3 collection and acts covered by authorization
user-invocable: true
---

Perform the execution arm of the cycle, in the order of the stages: `plan` →
`specify` → `perform`. The argument selects the stage, the default is `all`
(the whole sequence).

**Open the stage's file first.** The procedure of each stage is in a file beside
this one, and this page does not replace it: read it in full when the stage
starts, before any other gesture of the stage. Open only the files of the
invoked stages.

- `plan` → `plan.md` in this folder, not `o1/plan.md`: the queue and its order;
- `specify` → `specify.md`: the internal quality of the tasks;
- `perform` → `perform.md`: the act and its collection.

Every invoked stage runs at least its **minimum**, written at the end of its
file, and returns an explicit outcome; it can close in one line («consistent
queue, no intervention»). A stage whose file was not opened has not run and stays
out of `Outcomes:`. The commit that closes the round carries one word per
invoked stage, with `--allow-empty` if no file changed, and, when `plan` ran,
the next task (step 4 of `plan`) with the title of the plan row:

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
