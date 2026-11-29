---
cycle: runtime
---

# English view API

The last Italian names in the Python interface of `o3/view/sources.py` are
English, completing the `english-only` prescription (closed on 2026-11-29,
in Git; the key mapping is in `kb/language.md`) for the adopters whose
domain builders or tests import the module. Nothing changes in the output: the
same contracts, errors and pages; only the names a local script reads.

## Adoption in the adopter

1. Search the repository's own Python (domain builders in `o3/view/`, tests,
   checks) for what it imports from `sources` and rename:
   - `PlanRow.ciclo` → `cycle`, `PlanRow.obiettivo` → `objective`;
   - `TaskDetail.ciclo` → `cycle`, `TaskDetail.sintesi` → `summary`,
     `TaskDetail.decidere` → `decide`;
   - `Thread.ciclo` → `cycle`, `Thread.obiettivo` → `objective`;
   - `_check_direzione` → `_check_direction`, `_check_obiettivi` →
     `_check_objectives`, `_check_legenda` → `_check_legend`,
     `_check_ricorrenze` → `_check_recurrences`.
2. If the repository launches `canon.py`, use `log|distance --from` (was
   `log|distanza --da`).
3. Check with the canon's builders and the repository's own tests:
   `view/build.py --root . --check` and the local test suite.
4. Record the adoption in the marker according to `/method`.

A repository that imports nothing from `sources` and does not launch
`canon.py` adopts it by recording it, with the commit that verified this.

## Adoption criterion

The prescription is adopted when the marker `i3/method-alignment.md` has an
entry that names `english-view-api` as adopted, with the SHA of the adoption
commit, and the view build and local tests pass against the canon. The check
is `python3 o3/prescriptions.py check english-view-api`.

This prescription authorizes no act on other people's repositories: each
adopter's `/method` adopts it.
