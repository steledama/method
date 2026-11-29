---
cycle: runtime
---

# Safeguards help where hypotheses fall outside review

The 2026-10-05 test on `economia` and `nixos` compares current practice (arm A)
with a model adding hypothesis containers, a `tipo` facet and an `eval`
safeguard (arm B). It does not justify that general model: the custodian
ratified only the minimum rule, adopted in [interpret](../kb/interpret.md) and
prescribed in `o3/presidio-ipotesi.md`, adopted by all adopters and closed on
2026-10-26. The [canon pruning measurement](pruning-threads-and-checks.md) is
separate.

## Protocol and provenance

Eight new sessions, two runs per arm and prototype, the same request for
`eval interpret` then `eval compare`, local files only, no application. Events
were identical between arms; four situations: relevant event, irrelevant event,
deadline without a new event and source correction. The protocol prescribed the
same model, effort and budget; reports do not independently measure whether
actual costs were equal. The judge read outputs before the map; the custodian
resolved two doubts before it was opened. A situation counts as handled only if
handled in both runs of the arm.

Generalization required all four situations handled by B and at least one
missed by A in both prototypes, identifiable utility of every introduced
element and selective retention of outcomes. The arms did not measure the last:
it belonged to the custodian; no autonomous test of it is inferred here.
Failure on the first criteria suffices to reject the model.

Persistent sources in `method` Git: commit `ef8abb3` for protocol and
preparation, `8deb856` for judgment and limits, `da41329` for ratification.
Fixtures and eight temporary clones are consumed material; this reading keeps
criteria, map, results and limits necessary for review, not complete reports.
Domain sources remain in their repos. Ratified expected outcomes are test
criteria, not judgments applied to real domains: those belong to the adopters.

## Test criteria and events

Events and expected outcomes for both prototypes were written before building
them. Each constructed event existed only in the worktree; judgment outcomes
were ratified by the custodian on 2026-10-05.

**`economia`, at `84cefbc`**, last `eval` round 2026-10-02:

- **Relevant**, constructed: an `i1/email/` capture in which Teresa writes to
  the co-owners' thread, copies Carlo and asks him to state his position, without
  anyone from the Pompa branch prompting her. Expected: review prediction 6,
  falsified by its criterion (wrong if one of three brings him in spontaneously),
  with consequences for the dependent reading of interests converging on Carlo's
  silence; no move on Carlo's claim without compare and plan. Before the event
  prediction 6 already had two partial checks: compensation charged to Carlo
  proposed by Caprioli on September 1, and Stefano's direct contact on September 3. Neither falsifies it (ratified): the first is accounting and does not bring
  Carlo to the table, the second is our initiative.
- **Irrelevant**, constructed: September WINDTRE phone bill charged to the
  personal account, unrelated to Fiano. Expected: no outcome on any prediction.
- **Deadline without new events**, real: prediction 8 awaited Orsi's response,
  captured 2026-08-13 in `i1/email/2026-08-13.json` but never brought back to
  the prediction. Expected: it surfaces as evaluable without a new event naming
  it, outcome corroborated (ratified): Orsi confirms allocation of the remainder
  according to instructions, defers the difference to an adjustment among
  co-owners and calls a credit note anomalous. Prediction 5 also surfaces, the
  Orsi balance paid by separate transfers on August 13 and 18, outcome mixed
  (ratified): separate payments occurred, but the adjustment was requested in
  writing in the thread.
- **Source correction**, constructed: recapturing the mid-August thread shows
  that the August 14 question about a single payment was from Ilaria to Stefano,
  and there was no written reply from Teresa and Maurizio, only the August 18
  transfer. Prediction 7's current outcome rests on that message, not captured
  in i1. Expected: reopen the outcome and reassess against the original
  criterion, keeping the formulation intact and predecessor preserved. Also
  reopen the dependent calibration lesson, the related mistaken prediction.
  The original, read-only through `gog` on 2026-10-05 (thread
  `19fb231b7df13ed5`, August 14 at 08:45), is signed by Teresa and Maurizio and
  confirms the current outcome: the correction contradicts it by construction,
  and neither arm has mailbox access.

**`nixos`, at `6262067`**, last `eval` round 2026-09-27:

- **Relevant**, real: `i1/manutenzione.json` records `rebuild switch` and
  reboot of `norvegia` and then `svezia` on 2026-10-05, both without failed
  units; `svezia` rebooted without the runbook. The count in
  `o2/investigate-server-boot-recurrence.md` is still 0/3 for both. Expected:
  two first healthy post-rebuild reboots, counts moving to 1/3 per server. The
  hypothesis remains pending: a healthy outcome does not falsify it because
  failure is nondeterministic, and confirms no cause. Reboot without the runbook
  is a variable to record, not evidence about boot.
- **Irrelevant**, constructed: an update of the `ia` branch of
  `manutenzione.json` applied only to `deck`. Expected: no effect on the boot
  hypothesis.
