---
stato: maturo
---

# Node

A node is the atomic unit of a text-based knowledge base: knowledge with an
autonomous responsibility, made more understandable and usable by its
connections. The body must be readable on its own; the network makes context,
dependencies and possible paths explicit.

The term "node" stresses this relationality and applies across domains. Humans
and agents can use the same links to find their way: it is a shared interface,
without assuming that their cognitive processes are identical.

Every node has a minimal structure: frontmatter with the maturity state, a
prose body with inline links only where they help, optional sections
(Characteristics, Examples, other custom labels), and a final Connections
section with all links deduplicated and ordered by relevance. The body is meant
to be read — the Connections section is meant to be navigated. Atomicity
concerns not only the topic but also the documentary function: a node should
know whether it is acting as a map, a concept, a reference or procedural
knowledge. The last explains reusable criteria and mechanisms; the runbook set
up to carry out an act lives in `o3/`, even when it is reusable and
long-lived.

Template:

- opening frontmatter with `stato`, unless domain extensions are declared
- H1 with the node title
- definition in one to three paragraphs of prose
- optional sections with a text label and flat bullets
- `## Riferimenti` before the Connections, when the node distills a primary
  source: a single canonical name, so as not to multiply the forms of the same
  function
- final Connections section

Characteristics:

- atomicity: it holds a single idea; too many nested levels signal that it
  should be split into several nodes
- readable prose in the body: an inline link is used deliberately, when the
  context of the link matters to the reader (cf. `connection`)
- explicit interface: the Connections section lists all the neighbors of the
  node, including those already linked in the body
- minimal mandatory frontmatter: `stato` (`bozza`, `iniziale`, `maturo`), or
  the maturity field declared by the repository, with the extension mechanism
  described below; dates live in Git
- English file name, all lowercase with hyphens, singular as the canonical
  form
- prose in the canonical language of the project, declared in the README; the
  other language, if any, lives in a derived twin copy (cf. `translation`)
- mandatory English H1, consistent with the file name and readable outside it
- non-hierarchical sections: prefer text labels and first-level bullets to
  nested headings
- `bozza` state: a useful but incomplete node, to be expanded or better
  connected
- `maturo` state: a stable node, connected and sufficiently autonomous
- no operational history: tasks, temporary checklists and work plans live in
  `o2/`
- permanent present: the KB describes current knowledge; Git keeps the
  history, `i3/` the judgments on tensions still open
- explicit documentary function: split when map, concept, reference and
  procedural knowledge start to share the same file
- living examples: prefer patterns actually embodied in the domain over
  plausible but non-canonical teaching examples
- portable examples: illustrate with the recurring configuration, not with the
  inventory of whoever embodies it today; a per-adopter list inside a node is a
  second representation of the register that drifts silently
- lines wrapped within ~80 columns in the body: text is read and diffed by
  lines, and a paragraph on a single line makes every later change unreadable

## Node frontmatter

```yaml
---
stato: bozza | iniziale | maturo
---
```

The base frontmatter of the nodes is mandatory and minimal: the `stato` field.
It lets the tools tell presence and maturity of a node apart without turning
the KB into a manual database.

`stato` is the only field that earns the obligation because it is a
**judgment that cannot be rebuilt** from any other source. **Dates** —
creation and modification — belong to git and do not go in the frontmatter: a
date recorded by hand would be a second, fragile and unverifiable history (the
tool would check its presence, never its value), and being derivable from the
history it is redundant anyway.

`stato` indicates the maturity of the node:

- `bozza` (draft): a useful but incomplete node, still to be expanded or
  connected;
- `iniziale` (initial): a node just set up or not yet stabilized;
- `maturo` (mature): a stable node, autonomous and sufficiently connected.

Do not add fields such as `updated`, `tags`, `owner`, `priority` or
`depends_on` without an explicit methodological decision. Relations live in
the links, history in git, tasks in `o2/`, priorities and dependencies in
`o1/plan.md`.

The ban hits what is relation, history, work or priority disguised as
metadata — not an **intrinsic attribute of the node**. For the latter the
method sanctions an extension mechanism: an adopter can declare a domain
property beyond `stato` only if it meets **all four** demarcation
requirements. It is **intrinsic**: it describes the node itself, not a
relation to other nodes (that is a link), not history (git), not work (`o2/`),
not priority (`o1/plan.md`). It is **closed-valued and single**: faceted
classification, a finite and declared set of values with only one per node.
This is a choice of the method's schema, not a universal property of
attributes: an open or multiple value does not in itself imply a relation.
Relations to other nodes are expressed as links instead. It is **not
derivable**: it cannot be rebuilt from an existing source of truth, so as not
to open a second fragile history. It is **declared and verifiable**: the set
of allowed values is declared and `kb_tools` checks presence and domain, as it
already does for `stato`.

The extended property is **local to the adopter** — it lives in its `kb/` and
not in the canon, unless it emerges as a portable generalization: what the
method sanctions is the mechanism, not the single property. An example is the
facet `tipo: persona | immobile | successione`, used to tell apart the
entities of a KB about personal assets. Actual values and coverage are checked
in the repository that declares it, without keeping a current snapshot of them
here.

Structural keys follow the language of the repository. An adopter writing in
another language declares in the `kb_tools` profile the name of the maturity
field with its values and the label of the connections footer, for example
`status` and `Connections`; without a profile, `stato` and `Connessioni`
apply.

A domain lifecycle can **take the place** of `stato`, not only sit beside it,
when it does the same job: it is also a judgment that cannot be rebuilt about
how well the node holds, closed-valued and single. A node does not carry two
parallel maturity judgments. The typical case is decision records
(`status: proposed | accepted | superseded`): a proposed decision is a draft,
an accepted one is stable, and a superseded one stays as a historical record
when the choice itself changes. The substitution is declared in the profile
as the maturity field, and `kb_tools` checks its presence and domain as for
`stato`.

Frontmatter belongs to nodes, to operational tasks and to the items of the
stage collections, not to compass, rules, registers or ordinary indexes.
`README.md`, `CLAUDE.md`, `AGENTS.md`, `goal.md`, `world.md`, `kb/kb.md`,
`i3/verdicts.md` and local files such as `stato.md` or `diario.md` must not
have frontmatter. `o1/plan.md` is the exception: it is both the index of the
o1 stage and the current instance of the Plan, so it declares `ciclo:`.

Creation rules:

- create a node when a concept is stable and reusable
- update an existing node when new information strengthens a concept already
  present
- split a node when it holds two ideas that can be queried separately
- split a node when different readers or responsibilities need different paths
- split a node when two operational flows may diverge over time even if today
  they share context
- avoid encyclopedic nodes if the project is personal and operational
- create a new node only when it improves accessibility or semantic stability,
  not just because a concept can be named
- choose the most general and singular name possible
- use terms of the local domain, not technical jargon of the method, except in
  methodological nodes

Connessioni:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [zettelkasten](zettelkasten.md)
- [knowledge-base](knowledge-base.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [connection](connection.md)
- [translation](translation.md)
