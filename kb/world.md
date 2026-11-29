---
status: draft
---

# World

The World is the pole of the cycle on which action produces effects and from
which the signal arrives. Its boundary depends on the cycle at hand: in the
runtime it is the domain served; in development it is the artifact being
changed. The **membrane** is the interface through which the cycle reaches it
and observes its outcomes.

Being World does not imply being unversioned. An adopting repository is World
for the `method` observatory, while having its own Git history; the method's
nodes are its dev World. Versioning, persistence and physical location
describe the medium, they do not decide the role in the cycle.

The lower hinge has three distinct elements. The act and the raw material are
in `world`; o3 and i1 are the two versioned reflexes that touch the membrane
from the artifact's side (i1 can keep its own local raw material next to it,
ignored by git: cf. `perceive`). o3 prescribes the Perform forward; i1 records
the Perceive backward. The reflex is not mandatory: it is created
**on-demand**, when the act or the signal requires precision, review or
duration. A draft for a high-stakes meeting is o3; the meeting is `world`; a
cleaned-up transcript for a scrupulous comparison is i1.

The hinge stays write-then-read through a medium: the act changes the World
and the signal makes its next state perceivable. The upper hinge instead keeps
the verdict in the artifact so that it can inform the next Goal. In both cases
the duration of the medium must be checked: some effects stay observable,
other signals are ephemeral and require a capture (cf. `action-cycle`).

## The three boundaries

- **`world` vs i1** — the source and the signal belong to the World; the
  capture filtered for relevance belongs to `i1/`. A source already persistent
  and accessible is not duplicated: its provenance is recorded in `world.md`.
  Sources can live on Drive, in another repository or in an external system;
  their versioning does not turn them into i1 of the observing cycle. A
  capture that makes sense only for the cycle that reads it (snapshot of a
  feed, log, transcript of a round) is not World: it is i1 raw material,
  versioned only in its filtered form.
- **i1 vs i2** — the boundary is the attribution of meaning. A selection or
  transcript can stay i1 even if it does not reproduce every detail;
  explaining relations, causes or implications is i2. Both suspend valence
  with respect to the Goal: the favorable or unfavorable judgment belongs to
  Compare (i3).
- **o2 vs o3** — o2 is a decision surface; o3 is a versioned prescription of
  the act. The act carried out is in `world`.

In Norman the World is the black box that responds to action: the cycle
describes how the user acts on the artifact and evaluates its response, but
the World stays given, not opened. The method extends Norman exactly on this
point. The relation between runtime cycle and development meta-cycle doubles
the World: the _runtime World_ is the reality the artifact acts on (an email
sent, a transaction, a published payload, a bodily gesture); the _development
World_ is the artifact itself, acted on with a commit and whose response is
perceived as lint, audit, test, error. Every runtime system is the World of a
development meta-cycle that precedes it: not the o3, but the artifact
resulting from the o3. The method thus opens the black box that Norman left
closed.

The World is the most domain-specific element of the whole cycle. The
mechanics are invariant; what changes is what `world` is made of and which
acts and signals cross it. The World brings favorable or unfavorable facts,
but it is not the source of their valence: that enters in Compare, when the
artifact compares the interpreted facts with a Goal.

## The criterion of meaning without the artifact

To tell assets of the runtime World from the internal substrate of a stage,
the **test of meaning without the artifact** is used. First the cycle is
declared: in the meta-cycle the artifact is by definition the World being
acted on, so this test does not exclude the dev World.

> if the artifact disappeared tomorrow, would this content still have
> operational meaning for the domain?

If yes, it is World: an asset of the domain that the artifact reads and serves
but does not own (product photos named by SKU stay useful to the site, price
lists and operators even without BI). If not, it is substrate of the
appropriate stage or an o3 trace: a drift report dies without the cycle that
produces and reads it, an exchange file between scripts is internal i/o, a
snapshot superseded by the next run is cache. The counter-check is
constitutive of the test: it does not promote everything to `world` — a
criterion that promoted everything would discriminate nothing.

A **corroborating indicator** is _who writes_: an actor of the world who
deposits content (the operator who names images by SKU) performs an act of
the world, not an internal write of the artifact. The indicator does not hold
up alone as a criterion — the artifact itself legitimately writes world
content, because o3 writes effects into the world (a published payload is
World despite being written by the artifact) — but in the direction «written
by the world → membrane» it is strong.

The test also applies at the closing of a task: an operational copy produced
for the act can stay on a surface of the World while having lost autonomous
meaning. When a collection asks «is this content mine or the world's?» it
applies the same criterion. The test classifies, it does not authorize:
recognizing a consumed copy does not grant the permission to delete it from
the World (cf. `tasks`, `consent`).

## Physical materialization

The physical membrane has no canonical path name. The canonical name
identifies the **pole** (`world.md`); the concrete surfaces are called by what
they are (`gdrive/`, `client/`, mount, sync, external system) and are declared
in the register. This avoids the collision between the `world.md` register and
a root `world/` symlink, which in session looks like a piece of the canon
instead of a host-local surface. Mounts and local copies stay gitignored; an
external repository keeps its own versioning. The register describes how to
access the sources without replicating a granular inventory of them.

The membrane can have **several physical surfaces** for the same adopter — the
synced folder, a Drive mount for assets, an external system in operation — as
long as they are **declared** in the `world.md` register: it is the declaration
that keeps the system image honest, not the uniqueness of the medium. The
medium stays a reversible technical decision; if a surface degrades, the
fallback is another world medium, not a return to substrate.

The contract of the root register that makes this pole addressable lives in
`world-register`; the model of the World and of its membrane stays here.

## Recurring configurations of the lower hinge

Some recurring forms of how the hinge is distributed between `world`, o3 and
i1, not the inventory of the territory (which lives in the `world.md`
register):

- **reflective or personal domain** — the World holds the body, practices,
  meetings and original documents; o3 sets up reminders and drafts; i1
  captures perceptions and transcripts only when duration is needed. Raw
  material is abundant and almost never needs versioning.
- **declarative configuration** — the World holds hosts, networks, disks and
  the running system; o3 is the configuration or the procedure ready for
  deployment; i1 gathers logs and errors when the raw material is not already
  persistent elsewhere. Here the i1 reflex is rare precisely because the World
  holds the state by itself.
- **integration of external systems** — the World holds counterparts,
  management systems and services in operation, which respond on their own
  time and do not let themselves be queried at will; o3 is the payload or the
  runbook set up; i1 captures exports, responses and outcomes for processing.
  It is the configuration in which the i1 capture weighs most, because the
  source may not stay accessible.

The three do not exhaust the spectrum and an adopter can straddle them. What
stays invariant is the mechanics: the act and the raw material in the World,
the two versioned reflexes on-demand.

Connections:

- [action-cycle](action-cycle.md)
- [world-register](world-register.md)
- [goal](goal.md)
- [output](output.md)
- [input](input.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [affordance-signifier](affordance-signifier.md)
- [source-of-truth](source-of-truth.md)
- [readme](readme.md)
- [method-observatory](method-observatory.md)
- [method-development](method-development.md)
- [project-structure](project-structure.md)
- [processing-layers](processing-layers.md)
