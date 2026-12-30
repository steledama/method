---
status: draft
---

# Goal

An intermediate altitude in the hierarchy of action. Activity theory
(Leontiev) articulates behavior on three levels: _activity_ (oriented to the
motive — the deep why, the need that moves), _action_ (subordinate to a
conscious goal/aim — the formulated objective), _operation_ (conditioned by
the context — the technique adapted to current conditions). The goal is the
middle level: more concrete than the motive, more intentional than the
operation. The same action can serve different motives; the same operation can
realize different goals.

In Norman the goal is the apex of the action cycle: the point from which
execution starts (Goal → Plan → Specify → Perform) and to which evaluation
returns (Perceive → Interpret → Compare → _new Goal_). Norman presupposes it
as given — the cycle describes how to reach a goal, not how to form it. It is
the open boundary of the model: everything that precedes the intention stays
outside.

## The goal in the method

In the method the _goal_ orients the work; the _task_ is a piece of work with
an expected result and concrete conditions. The plan orders its execution,
while `o2/` keeps the specifications that need more context. They are an
operational distinction and its materializations, not three psychological
levels.

In Leontiev (§3.5) the task is a goal set in given conditions; _operations_
are the ways in which the action is realized. A task of the repository can
require several actions and operations: its position in the backlog does not
automatically make it an operation in the sense of the source.

The Goal pole also splits in the runtime/meta-cycle relation
(`development-meta-cycle`): the Goal of the **runtime** cycle holds the
constitutive objectives of the domain (the purpose for which the artifact in
operation exists), the Goal of the **development** cycle holds the desired
position of the artifact along common candidate dimensions — friction,
autonomy of the human, temporality of the loop, fidelity of the knowledge. That articulation, and the
resolution of the dev/runtime split, live in `development-goal`; here the Goal
is treated in its general form, common to the two cycles.

## The KB informs the Goal, it does not generate it

The Goal does not come from the KB — it arises at the crossing between motive
(which comes from above, from life, from whoever commissions the work) and KB
(which informs, refines, constrains). When evaluation produces an outcome, i3
keeps it in the thread as long as the tension stays open; only matured
knowledge goes up into the KB. The next cycle reads the persistent artifact —
current thread and stable KB — and forms the next goal. The KB informs the
cycle, but it is neither the source of the motive nor the automatic container
of every verdict.

This distinction has a design consequence: capture and interpretation are
_goal-driven on relevance, neutral on valence_. The goals determine what to
observe and at what granularity; the good/bad verdict belongs to i3. The KB
can keep matured values and judgments, the output can propose actions: they
must make their grounds and provenance explicit. An i2 already loaded with
valence reflects the bias of whoever produced it and cancels the safety
function of the evaluation arc — the artifact can no longer bring bad news.

## Goal formation from the two arcs

i3 — Norman's Compare — has two modes that the original model does not
distinguish explicitly:

- _Verdict_: it compares the outcome of o3 with an existing goal; it closes a
  known loop. It is pure Norman.
- _Triage/goal formation_: it processes exogenous inputs (the world acted on
  its own — payslip, regulation, alert) that open new loops. The goal does not
  pre-exist: it forms in i3.

The second mode is the method's extension beyond Norman. But goal surfacing
can also start from the execution arc: setting up an o3, for example a draft,
makes constraints and stakes explicit and can reveal latent Goals. In both
cases the signal comes from an arc, while the formation of the Goal remains a
reflective act. Consequence for the design of autonomy: one can delegate the
closing of known loops (verdict), but deciding what matters is the least
outsourceable thing in the artifact. It is the criterion that sets apart a
domain with an encodable motive and high autonomy from a personal one, whose
motive requires permanent supervision.

## The Goal as a pole symmetrical to the World

Goal and World are the boundaries of the cycle: the first declares the
direction, the second what the action bears on. The artifact mediates between
a motive it receives from the custodian and a reality whose effects it
observes. In the meta-cycle the modified reality is the artifact itself; the
symmetry does not imply that both poles are physically external or beyond all
control.

At the World o3 produces an effect and i1 captures its signal when needed. At
the Goal i3 keeps the judgment and informs the next decision, while o1 breaks
the direction down into work. Persistence must be ensured according to the
medium: some states of the World last, other signals disappear. A comparison
useful to the next session must be recorded; when it matures into reusable
knowledge, that goes up into the KB.

Here the cycle closes and reopens. The goal breaks down into tasks — the
operational queue that realizes it — but the tasks do not live in this node:
they live in the `o1/plan.md` and `o2/` of each artifact, including `method`
for its own work, because they are operational and volatile. What is stable,
and therefore methodological, is where the comparison from which the tasks
arise takes place: the synthesis of the current state that i3 sets against the
goal. The comparison takes different forms depending on the domain: observed
state against personal objectives, runtime against desired configuration,
published data against operational sources. The configuration changes, the
mechanics stay the same: the deviation generates work only after it has been
interpreted and judged.

The same work can also arise from the other pole: at the World an exogenous i1
opens a new goal by triage, with no comparison preceding it (cf. «Goal
formation from the two arcs» and `world`). The two poles are thus the two
sources of work: the Goal regenerates it by closing known loops, the World
opens it with unexpected signals.

The contract of the root register that materializes this pole lives in
`goal-register`: motive, objectives and pointers to the signals, with the
state in the threads and in the plan. The development Goal declares the
desired form; the measured gap stays on the evaluation side. What stays here
is the model of the Goal.

## References

- A. N. Leont'ev, _Activity, Consciousness, and Personality_ (1978), §3.5 "The
  General Structure of Activity" — hierarchy activity/action/operation:
  activity ↔ motive, action ↔ conscious goal/aim, operation ↔ conditions.
- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (2013), Ch. 2 — the Goal as the apex of the seven-stage cycle; cf.
  `action-cycle`. Provenance and current availability limits are declared in
  the `world.md` register.

Connections:

- [action-cycle](action-cycle.md)
- [goal-register](goal-register.md)
- [development-goal](development-goal.md)
- [development-meta-cycle](development-meta-cycle.md)
- [input](input.md)
- [world](world.md)
- [plan](plan.md)
- [tasks](tasks.md)
- [cognitive-system](cognitive-system.md)
- [cognitive-artifact](cognitive-artifact.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [cognitive-artifact-design](cognitive-artifact-design.md)
