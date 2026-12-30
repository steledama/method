# Node index

Static catalog of the KB — the homonymous internal index of `kb/`, read on
demand. Counts and signals are regenerated with `o3/kb_tools.py audit`.

## General method

### Artifact, knowledge and maintenance

- [cognitive-artifact-design](cognitive-artifact-design.md) — Hub of the
  method: design of the complete cognitive artifact for shared human-LLM
  cognition
- [node](node.md) — Atomic unit of the KB: structure, naming, frontmatter,
  Connections footer
- [knowledge-base](knowledge-base.md) — Stable memory of the project and
  cognitive interface for human and agent
- [kb-content-typology](kb-content-typology.md) — What the KB is about (≠ what
  it is for): four regions — ought/is/machine/machine norm — and the center of
  gravity per repository as a diagnosis
- [project-structure](project-structure.md) — Structure of the root:
  components, placement, conventions and bootstrap
- [adoption](adoption.md) — Adopting the method in an existing repository: the
  reading by function across the six stages and the placement table decided
  with the custodian
- [kb-tools](kb-tools.md) — Portable deterministic checks and the boundary with
  interpretive judgment
- [method-observatory](method-observatory.md) — Meta-analysis of the adopting
  projects, from contributions and coordinators: components, tools, skills,
  nodes, health and local tasks
- [cognitive-fidelity](cognitive-fidelity.md) — Structural, factual and
  semantic verification of the adherence to the real project
- [language](language.md) — English as the single language of the canon:
  structural keys always English, labels in the language of the repository
- [design-principles](design-principles.md) — Guiding principles: universal,
  code-based and project-specific

### Theoretical foundations

- [augmentation-system](augmentation-system.md) — Engelbart's system frame
  (H-LAM/T) that holds the giants: synergism, the four means, the bootstrap as
  the ancestor of dogfooding and of the development meta-cycle
- [zettelkasten](zettelkasten.md) — The Zettelkasten method: interconnected
  atomic nodes, emergent structure; functional affinity with Engelbart's
  edge-notched cards, without inferring a genealogy
- [karpathy-pattern](karpathy-pattern.md) — Contemporary (LLM-era) instance of
  the maintenance leg, not a pillar: ingest, query, lint and filing back
- [action-cycle](action-cycle.md) — Six acts between Goal and World:
  execution, evaluation and versioned products
- [affordance-signifier](affordance-signifier.md) — Norman's distinction
  between possible action and signal of where to act; the method applies it to
  the renderings for the human reader and for the agent
- [constraint](constraint.md) — The designed limitation (guardrail): Norman's
  types, structural safeguard below the reflective check, the error made
  impossible or noisy
- [agent](agent.md) — The actor that acts in the artifact: from the human/LLM
  pair to the population of agents
- [agent-as-user](agent-as-user.md) — The agent as a full user of skills,
  prompts, permissions and scripts: specifics, denial as perception
  (constraint or gap), the ban on signs, review criteria
- [system-image](system-image.md) — Norman's triangle: the whole artifact
  supports the agents' understanding; the KB is its formalized core
- [processing-layers](processing-layers.md) — Visceral, behavioral and
  reflective levels as a lens on the cycle
- [cognitive-artifact](cognitive-artifact.md) — External cognitive tool
  (Norman/Hutchins): experiential vs. reflective cognition; naturalness as a
  criterion of the output
- [cognitive-system](cognitive-system.md) — Dynamic coupling (Hutchins) of
  artifact, human and LLM; the artifact/system/method tripartition; asymmetry
  of the agents

### Poles, arcs and representations

- [goal](goal.md) — Motive/goal/operation hierarchy (Leontiev): the goal as
  Norman's open boundary and the KB that informs it without generating it
- [goal-register](goal-register.md) — Contract of the Goal pole in the root:
  objectives, pointers to signals, human custody and task→objective direction
