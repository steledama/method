---
summary: "Cuts to eval and exec decided and applied on 2026-11-30 on a measure; open only on whether the repetition measure becomes a tool in o3/skill_tools.py."
cycle: dev
---

# Streamline `eval` and `exec`

## Origin

Repository review requested by the custodian on 2026-11-13. Residual cleanup,
one-line indexes, the `kb/view.md` split and the reading map of `kb/plan.md`
are done (in Git since 2026-11-13). Streamlining the two skills remains; it is
not closed by one in-session rewrite.

## State

The skills went from 322 to 266 (`eval`) and from 341 to 292 (`exec`) lines
with the cuts of 2026-11-30; `kb/skill.md` grew from 156 to 176 to host the
shared rules. Cutting without measurement risks removing a safeguard from the skills and the
adopter forks that must realign.

## Measure of 2026-11-30

All figures measured on `41bf437`; the shingle script is session output, not a
tool. Step 2 below brings the repetition measure into `o3/skill_tools.py`.

- **Verbatim repetition of nodes is low.** Six-word shingles of each section
  found in `kb/`: 0–10% per section. The highest is `eval` `interpret` (10%,
  61 shingles from `kb/interpret.md`), then `exec` `plan` steps 3 and 2 (6%
  and 5%, from `kb/plan.md`). Paraphrase escapes this measure: reading shows
  `interpret`'s three paragraphs (pending hypotheses, reading that does not
  move, hypotheses formed in the round, about 50 lines) restate the body of
  `kb/interpret.md` nearly whole, and «is it state, not log?» restates
  `kb/compare.md`.
- **The largest repetition is between the two skills.** The preambles are 73
  (`eval`) and 72 (`exec`) lines; 33 of the 64 non-empty `eval` preamble lines
  are identical in `exec` (outcome trailer, common gate, closing and
  commit moment), 57–61% of their shingles. They share almost nothing
  verbatim with `autonomy.md` (1%), which says the same in other words.
- **Outcomes per stage** (`Outcomes:` and `Esiti:` trailers since
  2026-10-01, 53 commits, of which 3 from 2026-11-23 on): `matter` in
  perceive 34/46, interpret 17/48, compare 41/47, plan 15/47, specify 31/48,
  perform 8/46. Rounds before 2026-11-23 include unattended ones.
- **Items in round bodies** (52 `docs(cycle|ciclo)` commits since
  2026-10-01, pattern search in English and Italian): the 3b lenses, goal
  formation, delegation cases, `probe:`/`arrival:`/`by:` wake-ups and still
  decisions are never named; the inverse handoff once, orphan signals once,
  recurrences 10 times. Limit: an item that checks and finds nothing leaves no
  trace, so absence of mention does not show the item is useless, only that
  it did not produce a named outcome.

## Decisions

On 2026-11-13 the custodian decided:

- Measurement before cuts is required: each item came from a case, and a cut
  without measure can remove its safeguard.
- The `o3/` structure stays as it is. The problem was that tools could not be
  found: the index now registers them all and the audit checks it
  (`o3/kb_domain.py`). Moving scripts or prescriptions would cost a
  prescription to the eight, because host units, round permissions and adopter
  skills launch those paths.

On 2026-11-30, on the measure above, the custodian approved three cuts and
kept one item:

- **Shared preamble**: outcomes, minimum, skipped stage, closing and commit
  moment move to `kb/skill.md`, «Canonical skills and stages»; each skill keeps
  the trailer example, a pointer and a short common gate. The risk named was a
  pointer nobody follows (`nixos`, 2026-11-07); the minimum of each stage stays
  written in full in its section.
- **`interpret`**: pending hypotheses and hypotheses formed in the round keep
  their gestures; the rule points to `kb/interpret.md`. The search now names
  the final report and «only», «all», «none», as `41bf437` put in the node.
- **`exec plan`, step 2**: the four items on deadlines, recurrences and
  wake-ups become one, which runs `deadlines.py` and points to `kb/plan.md`.
- **Kept as they are**: the 3b lenses (in the skills since `3a49e5b`,
  2026-06-25) and goal formation, never named in `method`'s rounds. Their
  originating cases were not verified: the 3b commit names none.

The contract with adopters does not change: no prescription, a line in the
next release notes.

## Scope

Every cycle now runs in session, started by the custodian: the unattended
round left the canon in `v0.3.0` (history in Git). Cuts are measured on the
current skills and judged for the in-session round only; an item that served
only the unattended round is already gone, and one that looks like it does is
a candidate to check, not to keep by inertia.

## Steps

1. Proposed, not decided: bring the repetition measure (six-word shingles per section against `kb/`
   and between skills) into `o3/skill_tools.py`, with a test, so the next
   review repeats it instead of rebuilding it.

## Completion criterion

The custodian has decided each cut, applied or rejected with a reason: met
on 2026-11-30. The step above is a proposal awaiting the custodian; if
rejected, the task closes.
