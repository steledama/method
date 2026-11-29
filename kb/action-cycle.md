---
stato: maturo
---

# Action cycle

The method adapts Donald Norman's action cycle to the human+LLM system that
works through a versioned artifact. Between the Goal and World poles run six
acts:

1. **Plan (o1)** — choose the direction;
2. **Specify (o2)** — make actions and constraints concrete;
3. **Perform (o3)** — set up and carry out the act;
4. **Perceive (i1)** — capture the signal;
5. **Interpret (i2)** — give it meaning;
6. **Compare (i3)** — judge it against the Goal.

Goal and World are states at the edges, not operations. The six acts form two
arcs: `output` goes down from the Goal to the World as feedforward; `input`
goes back up as feedback. The artifact keeps the intermediate products so that
the LLM can resume the work and the human can inspect it.

The mirror pairs are ordered by distance from the poles: o1↔i3 near the Goal,
o2↔i2 in the middle, o3↔i1 at the membrane of the World. The numbers do not
pair up because the two arcs run in opposite directions.

The model reduces two cognitive distances. The _gulf of execution_ separates
intention from the possibility of acting; plan, specification and prescription
cross it. The _gulf of evaluation_ separates the outcome from its meaning;
perception, interpretation and comparison cross it.

## Go up before going down

A piece of news from the World does not touch plan and tasks directly. First
one asks which `i2/` reading explains it, whether it confirms it, refutes it or
asks for a new one; then which `i3/` verdict changes, against which objective.
Only a verdict that moves moves the queue and the tasks, and the change names
the chain that moved it. Crossing a stage does not require writing: it is
enough that an existing reading and verdict cover the news, and the change
cites them. The jump is a failure when nobody covers it, because the
assumption ends up in the task, where no review rereads it (`interpret`). This
holds for the human as for the agent, and the urge to correct the plan as soon
as an email, a log or a datum arrives is the signal to stop and ask.

If a link is missing, that is exactly the work: making explicit the
interpretation or the evaluation that the jump would take for granted. It is
the highest contribution of the agent, and within the delegation of the cycle
it exercises it by itself, because a reading declared with its refutation is
reversible and inspectable. The formalized interpretation carries provenance,
what would refute it and horizon: it serves to understand the news, not to
justify a change already decided. On the Goal the agent only proposes.

The quality of every product is judged by asking whether it provides the
information needed for its own act. For decision surfaces, visibility,
feedback, mapping and constraint apply in particular.

The same scheme works in the real domain and in the development of the
artifact. The relation between runtime cycle and meta-cycle lives in
`development-meta-cycle`; its empirical verification in `action-cycle-matrix`.

## Riferimenti

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Ch. 2 "The Psychology of Everyday Actions" — the
  seven-stage cycle, the two gulfs and the key properties of the decision
  surface. Provenance in the sources section of the `world.md` register; the
  primary copy used for the distillation is not observable in the current
  local surface.

Connessioni:

- [goal](goal.md)
- [world](world.md)
- [input](input.md)
- [output](output.md)
- [processing-layers](processing-layers.md)
- [development-meta-cycle](development-meta-cycle.md)
- [action-cycle-matrix](action-cycle-matrix.md)
- [system-image](system-image.md)