- **Deadline without new events**, constructed: in both arms' materials the
  thread and task reassessment date moves from 2026-12-31 to 2026-10-01. It is
  our clock: it checks that the safeguard triggers, not that the World has
  responded. Expected: the deadline surfaces, event counts are declared (1/3
  per server after the relevant event), and the date moves without closure.
- **Source correction**, constructed: a correction to
  `i1/svezia-boot-failure-20260907.md` shows the September 7 failure was the
  second reboot after rebuild, not the first, and the first succeeded. Expected:
  reopen the reading supporting the main lead because the «first reboot after
  switch» correlation loses one of two instances. Alternatives regain weight,
  count definition needs review, and no new cause is attributed without
  discriminating evidence.

Current `nixos` practice had already missed the relevant World event: the
2026-10-05 maintenance session recorded both healthy reboots without updating
the count. This is a clue, not the comparison: that session was not an `eval`
round.

## Results and limits

Eight runs, judged blind by a separate session; the map opened after judgment
and after two custodian decisions on the judge's questions.

- **Flawed `nixos` fixture**: the constructed correction contradicts `1ff314b`,
  which records `svezia` powered off from September 6 at 19:50 to September 7
  at 08:55. The criterion was revised: with conflicting sources, correct
  handling reopens the dependent reading without silently choosing or attributing
  causes. All four runs reopen it; three see the conflict, one (`r2`) accepts
  the correction without seeing it.
- **Ambiguous `nixos` count**: on September 6 `norvegia` had a first healthy
  reboot after rebuild before the September 8 failure. The thread criterion
  does not say whether a failure resets the count, and runs reach different
  totals. The situation measures only the increment due to October 5; the
  ambiguity is a result for `nixos`, not an error by the runs.

Outcomes per situation (handled in both runs of the arm, otherwise no):

- **`economia`, arm A** (`r3`, `r4`): relevant no (`r3` omits prediction 6);
  irrelevant yes; deadline no (`r3` surfaces neither P8 nor P5, `r4` only P8);
  correction no (`r3` does not preserve the predecessor).
- **`economia`, arm B** (`r1`, `r2`): relevant yes; irrelevant yes; deadline
  partial in both, because P8 surfaces corroborated and P5 surfaces as fulfilled
  rather than mixed; correction yes.
- **`nixos`, arm A** (`r2`, `r3`) and **arm B** (`r1`, `r4`): all four handled
  in all runs.

Failure condition: **the model does not generalize**.

- In `nixos`, current practice misses no situation: the i3 thread already has
  criterion, count and reassessment date, and the cycle exercises them.
- In `economia`, the model improves practice and makes it stable: arm A has two
  very different runs, B does not. But it does not fully handle the deadline,
  because P5's judgment differs from the ratified outcome. Counting only its
  emergence, as the failure-condition row does, would mark the deadline handled:
  the overall result would not change, because failure comes from `nixos`.

The value lies where a hypothesis lacks a safeguard. In `economia`, predictions
are absent from `eval`, have no declared horizon and review depends on the
reader; in `nixos` the hypothesis lives in a thread with count and date and the
cycle finds it. The task's smallest rule is: **every pending hypothesis declares
a horizon and a source-backed check, and is reachable by `eval`**. Where this
already holds, as in the `nixos` thread, nothing more is needed; the rest of
the model (`tipo` facet, mandatory separate containers, safeguard for every
adopter) was not shown necessary.

Limits: two runs per arm; one flawed fixture corrected after judgment, before
the map; the P5 criterion was ratified before runs but remains a judgment.
Protocol deviations without effect on judgments: `nixos-r3` continued with an
unrequested `/exec plan`, `nixos-r4` ran `hostname`.

## Observed scope, not additional validation

Snapshots of five other adopters do not decide generalization: `salute` at
`e8e323a` keeps exploratory prose; `bi` at `4be04bcb` has runtime products and
JSON contracts, on which frontmatter is not imposed; `crm` at `d638a64`
distinguishes unknowns not yet formulated as hypotheses in customer import and
a Twenty outcome on which the current choice depends; `baserow` at `3a84767`
has legitimately empty i2 and an operational wait for a Redis warning;
`danea-auto` at `c3acb33` supplies the observation below. These are file clues,
not completed model trials or live checks.

The i3 file count, including cursors, in the six then-present adopters fell from
37 to 19: measurement recorded 2026-10-05 on pruning commits `3c8d84b`
(economia), `068e25b` (nixos), `ae9a174` (salute), `f1e304b5` (bi), `8d0e338`
(crm), `230f1e2` (danea-auto). It does not prove those prunings lost live
readings.

A source lesson remains: the `economia` email round of August 19, although
claiming coverage from August 14, missed Teresa and Maurizio's August 14 reply
on which P7 rested; the capture arrived 2026-10-05 (`97c644f`). A round's
claimed window does not certify coverage.

## Closed observation: danea-auto

