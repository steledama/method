---
stato: iniziale
---

# Translation

An artifact read in two languages keeps only one of them as the source of
truth. The README declares the canonical language; the other is a derived
copy, like a view: the source is what counts, and a difference between the two
is resolved by correcting the copy. Two languages maintained on equal terms
double every write and leave unanswered the question of which of the two tells
the truth.

The copy is a twin file next to the source, with the language code before the
extension: `node.it.md` next to `node.md`. Proximity makes visible which
source has a copy and which does not, and the copy does not enter the node
inventory: it has no `stato`, no catalog entry, and is named after its source.
Its frontmatter carries only `fonte:`, the git blob hash of the source it
derives from: a fingerprint of the content, not a date or a commit, which
stays true even when source and copy change in the same commit.

Only the surface read from outside is translated: README, nodes and deck. The
working collections, the registers, the operating rules and the skills live in
the canonical language only, because the cycle rewrites them at every round
and a copy there would double the work without a reader asking for it. The
language of the files is distinct from that of the conversation with the
custodian, which stays theirs.

## Alignment

- the agent produces the copy from the source and writes into it `fonte:` with
  the current hash (`o3/translations.py fonte <file>`);
- a deterministic check compares `fonte:` with the hash of the source: a copy
  that lags behind is a declared delay, it is reported and does not stop the
  commit;
- a copy without a source or without a valid `fonte:` is a structural error
  and stops the commit;
- a missing copy is not reported: translation proceeds in batches, starting
  from the front door (README and hub);
- the links of a copy point to the twins when they exist, otherwise to the
  sources.

## Glossary

The vocabulary of the method has a fixed English rendering, so that the same
word comes back the same in every node. The custodian fixes the rendering; a
new term enters here with the batch that introduces it. The entries below were
proposed by the agent with the first batch, on 2026-11-29, and hold until the
custodian changes them.

- custode → custodian
- adottante → adopter; adottare → adopt; recepire una prescrizione → adopt
  a prescription
- canone → canon; prescrizione → prescription
- Mondo → World; Goal → Goal; register → register; membrana → membrane
- stadio → stage; collezione → collection; filo → thread; verdetto → verdict
- cruscotto → dashboard; bussola → compass; vista → view
- delega → delegation; giro → round
- osservatorio → observatory; coordinatore → coordinator; gruppo → group
- ciclo d'azione → action cycle; meta-ciclo di sviluppo → development
  meta-cycle
- copia gemella → twin copy

## Adaptation to the domain

A monolingual repository has no twins and pays nothing: the check finds zero
copies. The choice of the canonical language and of the translated perimeter
is local to the adopter and is declared in its README.

Connessioni:

- [view](view.md)
- [node](node.md)
- [readme](readme.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [kb-tools](kb-tools.md)
- [presentation](presentation.md)
- [project-structure](project-structure.md)
