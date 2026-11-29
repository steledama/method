---
status: mature
---

# Connection

The connection is the way a node opens onto the network of the knowledge
base. In markdown it can be expressed with two strategies: inline links in the
body of the text or links gathered at the end of the node in a dedicated final
section. The choice is not purely aesthetic: it changes the way the network is
written, read and navigated, both by a human and by an LLM.

Inline: the link appears exactly where the concept is mentioned. The reader is
signaled the link in the context in which it is relevant. The text takes on
the rhythm of a hypertext network navigable at once. The cost is visual
fragmentation: the body of the node becomes harder to read as prose, the same
node can appear several times creating noise, the full list of neighbors is
never visible at a glance.

Footer: all the connections gathered in a dedicated final section, separate
from the body of the node. The body becomes pure prose, readable without
interruptions; the Connections section is the explicit interface of the node
toward the network. The cost is the loss of the immediate context: the reader
has to go to the bottom to know where they can navigate. This cost is low for
an LLM (which reads the whole node in one pass) but more felt by a human who
reads by scrolling.

The two strategies do not exclude each other. The footer is the interface of
the node, and stays mandatory: it makes the set of connections visible and is
the basis of the deterministic checks (backlinks, orphans, deduplication,
renames). The inline link is a deliberate choice added to the footer, when the
context of the link matters to the reader. It weighs above all for a human
reader who scrolls, for example a public repository read on GitHub. The path
«understand, then navigate» is an interface choice, not a universal
description of how humans and LLMs think, and does not by itself justify a
ban. Ordering by relevance requires judgment.

Inline:

- the context of the link is in the text (one knows why it is linked)
- immediate navigation while reading
- the same target can appear several times (visual noise)
- list of neighbors not readable at a glance
- manual maintenance costly for the human

Footer:

- body of the node readable as pure prose
- explicit and scannable interface of the node
- maintenance delegable to the LLM (deduplicate, order)
- consistent with the network structure: first understand the node, then
  assess the neighbors
- the context of the link is not explicit in the text

Rules of the project:

- every node has the final Connections section, with all its neighbors
- an inline link is allowed and its target also appears in the footer: the
  check is deterministic
- inline serves when the reason for the link lies in the sentence: a
  definition at the first mention, a source, a reference that explains a why
- link the first mention, not every repetition, and avoid chains of links in
  dense prose; a node that reads well without inline links stays without them
- the reference in backticks («cf. `node`») remains a legitimate form, when
  naming the neighbor is enough
- the connections in the footer are deduplicated
- the connections point to relative file names in the same folder when they
  are nodes of the same KB
- cross-folder links between kb/ and other directories are avoided in nodes
- the README can link freely to the nodes because it is an index, not a node
- `o2/` can link to `kb/` with an explicit path when operational context is
  needed
- renames require updating the links and an audit

Ordering:

- first the nodes most directly needed for understanding
- then the nodes of context or method
- avoid lists that are too long if the node does not really talk with all the
  targets
- a node without backlinks is a signal to evaluate, not automatically an error

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [zettelkasten](zettelkasten.md)
- [node](node.md)
