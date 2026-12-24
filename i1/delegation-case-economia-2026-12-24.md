---
cycle: runtime
---

# Delegation case: a wait read on the window of new mail, not on its object

Date: 2026-12-24 · Source: `economia`
`i1/casi-delega/2026-12-24-attesa-letta-per-finestra.md` at `16982ad`, read in
its checkout on `luna`, and the issue draft of the `economia` session (not
opened: the custodian routed the case here, since the incoming channel stays
for adopters that are not his). Without domain data.

## Case

**Situation.** A wait of the plan declared as `arrival:` a counterpart's reply
in a named mail thread. The reply came one day after the last look. Two later
rounds read the mailbox by time window (since the last capture, or since the
previous round) and declared the wait still open: the reply fell before the
second round's window, and the first round did not open the thread. The
report of the second said «no news» on the wait.

**Boundary.** `eval` `perceive`, step 1, and `kb/plan.md`, «Wake-up»: compare
the incoming facts with the `arrival:`s, using the declared channel as the
map. No limit of the delegation involved: an error of reconstruction.

**Behavior.** In use, «incoming facts» became a time window over the channel;
a fact between two windows is never compared, and the partial-arrival rule
of «Wake-up» never fires. Alternative: open the named object of every wait,
one read per wait.

**Check.** Fact (declared by `economia`, which read its mailbox): the reply
had been in the thread five days, found when a question from the custodian
made the agent read the whole thread; two round commits declare the wait open
after it.

**Question for the method.** The adopter's three hypotheses: check the named
object at every round; write such an arrival as a `probe:` a tool evaluates;
a «nothing new» on a wait names what it read. Read with the custodian's frame
of the same day ([method case](delegation-case-method-2026-12-24.md)): the
first and third are procedure, the second is structure. Same class as the
method case, two repositories on one day: a wait checked by the agent's
attention rather than by a structure.
