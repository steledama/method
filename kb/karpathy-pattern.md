---
status: mature
---

# Karpathy pattern

The Karpathy pattern is the LLM-assisted maintenance of a persistent KB: sources
are interpreted and integrated into nodes that correct and link themselves over
time, instead of being retrieved from scratch at every question. Andrej Karpathy
describes it in the «LLM Wiki» gist (April 2026): raw sources, a wiki of
markdown files and a schema such as `CLAUDE.md` that instructs the agent, with
three operations, ingest, query and lint, and good answers filed back into the
wiki.

The method departs from the source on **authorship**. In the gist the LLM owns
the wiki and writes all of it, while the human curates sources and asks
questions. Here the custodian remains the author, and the agent writes within
the authority granted (`consent`). The placement by function and the split
between deterministic checks and judgment are also the method's own; they are
not attributed to Karpathy.

The function of the pattern is to maintain the knowledge system. The method
reads it in Engelbart's augmentation frame (`augmentation-system`), as a
contemporary application of methodology and learning in use. The theoretical
frame and this local practice have distinct responsibilities.

When a source comes in, the LLM extracts its concepts, updates the relevant
nodes, flags tensions and proposes new units only when they have an autonomous
function. The custodian keeps meaning, direction and style; the agent works
within the authority granted. Useful knowledge does not stay scattered in the
chat.

Placement follows function: interpretive syntheses live in `i2/`, the
specifications that prepare a decision in `o2/`, derived representations in
`view/`. Reusable knowledge goes up into the KB, even when it arises from a
synthesis. Atomicity limits the responsibilities of the node; it does not
forbid integrating several sources on the same concept.

Form follows the question: text, table, chart, slide or canvas are chosen for
what they must make understandable. A slide view suits a synthesis to scroll
through, without being the default for every specification (`view`).

Operations:

- ingest: a source enters the system, is synthesized, turned into nodes or
  used to update existing nodes
- query: a question crosses the KB and can produce a temporary answer or a new
  stable node
- lint: the KB is checked periodically for broken links, orphans, missing
  concepts, isolated clusters and inconsistencies
- filing back: syntheses born in chat do not stay ephemeral but are brought
  back into the KB when they have durable value

Relation with source retrieval:

- retrieval at question time and maintenance of persistent knowledge are
  complementary functions;
- an interpreted KB does not replace the sources: high-drift claims must stay
  verifiable;
- the session answer becomes shared knowledge only after its duration,
  placement and reliability have been assessed.

Risks:

- mechanical accumulation of nodes without real understanding
- excessive delegation to the LLM with loss of human authorship
- an operational structure too heavy for the value of the content
- false precision of automatic checks: scripts find structural problems, they
  do not decide meaning

## References

- Andrej Karpathy, «LLM Wiki», GitHub gist `442a6bf555914893e9891c11519de94f`
  (created 4 April 2026): the pattern, its three layers and operations. Read in
  full on 2026-12-29; provenance in the `world.md` register.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [augmentation-system](augmentation-system.md)
- [knowledge-base](knowledge-base.md)
- [zettelkasten](zettelkasten.md)
- [node](node.md)
- [project-structure](project-structure.md)
- [kb-tools](kb-tools.md)
- [connection](connection.md)
- [output](output.md)
- [view](view.md)
- [action-cycle](action-cycle.md)
- [consent](consent.md)
