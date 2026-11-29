---
status: mature
---

# Goal register

`goal.md` makes the upper pole of the cycle addressable: motive, objectives
and pointers to the signals that measure them. It is a versioned root
register, twin of `world.md`. It keeps the north; the current state lives in
the representations the register makes reachable.

The intro, from the H1 to the first H2, is the pole in summary that the home
derives without heuristics. The following sections articulate the runtime
objectives and the development Goal. The motive stays with the custodian:
agents can propose a deviation, but not rewrite the north on their own.

Every objective declares at least one live signal — an `i3/` thread, an audit,
a report or a view — as a pointer to the source, or an explicit measurement
gap. The pointer says where to check the objective, without copying its last
outcome. Desired thresholds and criteria are part of the north; an observed
measure is state instead. A declared measurement gap makes a lack of coverage
visible, without introducing a chronicle of the monitoring.

The state of the work stays in the `i3/` thread and in the `o1/plan.md` queue,
with the operational context in `o2/`. Labels such as «at steady state», open
fronts, adoptions and progress are not copied into the Goal. High-churn
measures stay in their source, for example logs or exports; a view derives
them when possible. The decisions taken on those measures stay versioned, with
enough provenance to rebuild them (`verdict`).

The task→objective direction lives in the `Obj.` column of `o1/plan.md`: the
stable number of the runtime objective or `S` for the development Goal. The
development Goal section declares the desired position along the common
dimensions (`development-goal`); the current snapshot and the gap from the
north are read in its signals. The `exec`/`eval` pair checks the two
directions of the hinge: task→objective and objective→signal.

The content of the objectives changes when the custodian changes the north;
the pointers change when the signals move. Correcting a link is not the same
as changing a purpose: the authority to do it follows the granted perimeter
(`consent`). This distinction assigns no new permissions.

Before removing a snapshot from the register, compare it with the destination
representation: if it carries the freshest fact, merge it there. Preserve
keys, desired thresholds, signals and readers, views included; avoid that the
removal of a copy loses the only evidence.

Connections:

- [goal](goal.md)
- [world-register](world-register.md)
- [development-goal](development-goal.md)
- [plan](plan.md)
- [verdict](verdict.md)
- [skill](skill.md)
- [project-structure](project-structure.md)
- [consent](consent.md)
