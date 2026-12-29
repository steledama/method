---
status: draft
---

# Presentation

The presentation is the **curated account of the artifact**: a main deck that
explains how the project is made and why, to whoever meets it without walking
through its collections. It is written, not derived. If a view (`view`)
translates a source without becoming a second one, the presentation is itself a
source: a composed argument, with an order, plates and chosen omissions.

## Distinct from the views and from interpretation

Two confusions to keep out.

- **It is not a view.** A view is regenerated and its freshness is a
  mechanical gesture; the deck is written, and its freshness is a judgment:
  when what it tells changes, it must be reread. That is why it does not live
  in `view/`, where everything is generated, but in `presentation/`: the
  `presentation.md` source and the plates next to it. The build renders it in
  `view/presentation.html` and the home links it as an entry of its own.
- **It is not a stage.** The account of the artifact does not interpret the
  signals of the World: keeping it in `i2/` mixes the curated surface with the
  readings waiting for a check, and makes exposition look like
  interpretation. `i2/` stays for the syntheses that interpret the signals.

## Nested deep dives

The main deck can open sub-decks, even on several levels. The home keeps
offering a single entry for the presentation; each level must allow going back
to the one it was opened from and reaching the views. The domain builder
checks that every link to a level has a destination and that every level is
reachable from the main one: a missing reference or an orphan level stops the
build. Local resources stay closed in `view/` according to the contract of the
views.

The syntax of the links, the names of the pages and the navigation are local:
one page per level and levels mounted in the same page are both allowed forms.
The canon does not prescribe a common script. The operational domain pages
outside the presentation stay local in content and form; the repository
declares in `HOME_PAGES` (`o3/view/project.py`) those the home links beside the
presentation, and the group home repeats them on its tile. Custodian's decision
of 2026-12-26, on `salute` alone: the page was not found a second time, and on
the group tile no local workaround was possible.

## Fidelity to the sources

The deck compresses: every slide chooses one tension and leaves others unsaid.
Compression is legitimate as long as what it states stays traceable to a source
of the repository — a node, a synthesis, a register — and does not introduce
theses the canon does not support. A plate that simplifies a concept must
simplify it in the direction of the node, not in the more tellable one
(`verdict`, «The verdict cannot be more certain than the material»). The deck
does not replace the sources: whoever wants the detail opens the pages.

In the adopters the deck can be generated from the data of the repository by a
domain builder (`DECK_BUILDER` in `o3/view/project.py`), instead of being
written in Markdown (`DECK`). The constraint goes from the sources to the deck,
never from the deck to the sources: the builder reads a curated source in
`presentation/`, the registers of `i1/` for the series and the plan for the
deadlines, and does not give form to a stage collection. A builder that reads
`i2/` with a contract of sections or markings is the sign of the inversion: the
collection is written for the deck, the readings become a mold and the data
stop, because what the deck shows is no longer reread as a reading. If the
deck also carries a reading of the World, that stays in `i2/` with provenance
and hypotheses, and the curated source points to it. Where the boundary
between account and interpretation runs is decided by the repository; the
direction of the constraint is not.

## Form

The deck has an exit, because no obvious gesture leads back to the views:
Alt+arrows stay with the browser, Reveal gives up the fragment jump that the
decks do not use, and a fixed link back to the views («← views», in the language
of the repository) is in every deck. It is a common fragment
(`sources.deck_exit`) that a domain builder includes too, and the build breaks
if it is missing.

Reveal, loaded from a CDN without installed dependencies: the HTML opens via
`file://` and the network serves only the framework; for offline use Reveal is
vendored. The deck has a canonical CSS, `deck.css`, the same in every repository
— a clean base on the `white` theme, titles with an accent bar, cover, `hero`
slide and plate —; domain classes live in a local CSS declared in `LOCAL_CSS`.
Plates are cited as `assets/<name>`, have their source next to the deck and the
build copies them into `view/assets/`; a missing plate breaks the build.

Native HTML and CSS are enough for layout and components; inline SVG when
geometric control is needed. Diagram engines such as Mermaid introduce parsers
and runtime dependencies out of proportion for a curated account and are not
part of the default pattern. The PDF for print or distribution comes out of
the deck export and is not versioned.

Connections:

- [view](view.md)
- [view-publishing](view-publishing.md)
- [output](output.md)
- [interpret](interpret.md)
- [verdict](verdict.md)
- [project-structure](project-structure.md)
- [processing-layers](processing-layers.md)
- [affordance-signifier](affordance-signifier.md)
