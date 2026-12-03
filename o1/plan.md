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
since `v0.9.0`, and since `v0.11.0` the skills are canonical protocols that
adopters read with a local profile instead of forking; chat and memory for
groups come next, identity and distribution follow, namely a name and a
versioned package.

## Tasks

| Cycle   | Obj. | Task                      | Dep.               |
| ------- | ---- | ------------------------- | ------------------ |
| dev     | S    | Coordinator chat          | —                  |
| dev     | S    | Group memory              | ↳ Coordinator chat |
| dev     | S    | View publishing           | —                  |
| dev     | S    | Project name              | p1                 |
| dev     | S    | Beyond a single custodian | ↳ Project name     |
| runtime | 3    | Incoming channel          | w1                 |

Wait (`w`) and pause (`p`) legend, with wake-up and review deadline
(`kb/plan.md`, «Wake-up»):

- `p1` — 2026-12-03: the custodian holds the name, with domain and logo, until
  judging the project mature enough to propose it with conviction; at the
  latest before the first publication of the versioned package, after which a
  rename reaches people and registries that cannot be recalled
  (`o2/project-name.md`); by: 2027-02-28
- `w1` — 2026-11-24: design the skill that routes contributions on the first
  real issue, not in advance (`o2/incoming-channel.md`, step 4); arrival: the
  first issue or PR from an adopter on `steledama/method`, seen in session;
  by: 2026-12-31

Dependencies follow the specifications: group memory starts from the
episodes of the coordinator chat; the name blocks only the package, not view
publishing.

## Recurrences

None since 2026-11-23: the monthly `/adottanti` audit is retired
([beyond a single custodian](../o2/beyond-single-custodian.md),
«Decision of 2026-11-23»).

Task details and context live in `o2/`, indexed by [`o2/tasks.md`](../o2/tasks.md).
