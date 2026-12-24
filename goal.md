# Goal

The purpose of `method` is **to steward the portable method and propagate its
canon to adopters without micromanaging their queues**: human–LLM shared
cognition supported by portable, model-independent, adaptable, self-correcting
artifacts that are rigorous about sources.

Its design stance is **agent-centered design**: Norman's human-centered design
extended to every agent that acts in the artifact, human or AI (the
theoretical register of [agent](kb/agent.md)). An error, whoever makes it, is
read as a perception of the system and answered by designing conditions that
make the right act natural, before adding rules
([agent as user](kb/agent-as-user.md)).

## Runtime objectives

### 1. Steward a coherent canon faithful to its sources

The `kb/` nodes carry the weight of the method: atomic, connected and
verifiable against World sources.

- **Healthy, verified node network** — signals: `o3/kb_tools.py` audit (`/kb`)
  and the [foundational node maturation](i3/foundational-node-maturation.md)
  thread. Source provenance and limits are checked in [World](world.md#sources).
  A structural audit does not replace semantic and source verification.

### 2. Propagate the canon and close the loop with adopters

The legitimate top-down direction: o3 prescriptions that adopters receive
through their own `method`, without `method` managing their queues.

- **Canon adopted by adopters** — signals: `i3/method-alignment.md` markers on
  the surfaces declared in [World](world.md). The aggregate verdict of the
  `/adottanti` audit was retired on 2026-11-23: with unknown adopters the signal
  arrives through issues and pull requests
  ([contributing to the canon](kb/method-development.md#contributing-to-the-canon)).

### 3. Listen from below

The bottom-up direction: the i1 channel with adopters stays alive and signals
pass through i2/i3 instead of changing the canon by stealth.

- **Working perception channel** — signals:
  [i1/perceptions.md](i1/perceptions.md) and pull requests from adopters
  maintained by others.

## Development goal

The desired position along common candidate dimensions
([development-goal](kb/development-goal.md)): an **event-driven** cycle on
adopter signals, **operational governance delegated to the agent, moving toward
groups of artifacts**: each repo is a cognitive artifact with its own runtime
cycle, each group coordinated by the method through one site where its repos can
be read and its agents used; agnostic to harness and operating system
(ratified by the custodian on 2026-11-14; group site form in
[view-publishing](kb/view-publishing.md)). A declared autonomy scope with
rigorous traceability, control and verification tools, extended gradually and
measurably. The custodian retains oversight of outcomes and decisions on
purposes, territory and delegation ([autonomy](autonomy.md)); **low reading
friction** (a lean compass, views that are easy to consult and reproduce from
sources), a coherent reflective KB, and a propagation loop that closes.

Signals: [delegable reconstruction](i3/delegable-reconstruction.md),
[error as perception](i3/error-as-perception.md),
[view toolchain](i3/presentation-builder-toolchain.md), audit and
`o3/view/build.py --check`. The work is reachable from column `Obj. S` in the
[plan](o1/plan.md).

## Discipline

- Goal pole register, paired with [`world.md`](world.md): Goal is the north,
  World the territory. Form and contract (the intro is the pole rendered by the
  home) in [goal](kb/goal.md).
- Purpose, objectives and pointers to signals; current state lives in threads
  and the plan, measures in sources. Contract in
  [goal-register](kb/goal-register.md), rationale in [goal](kb/goal.md) and
  [development-goal](kb/development-goal.md).
- Human custodian: Stefano. Agents propose deviations; they do not rewrite the
  north.
- Every objective has at least one live signal; every task in `o1/plan.md`
  serves an objective in this register — `exec plan` checks task→objective,
  `eval compare` checks objective→signal/thread.
- The task→objective direction lives in the plan's `Obj.` column, not in a
  list here: the key is the runtime objective **number**, `S` for the
  development Goal ([plan](kb/plan.md)). Numbering is stable: renumbering an
  objective invalidates table keys.
