---
status: draft
---

# Development goal

The Goal pole of the **development cycle** (dev Goal) describes the desired
form of the artifact. The method proposes common candidate dimensions —
friction, autonomy, temporality and fidelity — along which each project declares
its own desired position. Use must check their applicability and sufficiency: the
domain chooses the gradation and can show that a dimension is missing or that
one of those proposed does not discriminate useful cases.

## Why the dimensions look at the runtime

The seam between runtime cycle and development meta-cycle explains the nature
of this pole: since the **dev World is the machine of the runtime**
(`development-meta-cycle`), the objectives of the development cycle are
largely **wishes about the form of the runtime cycle**. The dev Goal is
therefore the place where the requests about how the runtime must behave live
— which explains why «portability» sounds like runtime while being _wanted by_
development.

The **runtime Goal** gathers the _constitutive_ objectives of the runtime —
what the artifact in operation exists for. The **dev Goal** gathers the
_desired position_ along the common dimensions: not _what_ the runtime
pursues, but _in what form_ it pursues it. Both poles are turned toward the
runtime — the seam makes them so — but one holds the purpose, the other the
form; and the form is the dev-specific content that the dev Goal pole
articulates.

## The candidate dimensions

Four candidate dimensions that emerged from the comparison between adopters
— not a closed ontology. The `draft` state of the node signals precisely that
use still has to confirm whether they are sufficient and whether the two
families proposed below hold:

- **friction / fluidity** — how much the cycle flows without gulfs of
  execution or evaluation; how little the artifact puts between intention and
  act, and between outcome and meaning.
- **autonomy of the human** — human _in-the-loop_ (inside every iteration)
  against _on-the-loop_ (supervising); it is the same spectrum of delegability
  as `goal` (encodable motive against non-outsourceable motive).
- **temporality of the loop** — whether the runtime cycle is a loop or an
  episodic act, and at what cadence;
- **fidelity of the knowledge** — how closely the KB must follow its sources
  and stay coherent, and how much of that is checked. Entered last, on
  2026-12-30: four of the five Goals read name it (`method`, `nixos`, `salute`,
  `economia`; not `sdr`), in different forms, from the declared kept apart
  from the verified to the agreement with authoritative sources.

The first three seem to group into **two families**, to be verified: the
**closure/friction** of the cycle (the gulfs) and **autonomy/automation** (the
position of the human together with temporality). The first measures how
smooth the cycle is; the second how far it can run without the human hand
inside every round. Fidelity fits neither: it concerns what the cycle relies on,
not how it runs, and whether it is a family of its own is open.

## Define versus photograph: the gulf at macro scale

The Goal pole is the **desired position** — the target point in the space of
the dimensions, where the artifact _wants_ to be. The filling of the cycle in
the matrix (`action-cycle-matrix`) is the **snapshot of the current state**.
The **distance** between the two is the gulf of execution at macro scale that
the development cycle works to close: not the distance of a single act, but
that of the whole artifact from the form it has given itself as a target. The
dev Goal declares where one wants to be, the matrix photographs where one is,
and development is the work that shortens that distance.

## The asymptotic point: the invisible artifact

For a delegable runtime, the method proposes a vanishing point: less
corrective dev work and a cycle that requires fewer manual interventions. It
is the candidate telos of the **invisible artifact** — it supports the goals
without adding friction — set beside Weiser's idea of technologies that weave
into practice until they withdraw from attention (1991).

Two clarifications keep it honest. It is an **asymptote, not a mandatory
target**: the gradation stays with the domain — where the runtime Goal wants
the human inside the round because the motive cannot be outsourced,
invisibility takes the form of zero friction of the machine, not absence of
the human. And it measures the **machine**, not the purpose: an invisible
artifact with wrong goals is just an error that runs by itself.

The **composition of the queues** is a candidate clue: a dev table that empties
and recurring runtime work can signal less friction. They are not enough to
measure maturity. An empty queue can also indicate abandonment or unperceived
problems; a new dev task can be the healthy answer to a changing domain. The
reading must come with runtime outcomes, updated signals and coverage of the
objectives. Cadence and scheduler are sources of the scheduled activities, not
proofs of their effectiveness (`plan`, `skill`).

## Domain gradation and desired position

Desired positions are compared along the candidate dimensions, without forcing
the domain to adopt a single form. Two contrasts show their use. Where the
motive cannot be outsourced, supervision is permanent by constitution — the
loop is daily and the human stays deeply _in-the-loop_. Where the motive is
encodable, the human moves _on-the-loop_ and oversees scheduled activities
with verified boundaries. Between the two extremes lie the episodic cycles,
which have no fixed cadence but open on an event: a configuration
set-and-review, a high-stakes decision, the signal from an adopter.

Filling in the desired position _of each adopter_ stays its own work: `method`
proposes the common dimensions. The desired position lives in the
`## Development goal` section of the adopter's root `goal.md` register
(`goal-register`), with the pointers to the signals that allow the comparison.
The current snapshot lives in readings and reports; the verdict on the gap in
the `i3/` threads, the work to reduce it in `o1/plan.md` and `o2/`. The register
does not keep a second copy of it. The dimensions remain candidates: they fall
short if adopters keep declaring a desired position none of them names, and one
is superfluous if it separates no two adopters.

## References

- Mark Weiser, «The Computer for the 21st Century» (1991), opening of the
  author's draft after the editing of _Scientific American_, available in the
  copy hosted by UC Irvine. It supports the idea of technologies woven into
  practice until they withdraw from attention; the application to the queues
  and cycles of the method is a local proposal. Provenance in the `world.md`
  register.

Connections:

- [goal](goal.md)
- [goal-register](goal-register.md)
- [action-cycle](action-cycle.md)
- [development-meta-cycle](development-meta-cycle.md)
- [action-cycle-matrix](action-cycle-matrix.md)
- [method-development](method-development.md)
- [plan](plan.md)
- [skill](skill.md)
- [world](world.md)
