---
cycle: runtime
---

# Published canon in the README

The Method section of an adopter's README refers to a published version of the
canon and links to the `method` repository, so it can also be read without a
neighboring checkout, for example on a public repo. The `method/` symlink to
`main` remains an exception for the custodian's repositories practicing the
method on the development host; it supplements the versioned reference rather
than replacing it (`kb/readme.md`, «Method section in adopters»). This emerged
from the adoption of `sdr`, the first public adopter
(`o2/diffusione-oltre-custode-unico.md`, «Adoption of `sdr`»).

The same review places the node catalog in its stage register without exception:
the README points to it and does not host it.

## Adoption in the adopter

1. In the README's Method section, add a link to the published `method`
   repository and the version read: the tag, or `main` through a symlink for
   the custodian's development repos, explicitly declared as such.
2. The link to the `cognitive-artifact-design.md` hub must also work without a
   symlink: point it to the published repository, or add that link alongside
   the local one.
3. If the README hosts the node catalog, move it to its stage register and leave
   a pointer in the README.
4. Record adoption in the marker according to `/method`.

## Adoption criterion

The prescription is adopted when the adopter's marker contains an entry naming
`canone-pubblicato-nel-readme` as adopted, with the adoption commit SHA, and the
README's Method section links to the published canon. Check with
`python3 o3/prescriptions.py check canone-pubblicato-nel-readme`.

This prescription authorizes no act on other people's repositories: each
adopter's `/method` adopts it.
