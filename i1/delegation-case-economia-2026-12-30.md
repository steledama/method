---
cycle: runtime
---

# Delegation case: a gap between two mail windows hides a message

Date: 2026-12-30 · Source: forwarded by the `economia` session at the
custodian's request, then corrected by the same session; record in `economia`,
`i1/casi-delega/2026-12-30-mittente-non-censito.md` at `9c16a65`, read only,
with the mail captures in `i1/email/` and the channel's rules in
`o3/google-workspace.md`. Without domain data.

## Case

**Situation.** A message about an entity of the territory arrives from a sender
the World register does not name. No round reports it. It surfaces
twenty-three days later, when the same sender writes again and a search on the
entity's name finds the first message.

**Boundary.** `eval` `perceive`, step 1: the channels of the profile. No limit
of the delegation involved.

**Behavior.** That day's round had closed hours earlier and left the mail out,
saying so. The mail captures before and after declare windows ending on 12-03
and starting on 12-15: the message falls between them. The scope's rule already
said to start from the date of the last capture; the later capture did not, and
nothing compared the two.

**Check.** Fact, read here in the 53 captures with a declared window: three
intervals are covered by none, 10-11 to 10-13, 12-04 to 12-14 and 12-19 to
12-23. The last comes after the case and is still open at `9c16a65`. Declared
by `economia`: the message is in the mailbox, a full list of the interval shows
it. Not excluded: a reading that no capture declares.

**Question for the method.** Should a gap between two declared windows be
reported by a tool, since the rule that forbids it was written and did not hold?

## Hypothesis

Refuted as the cause on the same day: «the perimeter by sender worked as a
filter», the first reading of the adopter, and the one derived here from the
rule on recurring unlisted senders. Whether a channel's perimeter should be
declared by entity besides by sender stays a question without a case.

Same class as the wait read on the mail window (`economia`, 2026-12-24, in Git
at `1d3ae0b`), which gave the `arrival:` list of
[wait](../kb/wait.md), «Wake-up»: that list guards the waits of the plan, not
an arrival nobody expected. Two cases, one adopter. The remedy is a hypothesis:
the captures already declare their windows, so a check can compare them without
new data.

**First reading, 2026-12-30.** `economia` built it the same day (`d0e53a5`,
`o3/google-workspace.md`): the window starts from the end of the last declared
one, and a command prints the gaps. Its reread of 3-24 December found two more
notices, one in each of the two December gaps (declared by `economia`, dates
read in the capture): the gaps did hide matter. Limits of the command, run here
at `ad2525a`: it reads only the last six captures, so today it prints the two
December gaps and not the one of October. A gap already read stays on until six
later captures push it out, because the reread changes no declared window: a
signal that stays on after the act teaches to skip it. It would also report
windows on consecutive days, which leave no day uncovered; none is among the
last six.

**Second reading, 2026-12-30.** `economia` corrected the command (`e9c1283`):
it reads every capture, accepts windows on consecutive days and counts the
rereads, recorded in a field of their own, so a gap already read goes off. The
October gap was then reread (`aeb7a55`): ten messages, one missed notice with a
deadline already past. All three gaps hid matter, and `economia` declares no
other gap left. The remedy holds in the adopter that built it; it is still one
adopter.

**Check**: a gap found in another repository that reads a channel by windows
would support a rule in [perceive](../kb/perceive.md); the check in `economia`,
if it reports only gaps already known, or read without a capture, would refute
the remedy as built. **Horizon**: 2027-03-31.
