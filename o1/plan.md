---
cycle: dev
---

# Plan

The Plan stage of the development cycle: open tasks in **execution order**,
with priorities and dependencies. Stable knowledge lives in `kb/`, verdicts
in `i3/` threads, history in Git; only tasks and their planning state stay here.

## Direction

This repository stewards the portable method for distribution to people the
custodian does not know, with groups of repos coordinated by one member. The
coordinator's tools reached groups in `v0.4.0`, and the direction is decided:
a dedicated entry point, group site and chat. The skills are being streamlined
and made into an English canon for adopters, alongside the English-only
migration; identity and distribution follow, namely a name and a versioned
package.

## Tasks

| Cycle   | Obj. | Task                         | Dep.                           |
| ------- | ---- | ---------------------------- | ------------------------------ |
| dev     | S    | Streamline `eval` and `exec` | —                              |
| dev     | S    | English translation          | —                              |
| dev     | S    | Skills from the canon        | ↳ Streamline `eval` and `exec` |
| dev     | S    | Coordinator chat             | ↳ Skills from the canon        |
| dev     | S    | Group memory                 | ↳ Coordinator chat             |
| dev     | S    | Project name                 | —                              |
| dev     | S    | Beyond a single custodian    | ↳ Project name                 |
| runtime | 3    | Incoming channel             | w1                             |

Wait (`w`) and pause (`p`) legend, with wake-up and review deadline
(`kb/plan.md`, «Wake-up»):

- `w1` — 2026-11-24: design the skill that routes contributions on the first
  real issue, not in advance (`o2/canale-in-entrata.md`, step 4); arrival: the
  first issue or PR from an adopter on `steledama/method`, seen in session;
  by: 2026-12-31

Dependencies follow the specifications: Skills from the canon parameterizes
already streamlined skills so adopters receive them once; `/cycle` from chat
waits for canonical skills, and group memory starts from its episodes.
Translation was brought forward on 2026-11-29 because `sdr`, a public English
adopter, reads `kb/`: README, nodes, skills and registers are in English;
collections and parts of the code remain. The name does not block language,
only the package: distribution awaits both. The shared canon is decided; the
migration follows the stages.

## Recurrences

None since 2026-11-23: the monthly `/adottanti` audit is retired
([beyond a single custodian](../o2/diffusione-oltre-custode-unico.md),
«Decision of 2026-11-23»).

Task details and context live in `o2/`, indexed by [`o2/tasks.md`](../o2/tasks.md).
