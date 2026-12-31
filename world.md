# World

The runtime World of `method` has two faces: the **ten adopting projects**,
from which needs emerge from below and to which propagation returns, and the
**theoretical sources on `gdrive/`**, from which the canon draws its foundation.
The development World is the artifact that keeps the canon, centered on the
`kb/` nodes and their coherence. These roles depend on the cycle observed, not
on versioning: the adopters and the method artifact have a Git history.

Adopters are listed with the surface from which their
`i3/method-alignment.md` markers are read and published view `host:port`. View
accents are not kept here: the coordinator of each group assigns them, unique
within the group (`kb/group-communication.md`, «Accent of the group»). `method` is
a member of the home group since `nixos` `ef0066d`, with its view at
`luna:8002/method/`.
Addresses are copies of the `o3/presentations.nix` register in `nixos` and, for
`danea2`, of `danea-auto`'s `world.md`: each group coordinator verifies what is
actually served.

Only home-repo checkouts (`method`, `nixos`, `economia`, `salute`, `sdr`) live
on `luna`, the home server: they are the only ones `method` reads live. Work adopters are
territory, not checkouts to read: their coordinator `nixos-lavoro` reads them.
Every adopter reads `method` at `main`, from a live checkout pulled like the one
on `luna`: the shared one on `svezia`, its own on `danea2` for `danea-auto`, and
the clone read by the only other person using the method, on `svezia`. None
stays at a tag since 2026-12-31. A repository of the group either adopts the
method in full or keeps no link to it: `manager` and `work-hub` are outside.
`method` is used mainly by the custodian, in two domains of his ([beyond a
single custodian](o2/beyond-single-custodian.md), «Revision of 2026-12-31»).

