---
status: mature
---

# Constraint

A designed limitation that reduces the possible actions to the valid ones.
Norman lists it among the mechanisms with which design answers the user's
questions — next to mapping, signifiers, conceptual models, feedback and
visibility — and it is what projects often call a _guardrail_. Its strength
lies in the level at which it works: where a reflective check (remembering to
do X) can be skipped, the constraint makes the wrong action impossible, or
noisy. An automatic constraint reduces the dependence on attention; a cultural
or semantic convention instead needs to be understood and followed.

Norman distinguishes four types. _Physical_ constraints limit by geometry (a
piece fits in only one way). _Cultural_ ones rest on shared conventions.
_Semantic_ ones derive from the meaning of the situation. _Logical_ ones
exclude impossible alternatives by deduction. _Forcing functions_ are the
strong case: they prevent going on until a necessary step is done.

In the method the constraint is a component that is _designed and built_; its
effectiveness is also a review criterion of the surface. Its embodiments recur
across projects: guardrails on the freshness of inputs; declarative
configuration that makes invalid states unrepresentable; schemas and tests
that reject malformed data; the generator of a view that breaks the build when
the sources it derives from contradict each other (`view`). An audit that
emits a report flags the problem, but does not on its own prevent committing.
The operational gate must make that signal used; semantic review also
requires a judgment the script cannot replace.

A constraint installed in an artifact that already has a history pays back
too: on the first round it does not prevent, it **reveals** — it brings up in
one stroke the drift accumulated during the time it was absent. The cost
avoided remains an assessment of the consequences; it is not deduced from the
age of the defect. Bringing a constraint into an existing project is thus a
diagnostic act as well as an alignment, and the work that comes out of it is
not new work created by the constraint: it is due work that becomes
enforceable.

An automatic constraint guards against error even when attention is missing.
In the method, turning a «remember to» into a condition checked by the machine
reduces the dependence on memory; this strength must not be attributed
indiscriminately to every convention or human review. If a renamed source can
leave a divergent served copy, the relation must be made mechanical with a
single path, a failing test or a schema. Where an error matters, do not rely
on an agent's memory: build the constraint that makes it impossible or noisy.

For the agent the deny of permissions is a physical constraint, and a ban
written in the skill is a cultural constraint: it holds only if it is read and
followed at every run, by a reader who does not remember the previous round. A
deny that fires is therefore a perception to classify, as an intended
constraint, a gap or a friction of the harness, and a gap is closed on the
permission or on the tool, not with one more instruction (`agent-as-user`).

## References

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (2013), Ch. 4 «Knowing What to Do: Constraints, Discoverability, and
  Feedback» — types of constraint and forcing functions. Provenance and limit
  of the local copy in the `world.md` register; the index published by the
  author confirms the structure of the chapter, it does not replace the full
  text.
- Donald Norman, «Affordance, Conventions and Design (Part 2)», JND.org, 2008 —
  author's text that distinguishes physical constraints from logical and
  cultural ones, which can be ignored or violated.

Connections:

- [affordance-signifier](affordance-signifier.md)
- [action-cycle](action-cycle.md)
- [processing-layers](processing-layers.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [system-image](system-image.md)
- [view](view.md)
- [agent-as-user](agent-as-user.md)
