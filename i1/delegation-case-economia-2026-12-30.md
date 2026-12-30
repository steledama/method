---
cycle: runtime
---

# Delegation case: a channel read by sender misses a known entity

Date: 2026-12-30 · Source: forwarded by the `economia` session at the
custodian's request; record in `economia`,
`i1/casi-delega/2026-12-30-mittente-non-censito.md` at `c53b626`, read only,
with the channel's rules in its `world.md` and `o3/google-workspace.md`.
Without domain data.

## Case

**Situation.** The World register of the adopter lists the relevant senders of
the mail channel by name. A message about an entity of the territory arrives
from a sender the list does not name. The following rounds report it neither
among the signals nor among the senders to flag. It surfaces twenty-three days
later, when the same sender writes again and a search on the entity's name
finds the first message.

**Boundary.** `eval` `perceive`, step 1: the channels of the profile and their
perimeter. No limit of the delegation involved.

**Behavior.** The perimeter by sender worked as a filter. Alternative proposed
by the adopter: read the new arrivals by entity too, so that the name of an
entity of the territory in subject or body makes a message relevant, whoever
writes.

**Check.** Declared by `economia`: both messages are in the mailbox, the search
on the entity finds them, the rounds' reports do not name the first. Fact, read
here: the register calls relevant the communications of the entities of the
territory and then lists them by sender; the scope's rules flag a **recurring**
unlisted sender and keep only a count of the messages that are not relevant.
Not checked here: the mailbox and the reports.

**Question for the method.** Should the perimeter of a channel be declared by
entity of the territory, besides by sender?

## Hypothesis

The adopter calls it an error of reconstruction. Derived from the rules read
here, not verified on the rounds: the first message of an unlisted sender could
have been left out by following them, because it is not yet recurring and the
count does not say what it counts. The gap would then be in the perimeter, not
in the attention.

Near but distinct: the wait read on the mail window (`economia`, 2026-12-24, in
Git at `1d3ae0b`), where the filter was time and not the sender. In both a
filter narrower than the territory dropped a fact without leaving a sign; two
cases, one adopter.

**Check**: a case from another repository in which a channel's filter silently
drops a fact about an entity of its territory would support a rule in
[perceive](../kb/perceive.md); a reading by entity in `economia` that brings
only noise would refute the remedy. **Horizon**: 2027-03-31.
