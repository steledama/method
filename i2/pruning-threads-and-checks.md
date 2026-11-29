---
cycle: dev
---

# Pruning preserves rules but can lose checks

The 2026-10-05 rereading separately measures loss of knowledge and loss of
verification safeguards in `method` pruning `5ea8204`. It is a measurement on
files and Git history, not a runtime verification.

## Measurement across sixteen threads

Reread the sixteen threads at `5ea8204^`, looking for their destination in the
current repo and, for watchpoints, the expected event in adopters. Of sixteen:
five preserved with tensions intact, two rightly closed, seven promoted with a
reachable destination, two with a live reading but no home, restored in i2. In
addition, three promotions orphaned a check.

- **Preserved and rewritten** (5): `audit-adottanti`,
  `maturazione-nodi-fondativi`, `skill-per-arco-tripartito`,
  `toolchain-builder-presentazione` and `verdetto-piu-sicuro-del-materiale`
  retain their tensions. The hypothesis about assembling domain scopes was
  already a rule in `kb/skill.md`; the watchpoint on `economia` retractions is
  now documented in the [safeguard test](adopter-hypothesis-safeguards.md). Only
  a note about discoverability cost in `bi` is lost, with no dependent reading.
- **Rightly closed** (2): `home-minimalista`, with decisions inscribed, the
  mini-server's «outside horizon» surpassed by permanent presentations and the
  plates watchpoint generalized in `kb/presentation.md` («Source fidelity»);
  `liste-o3-i1-fedeli-alla-fonte`, whose watchpoint dissolved because
  `i1/perceptions.md` no longer carries a chronicle.
- **Promoted** (7): `de-cablaggio-binomio-due-agenti` into `kb/agent.md` as a
  draft with a real-use condition; `bootstrap-adottanti` and
  `aligned-copre-prescrizioni-aperte` into dated tensions of the historical
  `i3/audit-adottanti.md`; `vista-derivata-e-verificata` into `kb/view.md`
  («Freshness», with escalation); `igiene-stadi-output` into `kb/plan.md`
  (objective column, `S` key), with the `economia` contradiction resolved;
  `protocollo-post-evento` and `ricorrenza-per-ciclo autonomo` into
  `kb/skill.md` and `kb/plan.md`.
- **Orphaned checks** within promotions (3): email as i1 surface still awaited
  the second instance, `bi`'s `acquisti@`, deferred by its
  `skill-ordini-fornitori` task; `bi`'s `ordini` skill, first expected instance
  of cadence in per-entity configuration, existed since 2026-07-22 and nobody
  had evaluated it; `nixos`'s `update` skill, whose daily branch was to test
  coexistence of different row kinds, no longer existed. No current reading
  depended on them: under the retention criterion they return to Git, but are
  three instances of the defect the safeguard must prevent, with the event
  arrived and no review.
- **Live readings without a home** (2), restored to i2 in a separate commit:
  - `attese-a-finestra`: the rule is in mature `kb/plan.md`, but the expected
    check disappeared. `!` appears in no plan commit of the seven adopters
    since 2026-08-22; now it lives in `i2/window-waits.md`. It shows the
    limit of the pruning rule: a multifunction node's status does not carry a
    single rule's hypothesis.
  - `ingresso-adottante` (now `adopter-entry`): the prospective test arrived with `baserow` on
    2026-10-05. The prescription was executed and corrected at one point, view
    accent (`f44b6c0`), but the outcome was not recorded in the reading, now
    updated in `i2/adopter-entry.md`.

The need in the `method` domain: pruning did not lose stable knowledge; it lost
**checks**. Five waits across sixteen threads lost their safeguards, and in
three the event had already occurred. This measurement concerns the canon; it
does not prove the same defect in adopters.

## Current reading and provenance

A node's maturity does not represent every check of its individual rules.
Pruning must keep pending hypotheses reachable; closing a tension does not
prove the explanation. The two recovered readings remain in their homes, without
duplication here.

Reconstruction and destinations are recorded in `method` commit `da41329`; the
state before pruning is `5ea8204^`. The measurement is distinct from the
[arms outcome](adopter-hypothesis-safeguards.md), which led to the minimum rule in
[interpret](../kb/interpret.md) and [verdict](../kb/verdict.md).
