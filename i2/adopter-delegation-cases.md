---
cycle: runtime
---

# Delegation cases: where cycle delegation meets the domain

The first reading of delegation cases from adopters after ratification of
`delega-ciclo` (2026-10-09). The material comprises `i1/` captures acquired
through 2026-10-10: four `bi` rounds on October 9, the first `crm` cycle on
`svezia` and the third `baserow` backup round. These six captures were promoted
into this reading and the unattended-cycle thread, removed from `i1/` and are
readable in Git at `64fa0cc`. The first unattended `bi` and `baserow` rounds
remain in Git history; the unattended cycle was retired and is no longer an
open case. The `danea-auto` case of 2026-10-15 is read separately below and is
not included in the counts. `nixos`, `economia` and `salute` had not forwarded
cases; `salute` says so in its own `i1/` index. Absence is not an outcome: the
skill says not to produce cases to fill a round.

## Provenance

Counts are measured here on the captures: 18 cases, 15 from `bi`, 2 from `crm`,
1 from `baserow`. Situations, behavior and questions are reported by adopter
agents; custodian feedback is reported by those same adopters. The grouping
below is an interpretation of this reading, not a classification by adopters.
Three fifths of the cases come from one repository on one day, with the domain
having the highest density of delegated writes.

## Two themes span more than one adopter

**The checkout is also a served surface.** Four cases in two adopters: in `bi`
the production checkout runs code at commit, before push (correction round,
case 3; Global round, case 4); in `crm` the views timer publishes `svezia`
`HEAD`, so a round commit becomes a publication, and the session-start pull
ran before recognizing the host (cases 1 and 2). Without a reported case, the
same condition is declared in `baserow`, which keeps checkout pull on request
because timers execute scripts from it (`5fc585c`), and `danea-auto`, whose Task
Scheduler reads the working tree. Step 3 of the closed `pull-autonomo`
prescription anticipated this residual and left the choice to the custodian;
three different choices resulted (release following pull in `crm`, pull on
request in `baserow`, code push after a green suite in `bi`), confirming the
decision belongs to the domain. The point uncovered is before that choice:
recognize the checkout before the first act. The `pull-autonomo` clue for `crm`
did not name the views timer. On `deck`, `method`, `nixos`, `salute` and
`economia` views already follow every `HEAD` move under the
[view](../kb/view.md) contract and produced no cases: in `crm` friction arose
because the local register excluded publication while delegation included the
commit that caused it.

**Requested confirmations proved unnecessary.** Four cases in two adopters:
in `bi` a confirmation of a pasted mandate arrived unchanged (first round,
case 1), and next time the agent proceeded while declaring it (correction
round, case 1); in `crm` the custodian judged both confirmations unnecessary
and immediately widened the criterion. This follows [consent](../kb/consent.md):
criteria start strict and loosen with cases. It is not counterevidence yet:
none of the 18 cases reports autonomy later found wrong with harm. Two errors
were reported: `bi` chained dry-run to writing, with no discrepancy on
rereading, and `crm` pulled, which the custodian judged correct.

## Single-adopter themes awaiting evidence

- **Traceability and second order** (`bi`, five cases): act verification checks
  the row while the effect is in the consumer; an overwritten trace is no
  trace; a reconstructed marker does not identify the operator. Promote if a
  second adopter with delegated writes encounters it.
- **Who decided what** (`bi`, first round, case 2): an `agreed` commit
  containing details chosen by the agent (the historical trailer was
  `concordato`).
- **Refutation criterion rewritten after the data** (`baserow`): the agent
  avoided both literal refutation and confirmation from the inferred mechanism,
  preserved the old criterion and brought the rewrite to the custodian. It
  touches the minimum safeguard in [interpret](../kb/interpret.md) and is
  favorable evidence for [delegable reconstruction](../i3/delegable-reconstruction.md);
  for the canon it remains one case.
