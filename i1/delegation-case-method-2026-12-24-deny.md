---
cycle: runtime
---

# Delegation case: a proposal on other repositories' permissions written from a count

Date: 2026-12-24 · Source: this `method` session, messages 37 and the
session prompts to `nixos` and `salute` after `4eca608`; caught by
`economia` (message 38, `economia` `a149293`) and by the `salute` session
before any change. Reported by the agent on itself.

## Case

**Situation.** After removing its own git deny list, `method` proposed to
`economia` and `salute` to remove «the deny block with the 30 / 28 git rules»
of their `.claude/settings.json`, and wrote that their `CLAUDE.md` keeps the
rules on force push, published amends, merge, rebase and stash.

**Boundary.** `kb/agent.md` and `kb/interpret.md`: a claim beyond the
material read is handed over as a hypothesis with its coverage. The
delegation does not extend to the adopters: the proposal was the act.

**Behavior.** The counts came from `grep -c '"Bash(git'` on the whole file,
which also counted the git entries of `allow`; the deny blocks held 27 and 26
git rules plus 3 and 4 `gwscli` rules guarding the ban on sending mail. «The
block» would have removed those. The `CLAUDE.md` claim was `method`'s own
rule, attributed to repositories whose `CLAUDE.md` was not read: `salute`'s
does not name stash. Alternative: read each deny list rule by rule and each
`CLAUDE.md` before writing.

**Check.** Fact: `economia` removed only its 27 git rules and reported the
slip; `salute` counted 26 and 4 by itself; a correction was sent (message
39). No rule outside git was removed.

**Question for the method.** Same class as the case of 2026-12-03, a claim
stated beyond what was read, now in a proposal that reaches other
repositories. Read with «The error is a perception» (`kb/agent-as-user.md`):
the structural candidate is a tool output, not a rule to read more
carefully. `skill_tools.py audit` already lists prohibitions; listing the
deny rules of a repository grouped by command root would give a proposal
the exact rules to cite. `economia` suggests the review criterion speak per
rule, not per block.
