---
status: mature
---

# Design principles

Principles that govern the architecture and development of the projects that
adopt cognitive artifact design. Universal principles apply to any project
regardless of the domain; code-based principles apply to projects with an
active codebase. Each project can add specific principles in its own README —
a deviation from the universal principles is justified: in an `i3/` thread while
it is an open tension, in the node or register that carries it once settled.

## Universal principles

Applicable to every adopting project, present or future, whatever the domain;
the current territory lives in the `world.md` register.

### Minimalism

No dead nodes, no ungoverned duplicated data, no unused functionality. If
something is not active or relevant, it does not exist in the repository. This
applies to documentation too: a node that describes a removed element must be
deleted or updated.

### Single source of truth

Every piece of data, rule or configuration the project maintains has a
recognizable canonical home. Copies updated independently risk diverging:
secondary representations declare their source and how they stay aligned.
This does not require eliminating independent primary observations, even
discordant ones: each keeps provenance, time and conditions. The synthesis
compares them without erasing them to obtain an apparent unity.

### Traceability

Tensions and decisions still open live in the `i3/` threads with an explicit
rationale. When a decision has settled, the constraint and the conditions for
revisiting it go up into the KB; the thread can close. No important choice
remains rebuildable only by walking through the commits. Traceability is about
the why, not the what: the what is already in the code, in the data and in the
nodes.

### Explicit over implicit

Visible declarations are preferred to hidden assumptions. What could remain
tacit — a dependency, a restriction, a design choice — must be made readable.
The cost of making it explicit is low; the cost of having to rebuild an
implicit assumption months later can be high.

## Principles for code-based projects

Applicable to adopters with an active codebase.

### Reproducibility

The repository declares how to rebuild the system and pins its dependencies
in a verifiable way (lock files, explicit declarations). Secrets, data and
external prerequisites have declared sources and recovery procedures.
Unavoidable manual steps are documented: reproducibility does not require
versioning sensitive material or systems the project does not control.

### Modularity

Each functionality in a separate unit with a clear responsibility. Common
logic is extracted, not duplicated. If two components share logic, it must be
extracted before the duplication creates divergence.

### Idempotence

Operations can be run again on the same data without unexpected side effects.
In case of error or interruption, it is possible to restart without first
cleaning up a partial state.

## Project-specific principles

Each project brings its own specific principles in the README or in a local
node pointed to by the README. The distinction between universal and local
principles must be made explicit: the reader must be able to see at a glance
what belongs to the shared method and what is the choice of the single
project.

Recurring configurations show the form without duplicating the adopters: a
declarative project can constrain the software and hardware allowed; a
pipeline can choose eventual consistency, error isolation and structured
logs; a reflective domain can subordinate theory to practice and treat the
journal as raw material for filing back. The names, state and current
embodiment of these principles stay in the domain repositories.

## Principles for the output layer

Applicable to all projects with an explicit output layer. They derive from
Norman's criteria — visibility, feedback, mapping, constraint — defined as
general criteria in `action-cycle` and `output`, articulated in `specify`.
They are to be used as review criteria, not as aesthetic targets.

When a desired and possible action does not happen, one checks whether the
output layer makes alternatives, constraints and outcomes readable. Inaction
alone does not prove a defect: waiting, observing or giving up can be the
right choice. The criterion is supporting an informed decision and its
eventual execution, to be assessed on real behavior.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [project-structure](project-structure.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [output](output.md)
- [action-cycle](action-cycle.md)
- [consent](consent.md)
