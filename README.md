# Shared cognition

A methodological framework and cross-repo observatory for _cognitive artifact
design_: designing cognitive artifacts that support shared cognition between
humans and artificial intelligence models across the whole action cycle.

[Leggi in italiano](README.it.md).

This repository has two complementary functions. The first is to keep the
portable method: reflective KB, input/output layers, the `world` membrane,
project structure, tools, design principles and the work cycle. The second is
to observe how the method is applied in adopting projects, comparing artifacts,
components, tools, skills, nodes, tasks and health signals.

The method is portable across projects of different kinds. The core is
universal — principles, artifact anatomy and operating cycle — while
customizations are explicit: each project extends the method with its own
Goal, World, sources of truth, representations and domain tools. Differences
between projects are not noise: they are material for deciding what to
generalize, what to keep local and what to turn into an operational task.

Development alternates needs that surface from adopters and theoretical frames
that help interpret them. The canon returns to the projects as knowledge and
prescriptions, while each adopter governs its own queue. The criterion and the
limits of these movements live in
[method-development](kb/method-development.md).

## The domain in brief

The domain is the method itself. Its runtime World comprises the adopting
projects and the theoretical sources declared in [world.md](world.md); the
development World is the artifact that keeps the canon, with the `kb/` nodes
at its center.

We design the persistent artifact so that it supports the cognitive system
that arises in use between human and LLM. For this distinction and the
foundations, start from the hub
[cognitive-artifact-design](kb/cognitive-artifact-design.md). The illustrated
model lives in the deck
[presentation/presentation.md](presentation/presentation.md), the design
criteria in [design-principles](kb/design-principles.md).

The vocabulary has two registers. In **theory** (distributed cognition, Norman)
an «agent» is anyone who acts with the artifact, human or machine, and human
and LLM are the two categories of the cognitive system ([agent](kb/agent.md)).
In the **operational** vocabulary, who does what in the repository:

- the **agent** is the AI working in the repository; where both are meant, we
  say «the two agents»;
- the **custodian** is the role that decides: Goal, World, criteria and
  authorizations. A person holds it, declared in the `goal.md` register;
- **human** stays the category, for example the human reader of a view,
  whoever they are: not every reader is the custodian;
- the **user** is whoever talks with the agent in a session, usually the
  custodian but not necessarily; LLM and model name the replaceable technology
  under the agent.

## Method

This is the **canonical** repository of the method: it does not adopt it, it
keeps it. Adopting repositories read the canon at a published version; the
custodian's development repositories on the development host also read it from
`main` through their `method/` symlink. Here the territory and the surfaces are
declared in the [`world.md`](world.md) register, and the Drive surface of the
sources lives as a gitignored `gdrive/`, not as `world/`. The entry hub is
[`cognitive-artifact-design.md`](kb/cognitive-artifact-design.md), the only
node name assumed stable as an anchor point. This is the **canonical README
section** ([readme](kb/readme.md)) shared by the adopting repositories: it
declares the adoption and points to the two poles, which live in root
registers — [`goal.md`](goal.md) (the north: objectives and pointers to their
signals) and [`world.md`](world.md) (the territory: the adopters, the membrane
surfaces, the sources) — from which the home derives the Goal and World poles
by rendering their intro.

## Finding your way

The root makes the project structure visible
([project-structure](kb/project-structure.md)). The six collections carry the
code of their stage in their name (`i1`–`i3`, `o1`–`o3`); each item declares
the facet `ciclo: dev|runtime` in its frontmatter, read from the World it acts
on — artifact → `dev`, adopters → `runtime` — within the relation between the
runtime cycle and the development meta-cycle
([development-meta-cycle](kb/development-meta-cycle.md)).

**Cycle collections**, each with its own index:

- **[i1/](i1/perceptions.md)** — Perceive: the captured, valence-neutral
  signals (index `perceptions.md`)
- **[i2/](i2/interpretations.md)** — Interpret: the source syntheses (index
  `interpretations.md`)
- **[i3/](i3/verdicts.md)** — Compare: one file per open thread, updated in
  place (index `verdicts.md`)
- **[o1/](o1/plan.md)** — Plan: the open tasks, prioritized, with dependencies
  and cycle (`plan.md`)
- **[o2/](o2/tasks.md)** — Specify: the details and context of the open tasks
  (index `tasks.md`)
- **[o3/](o3/prescriptions.md)** — Perform: the propagation runbooks and the
  **deterministic executors**, the tools registered in the index
  (`prescriptions.md`)

