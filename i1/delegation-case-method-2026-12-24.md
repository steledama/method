---
cycle: runtime
---

# Delegation case: a wait kept alive after a decision removed its source

Date: 2026-12-24 · Source: this `method` session; the round `cb8a1cc` and the
decision of 2026-12-23 in `o2/beyond-single-custodian.md`, «Revision of
2026-12-23» (commits `0a086ad`, `a395318`, `d72dbe3`). Caught by the
custodian, not by a stage.

## Case

**Situation.** On 2026-12-23 the custodian decided that the work sessions on
`svezia` write to the canon directly, instead of opening issues and pull
requests; the incoming channel stayed for adopters that are not his, of which
today there is one person, on a `bi` checkout at a tag. The task «Incoming
channel» kept its only remaining step, the test of `/intake` on a real item,
as the wait `w1` with arrival «an open issue or pull request». The sessions of
2026-12-23 touched that task to record the decision and left `w1` as it was.
The round of 2026-12-24 read the revision in full at step 1b of `exec plan`
and wrote «Incoming channel holds», because no item had arrived.

**Boundary.** `delegated-cycle` (`autonomy.md`); `exec plan` step 1b, «reread
every task with the keys of the round», and step 3, the events that move
dependencies. Step 3 lists the arrival of a wait's signal and the passing of
its `by:`; it does not list a decision that removes who would produce the
arrival.

**Behavior.** The agent checked whether the arrival had happened, not whether
it could still happen. Alternatives: mark the task «to question» at step 1b,
since a key of the round (the revision) cracked the reason of its wait; or
ask the custodian whether the wait still had a source. Two occasions missed:
the session of 2026-12-23 and the round of 2026-12-24.

**Check.** Fact: the custodian read it the same day and closed the task. The
miss cost nothing, and the `by: 2027-01-31` would have surfaced it later, by
a date rather than by a reading.

**Question for the method.** The custodian's reading (2026-12-24): every
error, human or agentic, hides a systemic improvement (Norman), and one asks
at which level to intervene: a sign on the door, that is a rule added to a
procedure the agent must reread every time, or a condition that makes the
right act the natural one. Here a written rule («after a decision, reread the
waits it touches») would be the sign. A structural answer would make the
coupling visible where it lives: a wait that names the actor its arrival
depends on, so that a change of actors in `world.md` or a decision reaches
the waits that name them, by a tool and not by memory. Open which, and
whether the principle belongs in [agent as user](../kb/agent-as-user.md).
