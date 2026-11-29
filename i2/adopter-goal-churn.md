---
cycle: dev
---

# Goal register churn comes more from work state than numbers

Synthesis of perception `i1/fotografie-ad-alto-churn.md` (`0e5c6e8`, consumed
by the verdict in task commit `6a5ef01`, implemented by the
`goal-senza-fotografia` prescription closed 2026-10-09): the custodian proposes
that `goal.md` contain only objectives and that high-churn numerical snapshots
leave the register and perhaps Git. This measures how much and what actually
changes in the eight repos' `goal.md` files.

## Measurement

History of `goal.md` on `origin/main` from 2026-08-09 to 2026-10-08, after a
2026-10-08 `git fetch`. Each commit is classified by comparing the **north's
skeleton** before and after: purpose (intro), headings, objective descriptions
and bold sub-objective headings. If the skeleton and development Goal do not
change, the commit touched only signals and work state, called «snapshot only».
All quantities are **measured** from Git history; classification is heuristic,
with six commits checked by hand.

- **How much**: 118 commits to `goal.md`, 9% of the eight repos' 1,062 commits
  in the window. Weight varies: `danea-auto` 20 of 81 (25%), `method` 32 of
  145 (22%), `crm` 11 of 66, `baserow` 3 of 26, `economia` 8 of 83, `salute`
  13 of 126, `bi` 16 of 230, `nixos` 15 of 305 (5%).
- **What**: 87 commits (74%) are snapshot only, 16 touch only the development
  Goal, 15 (13%) change the north.
- **Numbers**: of the 87, only 16 introduce measurements copied from a source —
  ratios, percentages, counts, durations — concentrated in `danea-auto` (10,
  clean rate) and `bi` (5, pruning and drift counts). In the other six repos
  measurements appear in one commit.
- **The rest**: 71 commits change qualitative state — a prescription opened or
  closed, work reaching steady state, a verified RPO, a dated fact. In `method`
  all 29 snapshot-only commits are of this kind; 16 of its 32 `goal.md` commits
  touch prescriptions or adoptions, state already in `o3/prescriptions.md` and
  the historical `i3/audit-adottanti.md`.

## Readings

- **High-churn numbers exist, but are local.** In `danea-auto` half of
  `goal.md` commits update a measure already in the `export_master` log: this
  is the perception case, and deriving it when rendering would remove most of
  that churn. Elsewhere numbers are rare.
- **Widespread churn is work state, requested by the canon.** The measured
  version of `kb/goal-register.md` requested the state of work serving each
  objective: steady, event-driven or with an open front. State is a judgment,
  not a number, and the custodian asks to version judgments. The measurement
  shows a different problem: that judgment often also lives in the `i3/`
  thread, plan or `o3/`, and `goal.md` copies it. Churn comes from the **second
  copy**, not the nature of the data.
- **The north changes little and is recognizable.** Fifteen of 118 commits
  touch the skeleton, and deterministic comparison separates them from the
  others. Under the then-current contract, an autonomy criterion based on the
  file alone would often confuse north and state; the skeleton separated them
  with the limits below. After separating state from the register, that ratio
  does not automatically transfer to the new contract: changes in purposes
  still need distinguishing from maintenance of pointers to signals.

## Limits

- The measurement rule is narrow: it excludes dates, SHAs and paths, and may
  miss a ratio written like a date (`24/24`). The count of 16 is a minimum.
- The skeleton does not distinguish wording from substantive change: how many
  of the 15 north commits really moved an objective was not checked.
- It was not checked commit by commit which other surface already held copied
  state: the second copy is demonstrated in `method` and indicated in other
  repos by the sample.
- Two-month window, in which `baserow` and `danea-auto` had recently entered
  the observatory.
