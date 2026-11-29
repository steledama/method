---
status: mature
---

# Source of truth

A source of truth is what a claim of the KB is checked against. It can be
code, configuration, JSON, an authoritative document, a database, a structured
output or a manually maintained map.

The source of truth prevents the KB from becoming a plausible but unanchored
description. In code-based projects it can coincide with technical files; in
financial projects with documents and compiled JSON; in reflective projects
with textual sources, processed corpora or declared interpretive choices.

Rules:

- it must be explicit when a fact has high drift
- it must be distinct from the interpretive synthesis of the KB
- it can be technical, documentary or human depending on the domain
- it does not necessarily have to be versioned: authority, persistence, backup
  and version control are distinct properties
- the **provenance** of the authoritative world sources (which edition holds
  up which node) is versioned in the sources section of the `world.md` register
  and feeds the `## References` of the nodes
- it must be linked from the `world.md` register and from the high-responsibility
  nodes
- it feeds the checks of cognitive fidelity
- not all nodes require the same intensity of verification

## Cases observed in the adopters

Four recurring configurations, not the inventory of the territory (which lives
in the `world.md` register):

- **declarative configuration** — the source is the code itself: flakes,
  modules, profiles, filesystem. It is the most verifiable case, because the
  sources can be read directly by the scripts.
- **integration of external systems** — next to local scripts and
  configurations live management systems, e-commerce and remote sheets. The
  difficulty is telling the local technical sources from the external systems,
  not always exportable nor queryable at will.
- **high-responsibility non-code domain** — the authoritative source for the
  analysis can be data compiled by parsers and **not versioned**, while Git
  keeps parsers, rules and presentations but not the granular state. Here
  provenance and temporality weigh more than automatic verifiability.
- **reflective domain** — processed textual sources, raw material and personal
  practice: the source is less mechanical and interpretive traceability
  matters more than automatic fact checking.

The comparison prevents a generalization that is too technical. "Source of
truth" does not always mean code: it can be a JSON produced by parsers, an
external table, a legal document, a textual source or a declared interpretive
choice. A decision of the custodian is primary for what it decided, it does not
on its own prove an external fact; a synthesis is not checked against a copy of
itself. The documentary format does not reduce the authority of a contract or
of an original: what counts are provenance, independence and relevance to the
claim.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [world](world.md)
- [world-register](world-register.md)
- [kb-tools](kb-tools.md)
- [knowledge-base](knowledge-base.md)
