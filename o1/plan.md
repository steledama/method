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
a dedicated entry point and group site, with dialogue delegated to the
session channel's current tool (a declared exception, since 2026-12-05). The canon has been English only
since `v0.9.0`, and since `v0.11.0` the skills are canonical protocols that
adopters read with a local profile instead of forking; memory for groups comes
next, identity and distribution follow, namely a name and a
versioned package.

## Tasks

| Cycle   | Obj. | Task                      | Dep.           |
| ------- | ---- | ------------------------- | -------------- |
| dev     | S    | Group memory              | w2             |
| runtime | 3    | Incoming channel          | w1             |
| dev     | S    | Project name              | p1             |
| dev     | S    | Beyond a single custodian | ↳ Project name |

Wait (`w`) and pause (`p`) legend, with wake-up and review deadline
(`kb/plan.md`, «Wake-up»):

- `w1` — 2026-12-22: `/intake` was drafted on 2026-12-11 and its only
  remaining step is the test on a real item; #5 came on 2026-12-13, but
  whether `/intake` routed it is not recorded (`o2/incoming-channel.md`, step
  8), and no issue or pull request is open. arrival: an open issue or pull request on `steledama/method`,
  via `/intake route` in `perceive` every round; by: 2027-01-31
- `w2` — 2026-12-24: the extractor and the `recollection` command on `luna`
  are in place (`nixos` `676090b`) and `deck` keeps transcripts 365 days
  since its alignment to `nixos` `30abc59` (declared in `nixos` `1a0c297`);
  collecting from `deck` and the first query on #5 wait for `deck`, which
  suspends and wakes only through the custodian. arrival: `deck` reachable,
  through the custodian or `recollection build` printing it as included; by:
  2027-01-31, review set by the custodian's choice to wait (2026-12-24); the
  earlier 2027-01-12 deletion risk no longer applies
- `p1` — 2026-12-03: the custodian holds the name, with domain and logo, until
  judging the project mature enough to propose it with conviction; at the
  latest before the first publication of the versioned package, after which a
  rename reaches people and registries that cannot be recalled
  (`o2/project-name.md`); by: 2027-02-28

Dependencies follow the specifications: the name blocks only the versioned
package.

## Recurrences

None since 2026-11-23: the monthly `/adottanti` audit is retired
([beyond a single custodian](../o2/beyond-single-custodian.md),
«Decision of 2026-11-23»).

Task details and context live in `o2/`, indexed by [`o2/tasks.md`](../o2/tasks.md).
