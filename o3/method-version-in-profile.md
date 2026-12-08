---
cycle: dev
---

# The version mode in the profile of `/method`

A prescription for **every adopter**, with work only for those adopting at a
tag. `/method` now reads from the profile how the repository adopts the canon
and branches on it in the update step and in the marker step, which used to
pull `main` and advance the marker to `HEAD` whatever «Versions» asked.
Signalled in issue #4 on `steledama/method` by the work group, accepted by the
custodian on 2026-12-08. The adopter's session does the work, with its own
rules and custodian; the notes below are clues to verify locally.

## Why

«Versions» (`kb/method-development.md`) asks an adopter maintained by others
to keep the checkout on the reviewed tag, while the skill pulled and compared
up to `HEAD`. The five adopters of the work group overrode steps 1 and 7 in
their profiles, against the profile contract (`kb/skill.md`: a profile adds,
it never removes; it does not change the marker protocol). A declared mode
ends the override, and a shared checkout says who moves it.

## Steps

1. **Declare the mode** in `o3/skills/method.md` with a `version` section
   (title in the repository's language):
   - `mode: main` for dogfooding on `main` through the symlink;
   - `mode: tag` for adoption at a version, with who moves the checkout:
     `self`, or the coordinator that moves the shared checkout, named by its
     repository.

   Without the section the skill infers the mode from the checkout and says
   so in its report: a `main` adopter may leave it implicit.

2. **Drop the overrides**: the lines of the profile that rewrite the update
   step (pull, fetch, which tag) or the marker step (what the marker advances
   to, when the checkout moves) go away; the protocol now does both.
3. **Marker**: in `tag` mode `i3/method-alignment.md` carries
   `method_version: <tag>` after `method_commit`; this review writes it at
   the reviewed version and records this prescription as adopted.
4. **Local rules on pulling**: a `CLAUDE.md` rule that authorizes pulling the
   `method` checkout holds only in `main` mode; a checkout at a tag moves only
   to a reviewed version.

## Notes per adopter

- **Work group** (`nixos` work instance, `bi`, `baserow`, `abbinatore`,
  `danea-auto`): `mode: tag`. On `svezia` the shared checkout is moved by the
  coordinator `nixos`: `abbinatore` declares the coordinator; whether `bi` and
  `baserow` move it themselves or leave it to the coordinator is the group's
  decision, and only one session should move a shared checkout. `danea-auto`
  has its own checkout on `danea2`: `self`.
- **Custodian's repositories on `main`**: `mode: main` or nothing; only the
  marker record.
