---
cycle: dev
objective: 1
---

# Skills are divided by arm: does the `eval`/`exec` tripartition hold?

The division has been canon since 2026-08-01 (`kb/skill.md`, `status: mature`):
the operational quartet follows Norman's cycle, with `eval` and `exec` each
carrying their arm's three stages as scopes. The node and Git keep the decision's
motivation and history. The open tension here is the wager that rigidity pays
more in self-correcting quality than it costs in writes and invocations, with
its exit clause.

## Full rereading of the tasks (custodian, 2026-12-03)

**`exec plan` rereads every live task before touching the queue, in every
round.** The custodian kept asking in session for a joint review of the plan
task by task: the rounds looked at the delta, `plan` could stop at the
frontmatter and `specify` at the files touched recently, so no stage crossed
every task with the keys gathered by `perceive`, `interpret` and `compare`. The
new step 1b fills the gap inside `plan`, without a new stage: `plan` asks
whether a task is still right, `specify` whether it is written well, on the
files the rereading marked. The extra cost in tokens is accepted knowingly; it
falls under the exit clause below: a candidate symptom of «too much» is step
1b returning only `holds` for many rounds, countable as round commits whose
body carries no rereading line; one of «it paid off» is a correction found by
the rereading and by no other step. `nixos`, `salute` and `economia` ported
step 1b on 2026-12-03 (markers at `0aa52d7`), `economia` every round despite
21 tasks: the measure can be read in four repositories, all under the
canonical protocol since 2026-12-03 (prescription `skills-from-canon`, closed
2026-12-06, in Git). First «it
paid off» case: in the `nixos` round `5622db0` the rereading found a
correction no other step saw, a task missing the coordinator the new profiles
name (declared by `nixos`'s report).

## November verdict (custodian, 2026-11-02)

**The tripartition stays as it is for now.** The custodian decides on counts of
the historical `Esiti:` trailer from the 2026-11-02 audit
(`i3/audit-adottanti.md`, retired 2026-11-23, in Git): no stage is empty in every repository, and long empty
series have a domain or rule explanation (`perform` in the round that does not
execute tasks, since 29 October). The verdict consumes task `p1`. The measure's
limit remains: historical `materia`/`vuoto` says whether a stage produced
anything, not whether distinguishing it from the others helped. The clause
below remains in force without a date. Reopen on a symptom or custodian
proposal, such as splitting skills by stage, discussed that day without a
decision.

## Reassessment verdict (custodian, 2026-09-24)

**The tripartition stays. Correct the clause, not the division.** Material came
from the third `/adottanti` audit (run 2026-09-24, delayed from September 1),
measured per commit in seven repos since 2026-08-01:

- **No symptom of «too much».** No stage is empty everywhere: all repos have
  commits on `i2/` (2 to 32) and `o3/`. The repo using the arm most, `bi`
  (about 15 `eval`/`exec` rounds between 14 August and 23 September), did not
  abandon it: it adapted it. Its rounds write almost only `i3/` and `o2/`
  (i1 = 2 commits, i2 = 5, i3 = 64) because `interpret` lives in scripts with
  the `o3/lib/perception.js` registry. This is the scope consolidation the
  clause anticipated as the first simplification, done spontaneously without
  ceasing to distinguish steps.
- **«It paid off» is documented only in `method`.** The first round remains
  the case (`eval compare` catching two stale `goal.md` snapshots). Adopter
  rounds catch real problems, such as the `bi` OAuth retry regression, but a
  monolithic `eval` would also have found them: compatible with tripartition,
  not proof of it.
- **Absorption cost was not felt.** No trace in `salute` or `economia`; `bi`
  mentioned it only in advance. In the counterfactual, `nixos` autonomous
  skills shrank on their own (`nix-overlay-update` merged into `/manutenzione`).
- **The primary measure did not exist.** Empty outcomes by stage, and with them
  invocations made «only for discipline», were returned in conversation and
  left no trace. No waiting would have made them countable: as written, the
  clause could not trigger in either direction.

The correction: every round closes with a commit carrying an outcome per stage
(historically trailer `Esiti:`, `materia` or `vuoto`; `--allow-empty` if no
files changed), recorded in `kb/skill.md`, canonical `eval`, `exec` and
`/commit`, and propagated through a prescription adopted by all and closed
2026-11-02 (history in Git). The commit is the place, rather than the thread or
marker, because a file updated every round would be a log, and Git is the log.
The current keys are `Outcomes:`, `matter` and `empty` (`kb/language.md`).

**The 2026-11-01 fallback reactivates**, with missing evidence declared: outcome
counts per stage on rounds recorded after adoption, and a reading of the still
silent profile `crm`, whose plan had been still since 2026-08-21. `danea-auto`,
silent until September, has been the repository with most recorded rounds since
2026-09-26. The November verdict uses numbers, not proxies.

## Exit clause, declared before starting

The custodian's stated risk is baroque complexity: a division multiplying
writes, tokens and energy for actions that would naturally happen together. The
wager is that rigidity pays in self-correcting quality, and the three episodes
measure the price of the alternative. But the wager is reassessed, and the
condition is written **now** so three months later it does not depend on who
remembers the promise:

- **When**: no longer a date. The reassessment task was consumed by the
  2026-11-02 verdict (history in Git). The original date (**2026-11-01**) was
  advanced by the custodian to **2026-09-01**; September's judgment, made
  2026-09-24, kept the tripartition and reactivated November with the missing
  evidence declared above.
- **Measure**: the `Outcomes:` trailer of commits closing rounds, counted per
  stage and repo with `git log --format='%(trailers:key=Outcomes,valueonly)'`.
  Historical rounds before the key migration used `Esiti:`; include those when
  reviewing that period. A symptom not readable in this measure must be stated
  with the source making it countable.
- **Symptoms of «too much»**: a stage closes `empty` in _all_ repos for three
  rounds; all-`empty` rounds (`--allow-empty` commits) repeat without change
  to verdict or queue: invocation only for discipline.
- **Symptoms of «it paid off»**: an error caught by a previously absent stage
  (an i2 synthesis corrected because its claim fell, an i1 signal that would
  have remained orphaned, a consumed o3 prescription pruned).
- **What to streamline first**, if streamlining: scopes, not stages — combine
  invocation, do not cease to distinguish steps.

## Reading the measure

Without a date (2026-11-02 verdict), the reading applies at every reopening.
Rounds counted through 2026-11-23 include unattended rounds, now retired: their
fixed frequency may have inflated empty outcomes without proving stages
unnecessary, and the limit is declared where the source does not distinguish
them from in-session rounds. Count of 2026-12-30 on the 61 rounds since
2026-11-24 in `method`, `nixos`, `economia`, `salute` and `sdr` (measured): one
all-`empty` round (`economia` `b5b27c8`), and no stage `empty` throughout in
every repository. Neither symptom of «too much» appears. Check count integrity by comparing recognized
trailers and body lines, recovering the known `baserow` case without duplicates.
