---
status: draft
---

# Input

Input is the evaluation arc that goes up from the World to the Goal. It makes
the system correctable by turning a signal into a judgment through three
acts:

- `perceive` (i1): capture without attributing valence;
- `interpret` (i2): build meaning;
- `compare` (i3): evaluate against the Goal or open the triage of a new Goal.

The signal can be feedback to a previous act or exogenous, because the World
does not only respond. Persistent artifacts are on-demand: one writes what
would otherwise be lost or must be shared.

The arc mirrors `output`: i1↔o3 at the membrane, i2↔o2 in the middle, i3↔o1
near the Goal. The overall geometry lives in `action-cycle`; this node keeps
only the function of the arc.

Connections:

- [output](output.md)
- [perceive](perceive.md)
- [interpret](interpret.md)
- [compare](compare.md)
- [action-cycle](action-cycle.md)
- [goal](goal.md)
- [world](world.md)