**Cross-cutting components**:

- **[kb/](kb/kb.md)** — the core of formalized knowledge of the system image;
  the catalog is the homonymous internal index [`kb/kb.md`](kb/kb.md)
- **[presentation/](presentation/)** — the deck, a curated account of the
  artifact, with its plates
- **`view/`** — the generated views, not versioned: `index.html` (the home of
  the system image), the 1:1 pages of registers and collections, the rendered
  deck and the assets. `python3 o3/view/build.py` generates them from the
  checkout as a preview; `deck` publishes them from a clean commit on port
  8001, to private networks only (a user service declared in the `nixos`
  repository); `python3 o3/view/serve.py` serves the preview by hand on port
  8000 from any host

**Autonomy criteria** — [`autonomy.md`](autonomy.md) declares the delegated
acts, the limits reserved to the custodian and the report of the cycle. It is
read together with the operating rules before acting; operational governance
can be delegated while keeping human custody of purposes, territory and
delegations.

**Pole registers** — they point _outside_ the artifact, to the two boundaries
of the cycle:

- **[goal.md](goal.md)** — the upper pole: the north broken down into
  objectives, each with pointers to the signals that measure it; human
  custodian ([goal](kb/goal.md))
- **[world.md](world.md)** — the lower pole: the territory (the adopters), the
  membrane surfaces and the provenance of the authoritative world sources,
  basis of the `## Riferimenti` (i3) ([world](kb/world.md))

The work dashboard is the pair [`o1/plan.md`](o1/plan.md) (execution side:
the open tasks) and [`i3/`](i3/verdicts.md) (evaluation side: the open
verdicts). The bootstrap order is `README → CLAUDE → node`.

## Functions of the repository

- **Portable method** — the model and the recipe live in the nodes indexed by
  [`kb/kb.md`](kb/kb.md).
- **Cross-repo observatory** — the protocol lives in
  [`method-observatory`](kb/method-observatory.md): `method` receives
  contributions through issues and pull requests
  ([canale-in-entrata](o2/canale-in-entrata.md)) and the reports of the group
  coordinators, instead of reading every adopter.
- **Common tools** — executors and runbooks are registered in
  [`o3/prescriptions.md`](o3/prescriptions.md); capabilities and limits in
  [`kb-tools`](kb/kb-tools.md) and [`skill`](kb/skill.md).
- **Views and presentation** — the generated views live in `view/`, outside
  git, with the discipline of derivation in [`view`](kb/view.md) and build,
  serving and publishing in [`view-publishing`](kb/view-publishing.md); the
  curated deck in [`presentation/`](presentation/), with its discipline in
  [`presentation`](kb/presentation.md).

## Connecting a new project

The adopting projects are the runtime World, indexed in the
[`world.md`](world.md) register. The entry protocol lives in
[`method-observatory`](kb/method-observatory.md); reading an existing
repository through the six stages lives in [`adoption`](kb/adoption.md); the
form of the Method section, of the two registers and of the intentional
connections lives in [`readme`](kb/readme.md),
[`goal-register`](kb/goal-register.md),
[`world-register`](kb/world-register.md) and
[`method-development`](kb/method-development.md).

## Language

The canonical language of `method` is English, Italian is secondary: README,
`kb/` nodes and deck have a twin copy `name.it.md` derived from English, the
rest lives in English only. The form is in [`translation`](kb/translation.md).
The translation proceeds in batches from the task
[`o2/traduzione-inglese.md`](o2/traduzione-inglese.md): the first batch covers
this README and the hub; the other nodes, the deck and the working
collections are still in Italian.

## License

Copyright © 2026 Stefano Pompa. The repository uses two copyleft licenses:
whoever redistributes a modified method returns it under the same license.

- **Code** — `o3/`, `tests/`, the skills in `.claude/skills/` and
  `.codex/skills/` (including the `SKILL.md` files), the tool configuration
  (`pyproject.toml`, `.pi/`): [GPL-3.0-or-later](LICENSE).
- **Texts** — everything else: the nodes in `kb/`, the collections
  `i1/`–`i3/` and `o1/`–`o2/`, the registers, `README.md`, `CLAUDE.md`,
  `AGENTS.md`, `autonomy.md` and the deck in `presentation/` with its images:
  [CC BY-SA 4.0](LICENSE-docs).

The licenses also cover the translations. Third-party works cited or
summarized remain their authors'.