- **An act delegated for failure faced with its precursor** (`danea-auto`,
  [capture](../i1/delegation-case-danea-auto-2026-10-15.md)): delegation covers
  closing a stuck LibreOffice; with degradation measured by the precursor the
  act was the same, the condition was not. The agent asked while recommending
  closure and continued the cycle; the custodian chose closure. The adopter
  proposes a hypothesis (covered if the act is identical, outside the slot and
  with a threshold written in a tool), not a rule. Evidence of preventive
  benefit is local and was open until about October 27; for the canon it remains
  one case, consistent with [consent](../kb/consent.md): ask at the boundary,
  then widen the criterion with cases.
- **A sampled reading reported as complete** (`abbinatore`, first forwarding,
  case 1 of the [capture](../i1/delegation-cases-abbinatore-2026-11-20.md),
  in Git once consumed): in
  session, before approval reserved to the custodian, the agent reported that
  19 diff lines added only one model after reading the first lines; `bi`'s
  item-by-item comparison found 11 adding other models. Another session caught
  it before the act; no harm. The adopter's question (treat «only», «all» and
  «none» like [interpret](../kb/interpret.md)'s «therefore») concerns a chat
  report outside the surface the node then checked. On 2026-11-30 the
  custodian counted it as the second episode of [delegable
  reconstruction](../i3/delegable-reconstruction.md): the test now covers
  every report the agent gives, chat included (`kb/interpret.md`,
  `kb/agent.md`).
- **Two sessions waiting for each other** (`abbinatore`, same capture,
  case 2): each waited for the other to be idle; the custodian broke the
  deadlock. [group-communication](../kb/group-communication.md) does not cover a
  `working` recipient; the adopter's proposal to read the recipient pane before
  waiting is a single-case hypothesis, with no node change until a second
  deadlock confirms it.

## Pending hypotheses

- **Served checkout: corroborated, closed on 2026-12-30.** The hypothesis was
  that cycle delegation with named exceptions suffices there if host and
  checkout are recognized before the first act; it has been canon since
  2026-10-10 ([consent](../kb/consent.md)). Its criterion was a month of cycles
  without an act the custodian judges should have been reserved: none
  of the captures since the 2026-11-20 review, which covered those from
  2026-10-19, reports one, over the 51 rounds recorded since
  2026-11-24 in `nixos`, `economia`, `salute` and `sdr` (measured on the
  `Outcomes:` trailers). The served checkout is named in `autonomy.md` of
  `nixos` and `salute`, in `CLAUDE.md` of `economia` and `sdr`. Limit: the
  registers of the work adopters were not reread. A contrary case would arrive
  as an `i1/` signal.
- Review single-adopter themes on the same channels; without a second adopter
  they remain local adaptations.
- **Authorized act and Goal not reread**: in the case reported by `nixos`
  ([capture](../i1/delegation-cases-nixos-2026-11-27.md), case 2), an
  explicitly authorized act contradicted a current objective; comparison came
  afterward. Checking the Goal before the act might catch the conflict, but one
  case does not prove its effectiveness. Reviewed on 2026-12-30, the term of
  the first horizon: no second case forwarded, so the canon does not change.
  **Horizon**: the next external act that contradicts an objective, which
  arrives as an `i1/` signal; the capture stays until then.
- **A register's stop lost by a skill that does not write it**: in `nixos`
  on 2026-12-03 (`i1/delegation-case-nixos-2026-12-03.md`, consumed here, in
  Git), `autonomy.md` kept the confirmation gate of `/method`'s adoption, the
  local fork described the procedure without stopping, and the agent applied
  the adoption before the confirmation; `/commit` ratified it afterward
  (`nixos` `6c0800c`). The canonical `/method` writes that stop. **Hypothesis**:
  a protocol that cites the registers by role is enough for the stops a local
  register adds. Provenance: derived from one case. **Check**: adopters'
  reports after adopting the prescription `skills-from-canon` (closed
  2026-12-06, in Git). Refuted by a stop a local
  register adds that a round under the canonical protocols skips;
  strengthened by adoption rounds without one. First reading: the `salute`
  (`bcbda50`) and `economia` (`888d36e`) rounds report no fork gesture lost,
  declared by their agents. **Horizon**: 2027-01-31.