- **[nixos](https://github.com/steledama/nixos)** — Declarative NixOS
  configuration of home hosts (`luna`, `deck`, `game`; `neve` left the flake
  on 2026-12-19, `nixos` `5f3436b`) and, since 2026-11-23, coordinator of the home group, replacing the `casa` instance deleted that day
  (members today `method`, `sdr`, `salute`, `economia`); private since
  2026-11-23 because the coordinator writes to members — checkout `~/nixos` on
  `luna`; view `luna:8002/nixos/`; the home group site at `luna:8002` runs from
  `~/nixos` (`nixos` `afd5e8d`; chat removed in `0d21610`).
- **[nixos-lavoro](https://github.com/tt-sviluppo/nixos)** — Declarative NixOS
  configuration of the `svezia` server and `norvegia` development workstation,
  separated from the home repo on 2026-11-04 — checkout `~/nixos` on `svezia`;
  work group coordinator: group site at `svezia:8002`, `nixos` instance
  (`nixos-lavoro` `86d23a5`).
- **[bi](https://github.com/tt-sviluppo/bi)** — Business intelligence and data
  synchronization — checkout `~/bi` on `svezia`; view
  `svezia:8002/bi/`, in the work group site.
- **[economia](https://github.com/steledama/economia)** — Personal financial,
  asset and legal management — checkout `~/economia` on `luna`; view
  `luna:8002/economia/`, in the home group site.
- **[salute](https://github.com/steledama/salute)** — Wellbeing, practice,
  philosophy and personal health — checkout `~/salute` on `luna`; view
  `luna:8002/salute/`, in the home group site.
- **[sdr](https://github.com/steledama/sdr)** — Setup Decision Records, the
  reasons for the workstation of which `nixos` is the implementation; public,
  in English, adopted on 2026-11-29 (`sdr` `cb3c091`) — checkout `~/sdr` on
  `luna`; view `luna:8002/sdr/`, in the home group site.
- **[danea-auto](https://github.com/tt-sviluppo/danea-auto)** — AHK/PowerShell
  automation of Danea Easyfatt on a production Windows workstation — checkout
  `~/danea-auto` on `danea2`, where the runtime also runs;
  view `danea2:8001`, listed in the work group site as unpublished.
- **[baserow](https://github.com/tt-sviluppo/baserow)** — Stewardship of the
  company Baserow instance: backups, updates, server migration and contract
  with `bi` — checkout `~/baserow` on `svezia`; view
  `svezia:8002/baserow/`, in the work group site.
- **[abbinatore](https://github.com/tt-sviluppo/abbinatore)** — Django app for
  compatibility between consumables and printer models, including rebrand
  equivalences, feeding the site and `bi`; inherited from Alessio, moving from
  AWS to `svezia` — checkout `~/abbinatore` on `svezia`;
  view `svezia:8002/abbinatore/`, in the work group site.
- **[ecomm](https://github.com/tt-sviluppo/ecomm)** — Development site of the
  Toscana Trading shop, with its theme and the TT Import plugin that brings the
  Danea catalog into WooCommerce; adopted on 2026-12-31 (`ecomm` `e0924d0`) —
  checkout `~/ecomm` on `svezia`; view `svezia:8002/ecomm/`, in the work group
  site once `nixos-lavoro` publishes it.

`crm` was retired on 2026-10-22 by custodian decision: it was being tested,
with no data to retain, and is being removed from all hosts, services and views.
The GitHub repository remains; the matcher passed to the new adopter
`abbinatore`, which joined on 2026-11-16.

## Membrane surfaces

World pole register, paired with [`goal.md`](goal.md): Goal is the north, World
is the territory. Form and contract (the intro is the pole rendered by the
home) in [world](kb/world.md).

- `gdrive/` — host-local gitignored symlink to authoritative World sources on
  Drive (copyrighted books and papers, with regenerable `.txt` working
  surfaces). The physical name describes the surface, to distinguish it from
  the `world.md` register.
- Adopting repositories — local or remote checkouts declared in the territory
  above, not gathered in a root symlink called `world/`: the runtime channel is
  conceptual and operational and does not depend on that path name.
- The **development** World is the method checkout, two of them kept in step
  through GitHub: `luna` at home, which serves the view, and `svezia` at work,
  beside the work adopters; each commits to `main` after a fast-forward pull
  ([CLAUDE.md](CLAUDE.md), «Remote pull»). Nodes, tools and the surfaces that
  make them usable. Edits and commits change it; lint, audit and
  build check observable properties ([world](kb/world.md)).

Adopter territory is indexed here and read by the observatory
([method-observatory](kb/method-observatory.md)); the i1/o3 channel with
adopters is described in [project-structure](kb/project-structure.md).
Periodic snapshots live in `i2/` and their current verdict in `i3/`.

## Sources

Provenance of authoritative World sources: which exact edition informed which
concept ([source-of-truth](kb/source-of-truth.md)). The binaries live in
`gdrive/` (on Drive, gitignored): persistent external raw material outside the
artifact, which does not make them i1. A Perceive capture is versioned in `i1/`
only when the raw material is ephemeral or precision, review and durability
require a stable reflection; books, already persistent and copyrighted, are not
captured. Only their provenance remains versioned below, as the basis of node
`## References` (source fidelity: which book for which idea).

A `.txt` extraction may live beside each binary (made readable using
`pandoc`/`pdftotext`): this is the working surface for ingest, searches and
quotation checks. It is not i2, because it contains no interpretation; nor is
it i1, because it remains ignored with the persistent raw material. The `.txt`
files are regenerated from the binaries:

```bash
pandoc -f epub -t plain "<file>.epub" -o "<file>.txt"   # EPUB
pdftotext "<file>.pdf" "<file>.txt"                      # PDF
```

### Registered sources

- **The Design of Everyday Things** — Revised and Expanded, 2013, ISBN
  978-0465050659. Canonical source for `action-cycle` (ch. 2, the seven-stage
  cycle), `system-image` and `affordance-signifier` (both ch. 1), `goal` (ch. 2)
  and `constraint` (ch. 4). The 2013 revision adds signifiers; affordances were
  already present in 1988. The signifier concept is also documented by the
  author's 2008 text registered below. The EPUB used for distillation was not
  observable on the current `gdrive/` surface as of 2026-09-06: provenance
  remains valid, but verbatim verification is suspended until the copy is
  restored or replaced with a readable primary source.
- **Emotional Design — Why We Love (or Hate) Everyday Things** — 2004, PDF,
  ISBN 978-0465051366. Source of `processing-layers` (the visceral, behavioral
  and reflective levels, a model developed with Ortony and Revelle). The copy
  used for distillation was not observable on the current `gdrive/` surface as
  of 2026-09-06; until restored, the node retains declared provenance but not
  repeatable local verification.
- **Things That Make Us Smart: Defending Human Attributes in the Age of the
  Machine** — Don Norman, original **1993** (Addison-Wesley, ISBN
  978-0201626957). Complete volume available in the **December 2014 Diversion
  Books** reissue (ISBN 978-1-62681-537-7), clean native-text EPUB (`pandoc`
  parse, no OCR), working surface `TTMUS.txt`. Source of `cognitive-artifact`
  (ch. 3 «The Power of Representation»), the comparison with `processing-layers`
  (the two modes of ch. 2, without assuming equivalence with the 2004 model),
  and `cognitive-system` (ch. 6 «Distributed Cognition», alongside
  Hutchins/Clark). Cite by **chapter**, not page: pagination of the 2014 reissue
  differs from the 1993 original. Provenance only here, no `i1/` capture.
- **How Buildings Learn: What Happens After They're Built** — Stewart Brand,
  original **1994** (Viking Penguin), Penguin Books **1995**, native-text EPUB,
  ISBN 978-1-101-56264-2, working surface `HowBuildingsLearn.txt` generated
  with `pandoc`. Source of `pace-layering` for Duffy's operational translation:
  Brand takes Frank Duffy's four layers and expands them into six general-purpose
  «S» layers (Site, Structure, Skin, Services, Space plan, Stuff), then connects
  their hierarchy to slow/fast relationships: slow layers constrain fast ones,
  while fast changes can rise and be absorbed by slow layers when recurring.
  Chapter 2 «Shearing Layers» supports `kb/pace-layering.md`; Brand suffices as
  an operational source for methodological use, while primary Duffy remains a
  non-blocking philological investigation. Cite by **chapter/section**, not
  page, because the working surface comes from the EPUB.
- **The Clock of the Long Now: Time and Responsibility** — Stewart Brand,
  **1999**, Basic Books, A Member of the Perseus Books Group, eISBN
  978-0-786-72292-1, native-text EPUB, working surface `ClockLongNow.txt`
  generated with `pandoc`. Source of `pace-layering` for the civilizational
  generalization: in **«The Order of Civilization»** Brand formulates Fashion/art,
  Commerce, Infrastructure, Governance, Culture, Nature and the dynamics
  «fast learns, slow remembers / fast proposes, slow disposes». Supports
  `kb/pace-layering.md`; cite by **chapter/section**, not page.
- **The Extended Mind** — Andy Clark & David J. Chalmers, _Analysis_ 58(1):7–19,
  1998, DOI 10.1111/1467-8284.00096. Primary source for
  `kb/cognitive-system.md`. Complete author text: Chalmers's HTML page
  (`consc.net/papers/extended.html`) and PDF in Edinburgh's institutional
  repository (ERA, `1842/1312`, 22 pp.), the selected primary surface. Legal
  but copyrighted Oxford/Wiley copy, persistent: provenance only here, no `i1/`
  capture (as for Norman's books). Supports active externalism and parity in
  `kb/cognitive-system.md`. Fidelity note: the author's page has different
  pagination (58:10–23, from a reprint); the canonical journal citation is 7–19.
- **Being There: Putting Brain, Body, and World Together Again** — Andy Clark, A
  Bradford Book / The MIT Press, **1997** (second printing 1997), ISBN
  0-262-03240-6, LCCN 96-11817. Companion to _The Extended Mind_: the paper
  covers belief/memory (Otto), this book covers embodiment and **scaffolding**;
  it is the source for the «artifact as engineered body/environment» claim
  that _The Extended Mind_ alone does not support. Obtained as a PDF with a
  clean **native text layer**, working surface `BeingThere.txt`; no OCR or
  `i1/` capture, provenance only here. Fidelity note: the filename says «1998»
  (probably paperback), but the edition is 1997; cite 1997. Supports
  scaffolding and the «007 principle» in `kb/cognitive-system.md`.
- **Augmenting Human Intellect: A Conceptual Framework** — Douglas C. Engelbart,
  Summary Report **AFOSR-3223**, SRI Project No. 3578, Contract AF 49(638)-1024,
  prepared for the Director of Information Sciences, Air Force Office of
  Scientific Research; Stanford Research Institute, Menlo Park, **October
  1962**. Republished in abridged form as «A Conceptual Framework for the
  Augmentation of Man's Intellect» in _Vistas in Information Handling_
  (Howerton & Weeks eds., Spartan Books, 1963, pp. 1–29). Primary source of
  `kb/augmentation-system.md`. Government/SRI report freely published by the
  Doug Engelbart Institute; available from Internet Archive
  (`1962-engelbart-AHI-framework`) as a scanned EPUB (166 MB, page images with
  OCR layer) and PDF (9 MB). Comparison: the PDF via `pdftotext` (both
  `-layout` and raw) is damaged (broken spacing, missing passages); EPUB OCR
  extracted from `<p>` is clean prose and is the selected **working surface**
  (`1962-engelbart-AHI-framework.txt`); the EPUB and extracted text are the
  available copies. Cite by **section**, not page, given OCR quality. Only
  provenance versioned here, no `i1/` capture. Sections I–IV support H-LAM/T,
  synergism, the Neo-Whorfian hypothesis and bootstrap. §III-A-3 distinguishes
  edge-notched cards already used from associative-link possibilities; the
  imagined demonstration illustrates integration of sources and collaboration.
  Correspondences with method stages are interpretations.
- **Cognition in the Wild** — Edwin Hutchins, A Bradford Book / The MIT Press,
  **1995**. Source of the distributed-cognition ontological foundation in
  `kb/cognitive-system.md`. Scanned PDF with OCR layer, surface `Hutchins.txt`;
  **medium** quality (artifacts such as «suong»→strong, «Corn~ute»→compute,
  joined words): usable for sourcing by concept/chapter, GLM-OCR unnecessary,
  but every verbatim quote must be checked against the scan. OCR-garbled title
  page: ISBN/printing not verified from OCR (cite 1995, MIT Press). Supports the
  unit of analysis beyond the individual, propagation of representational state
  and the synthesis in ch. 9. Only provenance here, no `i1/` capture.
- **Activity, Consciousness, and Personality** — A. N. Leont'ev, English
  translation **1978** (Russian original _Деятельность. Сознание. Личность_,
  1975). Source of `goal` for the **activity / action / operation hierarchy**
  (action ↔ goal, activity ↔ motive, operation ↔ conditions). Obtained from
  **marxists.org** (free and legal), clean native-text EPUB (`pandoc` parse, no
  OCR), working surface `Leontiev-ACP.txt`, full table of contents. Key section:
  **§3.5 «The General Structure of Activity»**. Cite by **section** (the
  marxists.org translation may differ from the Prentice-Hall/Progress 1978
  print edition). Provenance only here, no `i1/` capture. §3.5 supports in
  `kb/goal.md` the distinction between activity/motive, action/goal or conscious
  purpose, and operation/conditions.

### Primary sources accessible on the web

- **Signifiers, not affordances** — Donald Norman, _Interactions_ 15(6),
  November 2008, DOI 10.1145/1409040.1409044.
  [Author text on JND.org](https://jnd.org/signifiers-not-affordances/)
  documents the concept before the 2013 book and recalls the entry of
  affordances into design in 1988. Verified on 2026-09-08 for the chronology of
  `affordance-signifier`; it does not replace the full book chapter.
- **Affordance, Conventions and Design (Part 2)** — Donald Norman, JND.org,
  page dated 17 November 2008.
  [Author text](https://jnd.org/affordance-conventions-and-design-part-2/)
  verified on 2026-09-08 for `constraint`: distinguishes physical, logical and
  cultural constraints, clarifying that the latter can be violated or ignored.
  The [2013 book index published by the author](https://jnd.org/books/the-design-of-everyday-things-revised-and-expanded-edition/)
  confirms ch. 4 and its four-type classification; this check is not equivalent
  to reading the whole chapter.
- **The Computer for the 21st Century** — Mark Weiser, 1991. The
  [UC Irvine copy](https://www.ics.uci.edu/~corps/phaseii/Weiser-Computer21stCentury-SciAm.pdf)
  reproduces an author draft after _Scientific American_ editing, indicating a
  final revision was still due. Opening verified on 2026-09-08 for
  `development-goal`: technologies integrated into practice until they recede
  from attention. Cite the draft's opening without attributing the published
  edition's pagination to it. Its use as the method's telos and queue metrics
  are local interpretations, not Weiser's claims.
- **LLM Wiki** — Andrej Karpathy, GitHub gist created on 4 April 2026.
  [Author text](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), read
  in full on 2026-12-29 for `karpathy-pattern`: persistent wiki maintained by
  the LLM, raw sources and schema, ingest, query, lint and answers filed back. A
  gist can be edited: cite it with the date read. The human authorship kept by
  the custodian is the method's choice, not Karpathy's.

### Sources cited without a local primary surface

- Donald Norman, «Cognitive Artifacts», in J. Carroll (ed.), _Designing
  Interaction_ (Cambridge University Press, 1991), cited by
  `kb/cognitive-system.md`: bibliographic provenance recorded, primary text not
  present in `gdrive/`.
- Niklas Luhmann, «Kommunikation mit Zettelkästen» (1981), and Robert M. Pirsig,
  _Lila_ (1991), cited by `kb/zettelkasten.md`: bibliographic provenance
  recorded, primary texts not present in `gdrive/`.
- Herbert A. Simon (1981), formulation on problem representation reported by
  Norman in _Things That Make Us Smart_, ch. 3: mediated citation for
  `kb/cognitive-artifact.md`, not verified against a Simon original.

### Foundational coverage

The augmentation framework (Engelbart), the Hutchins/Clark part of the
ontological foundation and the Goal hierarchy (Leontiev) have a registered
primary source available locally and distilled in the named nodes. The limits
stated above remain: two Norman works are not observable on the current surface
and some citations have bibliographic provenance but no local primary text. The
register records these limits without turning them into a negative certification
of external availability of the works.
