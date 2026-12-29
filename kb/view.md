---
status: draft
---

# View

The view is a navigable and derived representation: it makes a source of the
project readable without becoming a second source of truth. It is the o2/i2
hinge of the method (cf. `action-cycle`): o2 when it orients a decision, i2
when it is read to give meaning to what it summarizes.

In the method form follows the question: page, comparison table, chart,
canvas and static home are alternative forms, chosen according to what they
must make understood or decided. This node keeps the **discipline of
derivation** — which obligations a view answers to — and the form of the
`view/` folder: the pages that render the sources and the boundary that closes
them. The build that produces them, serving and publishing are in
`view-publishing`. The curated account of the artifact, written and not
derived, is something else and lives in `presentation`.

## Derived view, never a second source

A view is generated from the sources and its content is not maintained by hand
if a canonical source exists. The source stays in the cycle file or in the
stage collection; the view changes the form of reading.

Sources stay pure: collections do not embed the generated HTML, and every
section of the view derives from a single source — so no divergence can be
represented. Which views exist in a repository and what they derive from is a
snapshot of its machine: it lives in the index of the collection that
generates them, not here.

A view maintained by hand is a second source of truth in disguise, even when
it declares itself derived. It does not degrade uniformly: it diverges where
the source moves, that is on the freshest fact — the one for which one opens
it. The damage is not incompleteness but **inversion**: it keeps proposing the
action that the source has just withdrawn. It follows that the right test is
not a sample on the old content, but the comparison with the latest change of
the source.

## Derived implies verified

Generating is not enough when the sources are more than one and can
contradict each other: the generator reads them as a **contract** and exits
with an error instead of producing a plausible output — a value declared twice
that diverges, an unindexed source where the index is the key, a row that does
not resolve to its detail. It is a forcing function (`constraint`), and it
takes the place of the periodic check: structural audits do not cross the
boundary between a view and what it derives from, so the useful question is
not who checks the views but which views are not yet generated — and, among
those generated, which derive from several sources without verifying them.

When the generator meets a source that departs from the majority schema, the
departure is read before normalizing it: it can be a second meaning, and then
it is the contract that admits both forms. Flattening the source onto the form
expected by the parser destroys information silently.

## The contract is structural, not nominal

The indexes of Perceive and Perform can have different editorial headings and
hierarchies depending on the domain. A shared generator must not select content
based on the vocabulary of its own repository: it renders the whole structure of
the source in the declared order, keeping subsections and nesting too. The
contract tells these free headings apart from the nominal keys explicitly agreed
with a parser, such as the columns of the plan or the sections of a register.
The agreed keys are English in every repository, with one spelling each
(`language`); the free headings and the prose follow the language of the
repository.

The supported language and its limits must be explicit. A generator can use an
existing Markdown renderer or a declared subset; in the latter case it rejects
the constructs it cannot render, instead of flattening them silently. Keeping
all the words is not enough if the relation between an element and its
subelements is lost. An extension of the format is checked on these relations
and on the relative links, without normalizing the sources to fit an
incomplete parser.

## Freshness: the view is no older than its sources

The contract checks consistency between the sources **when the generator
runs**, and for this reason it can do nothing against the opposite defect: the
generator that has not been run again. They are two distinct obligations of
the same view — consistent with the sources, and no older than the sources —
and the second is met only outside the generator, in the act that changes the
sources.

The remedy is not describing the sources of every view in a manifest readable
by a tool: the generator already knows them, and a parallel list would be the
second representation that diverges — it is also what makes irrelevant the
difference between a view with named sources and one that collects them with
a glob. The remedy is to **regenerate**, and the price is almost nothing
because generation is deterministic.

Regenerating, however, does not require versioning the output. A versioned view
carries a debt: it must be regenerated in the same act that touches its sources,
its history doubles that of the sources with derived HTML, and the output
depends on the host's toolchain, so a commit made elsewhere brings noise
presented as freshness. And the gesture that was supposed to pay the debt did
not hold: in `economia` an `exec` round changed plan and tasks without
regenerating, and the versioned view, served on the private networks, kept
showing a task already withdrawn. Views are therefore **not versioned**: `view/`
is ignored by git, it is generated from the checkout with the build and
published by the hosts that choose to serve it, each declaring the commit it
renders (`view-publishing`). The obligation of freshness does not disappear: it
moves to where the view is read.

- **Locally** the build renders the working tree, changes and untracked files
  included, and the home declares it as a **preview**: it does not attribute
  what it renders to any commit.
- **In the `/commit` gate** the build stays a **check**: contracts and
  safeguard must pass, but its output does not enter the commit and does not
  replace the published view.
- **The published view** derives from a clean commit and exposes that commit
  (`view-publishing`, «Publishing»): its freshness is the distance between
  the served revision and the remote reference, measurable without opening a
  page.

Rebuilding after an update is done by the host's service. It is not the
host-local hook discarded in the past: that one was undeclared state inside
the repository, which broke silently after a rename; the service is
configuration declared where the host keeps its own (for `method`, the `nixos`
repository), with a readable state, and a failure of it leaves served the last
good view instead of a false view.

## 1:1 pages and perimeter

The canonical view is the **page**: the 1:1 translation of a `.md` into HTML,
with navigation. «1:1» is fidelity to the content and structure of the source
— the whole body, the frontmatter rendered at the top —, not a restriction of
the notion of derived view, which can stay a synthesis or a chart when the
question asks for it.

The rendered perimeter is declared: the `goal.md` and `world.md` registers and
the six collections of the cycle, indexes and items. Left out, for now in every
repository, are the `kb/` nodes, the README and the instructions for the agents.
What `.gitignore` keeps out of the repository stays out of `view/` too, symlinks
are not followed and every repository can exclude by pattern what it does not
want to expose (`EXCLUDED` in `o3/view/project.py`): views can be served, so the
perimeter is also a decision about data.

The pages **mirror the paths of the repository**: `o1/plan.md` becomes
`view/o1/plan.html`. So rewriting the links is mechanical — a link to a source
in the perimeter becomes the link to its page, a link to something not
rendered becomes its label — and the images cited are copied next to the page
at the same relative path. The bonds the contracts verify are made walkable:
the `Obj.` key of the plan and the `objective:` of a thread lead to the stable
anchor of the objective in `goal.html` (`ob-1`, `ob-s`), derived from the key
and not from the title; a task of the plan leads to its specification in
`o2/`.

Navigation is common to every page: the home, the index of the collection and
the entries of the collection as dots on an accent thread, in the order of the
index — the curated sequence, not alphabetical order. On a narrow screen the
bar goes horizontal and tables scroll by themselves.

## Watertight compartment

`view/` opens and is served by itself: no emitted URL leaves the folder.
Anchors, files of the folder and web or mail URLs stay links; `file:` and
paths of a local disk are not external and stay labels. The folder is all
generated: what the build no longer produces is removed, so a deleted source
leaves no orphan page. The builder breaks if an image is missing or a URL
leaves the folder: it is «derived implies verified» applied to the boundary.

Connections:

- [view-publishing](view-publishing.md)
- [presentation](presentation.md)
- [output](output.md)
- [action-cycle](action-cycle.md)
- [constraint](constraint.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [processing-layers](processing-layers.md)
- [project-structure](project-structure.md)
- [affordance-signifier](affordance-signifier.md)
- [karpathy-pattern](karpathy-pattern.md)
- [language](language.md)
- [verdict](verdict.md)
