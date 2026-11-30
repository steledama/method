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
a dedicated entry point, group site and chat. The canon has been English only
since `v0.9.0`; the skills are being streamlined and then made into a canon for
adopters; identity and distribution follow, namely a name and a versioned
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
  real issue, not in advance (`o2/incoming-channel.md`, step 4); arrival: the
  first issue or PR from an adopter on `steledama/method`, seen in session;
  by: 2026-12-31

Dependencies follow the specifications: Skills from the canon parameterizes
already streamlined skills so adopters receive them once; `/cycle` from chat
waits for canonical skills, and group memory starts from its episodes.
Of the translation only the deck illustrations remain, with no dependants. The
name blocks only the package, not the skills' canon. The shared canon is decided; the
migration follows the stages.

## Recurrences

None since 2026-11-23: the monthly `/adottanti` audit is retired
([beyond a single custodian](../o2/beyond-single-custodian.md),
«Decision of 2026-11-23»).

Task details and context live in `o2/`, indexed by [`o2/tasks.md`](../o2/tasks.md).
