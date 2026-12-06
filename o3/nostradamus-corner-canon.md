---
cycle: dev
---

# The Nostradamus corner under its canonical name

A prescription for **every adopter**, light for most: the register of bets
enters the canon as [Nostradamus corner](../kb/nostradamus-corner.md), an
optional file `i2/nostradamus-corner.md` that `eval interpret` reviews every
round. Proposed in issue #1 on `steledama/method` from `sdr`, accepted by the
custodian on 2026-12-06. The adopter's session does the work, with its own
rules and custodian; the notes below are clues to verify locally.

## Why

Two repositories already kept such a register under two names, and the
`eval` protocol could not find it in either without a local rule. With one
name and one shape, the protocol reads the open bets of any repository, and a
reader moving between repositories recognizes the corner at once.

## Steps

1. **Without a corner**: nothing to create; a repository gets its corner with
   its first bet. Record the prescription as adopted in the marker.
2. **With a register of bets under another name**: rename it to
   `i2/nostradamus-corner.md` with `git mv`, so that the history follows; the
   content stays in the repository's language. Update the entry of the `i2/`
   index and every link to the old path.
3. **Shape**: compare the register with «Shape» in the node: house rule, the
   fields of every bet, wrong bets kept, frozen formulation. What the register
   adds beyond it stays; what it lacks is added only if the custodian agrees.
4. **Review**: a local rule that sent `interpret` to the register by its old
   name, in a profile or in the register itself, now names the canonical file
   or goes away, since the protocol reads it.
5. **Marker**: `i3/method-alignment.md` records this prescription as adopted.

## Notes per adopter

- **`economia`**: `i2/angolo-nostradamus.md` is renamed; its «Presidio delle
  previsioni» section already says what the protocol now does, and can shrink
  to the repository's own rules.
- **`sdr`**: the corner already has the canonical name; check the shape and
  record.
- **Work adopters**: adopt by tag (`v0.13.0`).

## What to report

Report to `method` only what departs from the node: a field of the bets that
the shape lacks, a bet that a review resolved without evidence, a register
the protocol did not find.

## Closing

The prescription closes when the adopters readable here record it in their
markers (`o3/prescriptions.py check nostradamus-corner-canon`); for the
others, the version they declare.
