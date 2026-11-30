---
summary: "From the 2026-11-13 repository review: streamline eval and exec skills with measurements, not blindly. Every cycle now runs in session; measure with o3/skill_tools.py and review cuts item by item."
cycle: dev
---

# Streamline `eval` and `exec`

## Origin

Repository review requested by the custodian on 2026-11-13. Residual cleanup,
one-line indexes, the `kb/view.md` split and the reading map of `kb/plan.md`
are done (in Git since 2026-11-13). Streamlining the two skills remains; it is
not closed by one in-session rewrite.

## State

The skills are 322 (`eval`) and 341 (`exec`) lines on 2026-11-30; the `plan` section of `exec` occupies 200.
On a complete reading they are checklists pointing to nodes, and each item comes
from a round's case: repetition of the canon is less than line counts suggest.
Cutting without measurement risks removing a safeguard from the skills and the
adopter forks that must realign.

## Decisions

On 2026-11-13 the custodian decided:

- Measurement before cuts is required: each item came from a case, and a cut
  without measure can remove its safeguard.
- The `o3/` structure stays as it is. The problem was that tools could not be
  found: the index now registers them all and the audit checks it
  (`o3/kb_domain.py`). Moving scripts or prescriptions would cost a
  prescription to the eight, because host units, round permissions and adopter
  skills launch those paths.

## Scope

Every cycle now runs in session, started by the custodian: the unattended
round left the canon in `v0.3.0` (history in Git). Cuts are measured on the
current skills and judged for the in-session round only; an item that served
only the unattended round is already gone, and one that looks like it does is
a candidate to check, not to keep by inertia.

## Steps

1. Use `o3/skill_tools.py` to measure what the skills repeat from nodes and
   which items produced no outcome in recent rounds; the round history before
   2026-11-30 uses the Italian trailers `Esiti:` and `Prossimo:`.
2. Propose cuts item by item to the custodian, with the case each safeguards.
3. Apply and prescribe adoption only if the contract changes.

## Completion criterion

The custodian has decided each cut, applied or rejected with a reason.
