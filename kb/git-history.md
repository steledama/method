---
status: draft
---

# Git history

The git history is the verifiable history of the changes. It answers the
question: what really changed? It keeps diffs, commits, authors, dates and
messages, making the evolution of the project rebuildable without turning the
KB into a historical archive.

In the method the git history supports the lightness of the documentation. The
nodes describe the permanent present; the `i3/` threads interpret the
significant decisions; git keeps the analytical detail of every change. When
one needs to know exactly what changed, one goes back to the commit.

Rules:

- it is the source of truth for what changed
- it does not replace the memory of the why: `i3/` threads while the tension is
  open, nodes once the decision has settled
- it allows removing completed tasks without losing history
- it makes audits on the versioned content rebuildable when the necessary
  tools and environment are also available; reports on external sources need
  captures or versions of those sources, which Git alone does not keep
- it supports small, readable and thematic commits
- it must not be used as a dump for undocumented decisions

## Application in the adopting projects

Every adopter uses git as the analytical memory of the changes and the verdict
threads as the interpretive memory. The weight of the history changes — a code
repository commits often and finely, a reflective repository alternates ingest,
renames and maturation — but not the division of tasks.

The comparison confirms the rule of the method: completed tasks can disappear
from `o2/` because git keeps the detail, but the decisions that change the way
of working live in the `i3/` threads while open, in the nodes when settled. Git
can keep the why too, but the reasons that change the current work must be
accessible without rebuilding the sequence of commits.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [verdict](verdict.md)
- [plan](plan.md)
- [kb-tools](kb-tools.md)
- [design-principles](design-principles.md)
