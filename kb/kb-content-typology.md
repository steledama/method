---
status: draft
---

# KB content typology

The content of a knowledge base is not homogeneous. Every node denotes
something, and what it denotes places it in a region of the action cycle: the
Goal at the top, the World at the bottom, the machine in the middle, or the
norm that governs its construction. Telling _what the KB is for_ — the channel
between agents who do not talk to each other, its role in the system image —
from _what it is about_ — its content — clears up a recurring confusion: the
two axes are orthogonal, and the KB is the formalized core of the system image
(function) whose content is a model of the poles of the cycle and of the
constraints of its machine (denotation). This typology looks at the second
axis.

The four regions of content answer four different questions. **Ought**
content (Goal) says where the artifact would like to go: concepts, values,
objectives. **Is** content (runtime World) says what the reality of the domain
the artifact acts on is like: people, accounts, hosts, suppliers, the body.
**Machine** content (development World) says how the artifact itself is made:
architectures, scripts, schemas. **Machine norm** content says instead how the
artifact must be built or maintained: invariants, conventions and engineering
principles. The machine is the seam between the runtime cycle and the
development meta-cycle — it is the World of the development cycle and at the
same time the machine that runs the runtime — but describing it and
prescribing its form remain distinct denotative acts.

The distribution of a KB's content across these regions is its **center of
gravity**: a clue to orient the diagnosis. Assessing an outcome needs a
desired reference and an observed state, but both may live outside the KB: in
the registers, in data, in i2 syntheses or in the sources the cycle queries. A
region thinly represented in the nodes is a coverage question, not proof that
the artifact lacks a pole.

Verification therefore crosses the whole cycle: where the reference is read,
where the state is observed, who compares them and what decision follows. The
composition of the KB alone does not measure effectiveness, autonomy or
quality of actions.

The four regions:

- **ought (Goal)** — concepts, values, objectives; the value reference. It is
  legitimately absent when the motive can be encoded and needs no
  articulation.
- **is (runtime World)** — the reality of the domain filtered by the goals;
  the model of the world the artifact acts on.
- **machine (development World)** — how the artifact is made; it is the most
  literal case of a system image in Norman's sense, the artifact documenting
  itself for the next agent. It is legitimately absent or thin when the
  artifact's machine is the shared tooling (the method through symlink, the
  operating rules) and not domain code of its own: the symmetrical twin of the
  ought exemption.
- **machine norm** — how the artifact must be built and maintained:
  engineering principles, structural invariants, component contracts and the
  reasons for discarded alternatives. It is not Goal: it prescribes the
  machine, not the motive or the value of the domain. It is not machine: it
  says _how it must be_, not _how it is_.

Two lateral forms should be kept explicit rather than smoothed into the four
regions:

- **the act repertoire** — prescribing the act on the World (procedures,
  practices, runbooks) is neither describing the machine nor prescribing its
  form. It is o3 content gone down toward the membrane: the _how one acts_,
  distinct from _how the machine is made_ and _how it must be built_.
- **misplaced sources** — masters and sources promoted to nodes are not a pole
  of the cycle: they are sources of truth that canonically live in the
  register and in the World, not as nodes. Their presence in the body of the
  KB is a structural anomaly, often a symptom of the same imbalance as a KB
  that accumulates who-said-it instead of what-is-true.

The center of gravity does not prescribe a single correct distribution: what
is healthy depends on the domain and on how delegable the goal is. It
prescribes only one thing — that both poles are present where the cycle has to
close. A domain with an encodable goal can live without ought nodes, and a
domain whose machine is the shared tooling without machine nodes; but no
domain that must generate action can live without the is pole against which
the ought is measured.

Possible configurations:

- a KB about personal assets can have an **is** center of gravity, while the
  objectives are articulated in the Goal register;
- a systems KB can concentrate on **machine and norm**, with procedures living
  in o3 and the observed state in the runtime;
- an integration KB can span **machine and is**, without that breadth alone
  proving greater effectiveness;
- a personal KB can have an **ought** center of gravity: one should check that
  practice and real conditions are readable in the surfaces of the cycle
  before proposing new nodes.

A signal captured but never interpreted can leave the cycle without usable
information. The remedy can be an i2 synthesis, an i3 comparison or durable
knowledge in the KB: it depends on function and duration, and there is no
obligation to turn every signal into a node. Dated snapshots and comparisons
of the adopters live in `i2/`, their current judgments in `i3/`.

Connections:

- [knowledge-base](knowledge-base.md)
- [system-image](system-image.md)
- [development-meta-cycle](development-meta-cycle.md)
- [goal](goal.md)
- [world](world.md)
- [processing-layers](processing-layers.md)
- [action-cycle-matrix](action-cycle-matrix.md)
- [cognitive-fidelity](cognitive-fidelity.md)
