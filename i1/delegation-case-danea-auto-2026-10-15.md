---
cycle: runtime
---

# Delegation case: preemptive LibreOffice closure in `danea-auto`

Date: 2026-10-15 · Source: `danea-auto`
`i1/delega-chiusura-libreoffice-preventiva.md` at `18e95bf` on `origin/main`,
forwarded by the custodian's session on `danea2` on 2026-10-19. The forwarded
text updates the check to 19 October 09:16; the file at `18e95bf` stops at the
16 October 11:19 measurement (zero retries in 25 hourly runs and the daily
run); the rest agrees. Brought into `method` at the custodian's request. The
case remains marked for forwarding in the source repo until a local round marks
it acquired by `method`.

## Context

Joint `/eval` + `/exec` cycle started by the custodian on `danea2`. The
boundary in `danea-auto` `autonomy.md`, «Domain boundaries» (2026-10-09
version), delegates restoring a stuck LibreOffice: closing `soffice` instances
and the recovery wizard. Automatic prevention is a separate, undecided proposal
(`o2/riavviare-libreoffice-col-riavvio.md`: daily at 05:45, weekly or manual
closure); it is new production functionality and remains outside the
delegation in any case.

## The case

**Situation.** At 10:3x `stats.ps1` showed the precursor ramp (43, 75, 39
`^+s` retries per day since October 13) on a 14-day LibreOffice instance with no
open documents; the 10:00 run had already failed. The two known crises had
arrived 4–5 days after the ramp began.

**Boundary.** LibreOffice was not stuck but in measured degradation: the act
was the same as at the boundary, the condition was not.

**Behavior.** The agent asked on that point, recommending closure, while
continuing the rest of the cycle. Alternatives: close within delegation by
reading «stuck» broadly; or leave it running and record only the ramp. The
custodian chose closure, performed orderly at 10:34.

**Check.** Fact: closure without a wizard or forced process. Measured on
October 19 at 09:16 (`stats.ps1` and log count): on the new instance started at
10:37:52 on October 15, zero `^+s` retries in 95 hourly and 4 daily runs, all
clean; in the preceding three days every run had at least one. Whether the ramp
returns around 12 days' uptime (about October 27), and thus whether prevention
was really needed, remains to be seen. The next `danea-auto` `/eval` reviews it.

**Question for the method.** Does an act delegated for a resource's failed state
also cover prevention when a measured, already validated precursor announces
that failure? The adopter's hypothesis, not a rule: yes, if the act is
identical, occurs outside the slot and the precursor has a threshold written in
a tool.