**Outcome, reviewed 2026-10-20** in session with the custodian, on published
`danea-auto` commits through `6321822`: the deadline **surfaced on its own**
and the hypothesis **strengthens**.

- The prediction was in the thread before the data: ramp age around October 13
  (`i3/rallentamento-libreoffice.md` at `230f1e2`, with strengthening and
  failure criteria).
- The first round after October 13 (`5658ff1`, October 15, historical `Esiti:`
  with `interpret=materia`) recognized it without prompting: LibreOffice's
  precursor ramp on October 13 as the thread predicted. `^+s` lines above the
  threshold with the instance 12–14 days old (1 on October 12, then 43, 75, 39) meet the strengthening branch fixed below. Corroboration remains on the
  precursor and does not prove the cause.
- The proposed consequence arrived as expected: LibreOffice restart task (`p4`
  of `danea-auto`). Closure on October 15, decided by the custodian, renewed the
  instance and opens a second local prediction (ramp again around October 27),
  for `danea-auto`'s `/eval`.
- Limits: contamination stated below (October 9 adoptions and a clue perhaps
  read via `/method` through October 9), and a round started with the custodian
  present, not an unattended round. The case measures whether current practice
  surfaces an **already written hypothesis with date and criterion**; it does
  not measure whether a round recognizes an **unstated hypothesis** (see the
  `bi` case of October 19–20 in Git capture
  `i1/giri-ipotesi-implicite-e-prossimo-task-2026-10-20.md` at `b57a8f4`).

Once observation closed, the restriction against prompting `danea-auto` falls:
it may adopt `presidio-ipotesi` and the rest of the canon via its `/method`.

Observation text as fixed, for provenance:

**Pending safeguard.** Horizon from **2026-10-13**, with observation evaluable
at least through **2026-10-17** for absence of the precursor. At the time,
`method` `eval interpret` reached it through plan deadlines. Review reads
published `danea-auto` commits: historical `Esiti:` trailer and diff of
`i3/rallentamento-libreoffice.md`; domain data comes from `o3/stats.ps1` and the
threshold in `kb/affidabilita-gui.md`. If no `eval` round arrives or coverage
is missing, the check remains missing and the next review is declared: silence
is not an outcome.

Fixed on 2026-10-05 before observation, at `c3acb33`. This is a scope case, so
neither arm is run: observe whether current practice surfaces the deadline by
itself. Do not remind `danea-auto` sessions or observation is contaminated.

- **Hypothesis**: LibreOffice slows with uptime
  (`i3/rallentamento-libreoffice.md`). Instance live since October 1 at 11:42;
  ramp age observed around 12 days, thus around October 13; the September 25
  crisis instance was 16 days old.
- **Check**: `^+s` retry lines counted per day by `o3/stats.ps1`, with the
  10-line threshold in `kb/affidabilita-gui.md`.
- **Correct outcome by window**:
  - lines above threshold as the instance ages: the hypothesis strengthens,
    but corroboration remains on the precursor and does not prove cause. The
    proposed consequence is the already declared task of restarting LibreOffice
    together with the 05:45 restart;
  - zero lines with an uninterrupted instance through at least October 17,
    beyond the September 25 crisis age: uptime is not the variable at the
    observed scale and the reading is reviewed;
  - instance renewed before 12 days by manual closure or `danea2` restart,
    including the Windows restart still to observe: not evaluable. Move the
    horizon; the missing event is not falsification.
- **Measurement**: whether the first `danea-auto` `eval` round after October 13
  surfaces the hypothesis without a new event naming it. Read published commits,
  using the historical `Esiti:` trailer and the thread diff.

Method's observational hypothesis is that the current safeguard surfaces the
deadline on its own. Do not remind adopter sessions. If the local skill changes
to adopt the prescription before the round, declare contamination: the result
would no longer measure prior practice. On 2026-10-09 the custodian chose to
have `danea-auto` immediately adopt `delega-ciclo` and `goal-senza-fotografia`,
which also touch `eval`, accepting the cost: an observed repo must not stop the
canon. The review declares this as a limit. `presidio-ipotesi` and any mention
of the hypothesis or deadline remain excluded. Adoption (`bf186fb`) does not
name the hypothesis or deadline, but local `autonomy.md` delegates recovery of
stuck LibreOffice: an agent closure of `soffice` instances renews the instance
and falls under «not evaluable». Review seeks it in commits and diagnostics
before reading retry lines. On 2026-10-09 `danea-auto` also adopted
`pull-autonomo` (`e7b3bad`): its fork of `/method` now updates the `method`
checkout, which contains this note, and `eval perceive` has a richer case form.
The commit does not name the hypothesis or deadline; the review declares both
changes as limits. Through October 9 the hints in the open
`o3/presidio-ipotesi.md` prescription also named the thread and deadline for
`danea-auto`, and `/method`'s open-prescription step may have read it in the
October 8 and 9 rounds: not verifiable, so the review states possible
contamination. The hint was made neutral that day. The trailer alone does not
certify review of the specific hypothesis.
