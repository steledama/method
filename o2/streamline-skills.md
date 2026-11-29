---
summary: "From the 2026-11-13 repository review: streamline eval and exec skills with measurements, not blindly. The unattended round left the canon on 2026-11-23; measure with o3/skill_tools.py and review cuts item by item."
cycle: dev
---

# Streamline `eval` and `exec`

## Origin

Repository review requested by the custodian on 2026-11-13. Residual cleanup,
one-line indexes, the `kb/view.md` split and the reading map of `kb/plan.md`
are done (in Git since 2026-11-13). Streamlining the two skills remains; it is
not closed by one in-session rewrite.

## State

The skills are about 340 lines each; the `plan` section of `exec` occupies 200.
On a complete reading they are checklists pointing to nodes, and each item comes
from a round's case: repetition of the canon is less than line counts suggest.
Cutting without measurement risks removing a safeguard from the skills and the
adopter forks that must realign.

## Decisions

On 2026-11-13 the custodian decided:

- The pause on cuts tied to observation ended when the unattended round was
  retired on 2026-11-23; measurement before cuts is still required.
- The `o3/` structure stays as it is. The problem was that tools could not be
  found: the index now registers them all and the audit checks it
  (`o3/kb_domain.py`). Moving scripts or prescriptions would cost a
  prescription to the eight, because host units, round permissions and adopter
  skills launch those paths.

## The unattended round in forked skills

Signal from `nixos-lavoro`, 2026-11-23: after the home group, the work group
also gave up the unattended cycle (the `i3/autonomous-cycle.md` thread, in Git
until `2988d7d`), and `eval`, `exec`, `commit`, `cycle` and `plan` carried
many references that each adopter had to prune manually in its fork. The same
day the custodian decided that `danea-auto`, the last user, would leave too:
afterward no known adopter ran the unattended round. Pruning was already done
in four adopters: `nixos-lavoro` (`cycle`, `eval`, `exec`, `commit`,
`manutenzione`, with its divergence from the canon declared in `kb/cicli.md`),
`bi` `7b4a763f`, `baserow` `c57cd83` and `abbinatore` `bfc74d8`.

On 2026-11-23 the custodian decided to **remove** the unattended round from the
canon rather than isolate it: done and released in `v0.3.0`, adopted by the
home repos on 2026-11-23. Measure this task's cuts on the resulting skills,
without waiting for the 2026-12-01 review, which no longer has a round to
observe.

## Steps

1. Use `o3/skill_tools.py` to measure what the skills repeat from nodes and
   which items produced no outcome in recent rounds.
2. Propose cuts item by item to the custodian, with the case each safeguards.
3. Apply and prescribe adoption only if the contract changes.

## Completion criterion

The custodian has decided each cut, applied or rejected with a reason.
