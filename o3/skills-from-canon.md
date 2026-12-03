---
cycle: dev
---

# Canonical skills instead of forks

A prescription for **every adopter** that forks the method's skills: the
forks of `cycle`, `eval`, `exec`, `commit`, `kb` and `method` give way to one
wrapper per harness and one local profile per skill. The form was piloted in
`sdr` (`dad7430`) and `nixos` (`5622db0`) and judged to hold by the custodian
on 2026-12-03 (task skills from the canon, closed that day, in Git). `sdr`
and `nixos` already adopted it through their pilots. The adopter's session
does the work, with its own rules and custodian; the notes below are clues to
verify locally.

## Why

A fork restates the canon and drifts from it at every canon change: each
`/method` review had to port protocols by hand. With a wrapper the protocol
lives once in the canon and changes reach the adopter through the symlink or
the tag; what is the repository's own lives in its profile, about a quarter
of the fork's size (`nixos`: 349 lines against about 1400).

## What to read first

- `method/skill.md`, «Canonical protocol and local profile»: canon root,
  sections named by the protocol, domain scopes, precedence, what a protocol
  does without a profile or without a register, language.
- `method/../o3/skills/wrapper.md`: the wrapper per harness, `metadata`
  included where the canon has it.
- The six protocols in `method/../.claude/skills/`, each with the list of
  sections its profile may carry.
- The pilots' findings: already corrected in the protocols; their record is
  the Git history of `o2/skills-from-canon.md` in `method`, closed on
  2026-12-03.

## Steps

1. **Map each fork onto its protocol.** Sort the fork's text into restated
   canon (it goes), a section of the profile, a domain scope file the profile
   names, or a rule of `CLAUDE.md` or `autonomy.md` (it goes there). Present
   the map to the custodian before writing.
2. **Language.** What tools and other repositories read stays in English
   verbatim: the criterion keys of `autonomy.md` (`delegated-cycle`,
   `delegation-boundary` and any other key an `Impact-reason:` may cite), the
   section titles of the profiles, the outcome tokens. Prose stays in the
   repository's language. If the history is not in English, `CLAUDE.md` says
   so in one line. Renaming the keys is a change of `autonomy.md`: the
   custodian decides it.
3. **Profiles**: `o3/skills/<skill>.md`, only in the sections each protocol
   lists, with the canon root (`method/..`).
4. **Wrappers** for each harness the repository is worked from, in the form of
   `wrapper.md`, for the forked skills. Domain skills stay local and
   unchanged.
5. **`CLAUDE.md`**: the list of skills names protocols and profiles instead of
   forks.
6. **First round**: the custodian starts `/cycle` in session, in a new session
   if the wrappers are not seen. The forks leave only after the round passed
   with the wrappers, in the same or the next commit: Git keeps them.
7. **Marker**: `i3/method-alignment.md` records this prescription as adopted.

## Notes per adopter

- **`salute`**: six forks plus the domain skill `/diario`; Italian keys in
  `autonomy.md` (`ciclo-delegato`) and an Italian history.
- **`economia`**: six forks; Italian keys in `autonomy.md`.
- **Work adopters** (`nixos-lavoro` and its members `bi`, `danea-auto`,
  `baserow`, `abbinatore`): read on another host, they adopt by tag
  (`v0.11.0`). The coordinator's part of `eval` and `exec` goes in the
  **group role** section, as in `nixos`.

## What to report

Report to `method` only what departs from the pilots, as a case with
situation, behavior and check: a fork's content without a section, a
precedence that went against the contract, a wrapper that did not trigger
(Codex in particular, not yet tested), the acts of a domain procedure in
`perform`, a stop a local register adds that the protocol does not write.

## Closing

The prescription closes when the adopters readable here record it in their
markers (`o3/prescriptions.py check skills-from-canon`); for the others, the
version they declare.