- [development-goal](development-goal.md) — The Goal pole of the development
  cycle: common candidate dimensions (friction, autonomy, temporality, fidelity) and
  desired position; the domain chooses the gradation, use tests the
  dimensions
- [world](world.md) — The pole the cycle acts on, distinct from the versioning
  of the medium; membrane, i1/o3 reflexes and the boundary between runtime
  assets and substrate
- [world-register](world-register.md) — Contract of the World pole in the
  root: territory, surfaces, provenance, availability and limits of the
  sources
- [development-meta-cycle](development-meta-cycle.md) — The meta-cycle that
  changes the machine used by the runtime
- [action-cycle-matrix](action-cycle-matrix.md) — Falsifiable protocol to test
  the cycle in the artifacts
- [output](output.md) — Execution arc from the Goal to the World
- [input](input.md) — Evaluation arc from the World to the Goal
- [perceive](perceive.md) — Relevant and valence-neutral i1 capture of the
  signal
- [interpret](interpret.md) — i2 interpretation before the judgment of
  stability
- [nostradamus-corner](nostradamus-corner.md) — Optional register of signed,
  falsifiable bets in `i2/`, reviewed every round, that measures calibration
  and moves no decision
- [specify](specify.md) — o2 specification that makes actions and constraints
  controllable
- [perform](perform.md) — o3 act or prescription at the membrane of the World
- [compare](compare.md) — i3 judgment against the Goal or triage of a new Goal
- [view](view.md) — Discipline of derivation: the view is not a second source,
  the generator checks the contract between the sources, the output is not
  versioned; 1:1 pages, perimeter and watertight compartment
- [view-publishing](view-publishing.md) — How views reach a reader: minimal and
  deterministic build, service on the private networks, publishing from a
  clean commit, group site
- [presentation](presentation.md) — The curated account of the artifact: a
  deck written and not derived, distinct from views and interpretations,
  faithful to the sources
- [connection](connection.md) — Linking strategies between nodes: footer
  always, inline when deliberate, and the reasons for the choice
- [pace-layering](pace-layering.md) — Layers with different frequencies of
  change (Duffy, Brand): decoupling rhythms without confusing them with
  function

### Development and governance

- [method-development](method-development.md) — The two movements (bottom-up
  and top-down) in alternation and cross-examination; versions and
  contributions
- [group-communication](group-communication.md) — How the repositories of a
  group and their sessions communicate: principles and channels independent
  of the tool, session messages by capabilities, then the current tool,
  chosen in `sdr`, as the canon's only declared tool exception
- [recollection](recollection.md) — The group's episodes derived from
  transcripts outside Git, distinct from versioned memory: conditions, form,
  access modes, and a host that leaves takes its episodes
- [consent](consent.md) — Recognizing the authority already granted, asking
  for consent when it is missing and respecting its scope; twin on the
  verification side

## Components of the recipe

- [claude](claude.md) — Operational constitution for agents: rules of action,
  constraints and bootstrap
- [readme](readme.md) — The compass of the artifact: it orients and points,
  it does not store; entry for human and LLM
- [plan](plan.md) — Supervisable queue of future work: order, objectives and
  dependencies
- [wait](wait.md) — What the plan waits for, who makes the next move and how
  the wake-up is recognized and reviewed
- [recurrence](recurrence.md) — Work that comes back: its table in the plan,
  who closes an occurrence and the check of deadlines and recurrences
- [tasks](tasks.md) — Temporary operational specifications of the substantial
  open tasks
- [verdict](verdict.md) — Current judgment on the tensions open with respect
  to the goals
- [git-history](git-history.md) — Verifiable history of changes and diffs
- [skill](skill.md) — Recurring invocable capabilities and their boundaries
  with respect to tasks, nodes and cadences
- [skill-composition](skill-composition.md) — Two levels of skill
  composition: composite, base and branch; two rules without exceptions, cost
  of the list and measure
- [source-of-truth](source-of-truth.md) — Sources against which to check what
  the KB says
