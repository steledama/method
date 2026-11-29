---
cycle: runtime
---

# Signal: a perpetual register is a kind of i1, and stage indexes do not classify file natures

Date: 2026-08-01 · Source: nixos — `i1/manutenzione.json`, state produced by
`/manutenzione`.

## Signal

`method/perceive.md` specified one lifecycle: an i1 capture arises on demand,
is **consumed** by an `i3/` verdict (or judged irrelevant), and is then
**removed**; consumed signals accumulating in i1 would be an archive in
disguise, with Git as the archive. Every example in the canon (diagnostic log,
`hw-report.sh` report, transcript) was a **single dated** snapshot: captured
once, evaluated and removed.

`i1/manutenzione.json` in nixos does not follow this lifecycle. `/manutenzione`
writes it every run (package versions compared against `nixpkgs-unstable`,
upstream workaround status tracked in `o1/plan.md`): **one current entry per
branch, overwritten**, never a single event to judge then remove. It has no
moment of consumption; it stays current and present. Two practical reasons
kept it versioned rather than gitignored (the full trajectory is in nixos, not
reproduced here): it calculates each branch's freshness at the next run, using
`git log` as history rather than a growing file, under the same anti-duplication
principle as the canon; and it **synchronizes** freshness among five hosts, in a
multi-host repo where Git is already the synchronization channel.

## Observed friction

The case was resolved locally by analogy, not rule: keep it in `i1/` (it is
valence-neutral signal capture from a system/upstream comparison) but
**explicitly declare** in `i1/perceptions.md` that it does not follow the
standard lifecycle — a named exception, not a silent extension.

Two questions remain open, at different scopes:

1. **The kind itself**: is a perpetual register (skill-owned state, never
   consumed, synchronized between environments via Git) a second legitimate
   kind of i1 alongside a single capture, or does it merit its own name and
   place outside the six-stage cycle? The canon had a similar structural
   precedent elsewhere: the «third kind» of row in `## Scadenze` (a scheduled
   automated run without a date, configuration as source of truth) came from
   the same observation: self-renewing state is not an event to archive. If
   the pattern holds, i1 (and perhaps other stages) may need analogous terms.
2. **The wider question**, explicitly raised by the custodian in the session:
   collection indexes (`i1/perceptions.md`, and likewise `i2/interpretations.md`,
   `i3/verdicts.md`, `o2/tasks.md`, `o3/prescriptions.md`) list contents without
   **explicitly classifying their nature**. A single capture and perpetual
   register coexist in one index, distinguished only by case-by-case prose. If
   heterogeneity is real and recurring, indexes may merit an explicit taxonomy
   of file natures with appropriate names, not only for i1.

## Why it is not generalized here

There is one case (`nixos`, one file). That is not enough to distinguish a true
pattern from a local exception or propose names for missing kinds: a second
real case (another adopter or a second file in the same repo) is needed before
formalizing, the same caution already applied to the meaning-without-artifact
criterion in `world.md`.

No verdict here (i1 is valence-neutral): whether this is a second kind of i1,
whether to extend index taxonomy across stages, and its names are i2→i3
questions in `method`.
