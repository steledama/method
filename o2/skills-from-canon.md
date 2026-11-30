---
summary: "Move method skills from adopter forks to a parameterized canon, as with view builders: each repo keeps its identity in a local file read by the skill. This also makes adoption affordable for people other than the custodian."
cycle: dev
---

# Skills from the canon

## Origin

Opened by the custodian on 2026-11-20, reflecting on the relationship between
`method` and the `casa` instance (`coordinatore-di-gruppi` task, closed, in
Git). `casa` adopts the canon like other repos: it reads nodes and tools live
(`method/` is a symlink, builders and gate run from the canon checkout), while
its state is its own. Skills, however, are copies: about 1,460 forked lines at
commit `ff9af10`, with only paths adapted, to realign by hand through `/method`
after every canon change. The same applies to the eight adopters.

A Git fork of `method` as an instance base was rejected: it would carry history,
development state and copies of `kb/` and `o3/`, with merge conflicts on files
both modify (`world.md`, `goal.md`, plan, indexes) and drifting canon copies that
nobody sees.

## Precedent

Views already made this move: builders were copies in adopters; now they are
canonical and each repo keeps only `o3/view/project.py`
(`kb/view-publishing.md`, «Directly openable HTML and minimal build»).

## Decision of 2026-11-29

The custodian chooses shared canonical skills with local profiles, after
streamlining. Migration must show that substantive domain extensions remain
expressible, not just names and paths; forks remain in use until adoption is
verified.

## Proposed form

- Canonical skills are written in English, the canon's language: their
  translation was decided by the custodian on 2026-11-29
  (English translation, closed on 2026-11-30, in Git), so adopters receive form and
  language in one step.
- Canonical skills are written for any repo, without saying `method` when
  they mean «the repo».
- Repo differences (name, World, recurrences, domain exceptions, local tools)
  live in a versioned local file read by the skill.
- The adopter's skill is a symlink or short wrapper to the canonical copy, for
  each harness (`.claude/skills/`, `.codex/skills/`).
- Skills that remain domain-specific (`/adottanti` here, any group equivalents
  in `casa`) remain local.
- Tools reading adopters already accept a root (`o3/adopters.py --root`, since
  2026-11-24), like `build.py --root`.

## Evidence from adopters

- `casa`, 2026-11-20 (reported via Herdr): its forked `/commit` closes with a
  push «authorized in `CLAUDE.md`, “Remote push”», which an instance without a
  remote cannot do. The local case closed the same day: `casa` opened a private
  remote and authorized push (`5ee6e25`). The general point remains: having a
  remote and authorized push is a repo parameter the canonical skill must
  read, not text to rewrite in the fork.

## Relationships

- Streamlining came first, closed on 2026-11-30 (in Git): `eval` and `exec`
  point to `kb/skill.md`, `kb/interpret.md` and `kb/plan.md` for shared rules,
  and `skill_tools.py repeat` repeats the measure. This task changes where
  skills live, not their length: adopters move from fork to canon in one
  adoption, absorbing the cuts.
- [Beyond a single custodian](beyond-single-custodian.md): an adopter
  other than the custodian cannot manually realign forks.
- In `casa`, `o2/parametrizzare-le-skill.md` is the adopter side.

## Steps and verification

1. Complete skill streamlining and preserve its safeguards.
2. Design the local profile contract including sources, permissions, procedures
   and domain branches; compare it with actual forks.
3. Implement a pilot and verify invocation, rule precedence, authorizations and
   outcomes in at least one adopter, without modifying its queue from here.
   Then prepare adoption through the method's channel.

The task closes when shared protocol and profile are exercised in the pilot and
the adoption path is documented; no fork is removed before local verification.
