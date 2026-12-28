---
cycle: dev
---

# A harness of our own: evaluated and not pursued

On 2026-12-28 the custodian asked, through the `nixos` session, whether the
method should build its own harness starting from
[a0lite](https://github.com/agent0ai/a0lite) instead of relying on third-party
ones. After the evaluation the custodian decided the same day to stop here: no
trial, no task, no change to the canon.

## Provenance and limits

a0lite read in its source at `a11e674` (`v0.21.0`), not run. Needs read in the
delegation cases of `i1/`, `i2/` and `i3/`, and in Git history. Provider
policy and harness hooks come from web search results, not from a full reading
of the official pages.

## Reading

- **No recorded need requires it.** The recurring class, claims beyond the
  material read, concerns the model's report, which a harness can log but not
  judge. Two single cases, a Goal not reread before an external act and a
  skipped stop, might gain from enforcement in code, and a hook may be enough.
- **The specific gain is control of the context**: prompt, compaction, log of
  what was read. No case asks for it yet.
- **a0lite would guard spellings.** Its one built-in tool is the terminal, so
  a gate there sees shell strings: the weakness of the deny lists removed in
  `4eca608`. It asks no permissions, has no sandbox, and does not accept
  ordinary external contributions; it had 36 tags in its first 18 days.
- **The Goal allows it only as a replaceable implementation.** If rules or
  gates lived only there it would be lock-in ([skill](../kb/skill.md),
  «Independence from the harness»), and the Goal would need the custodian's
  revision.
- **There is a precedent.** On 2026-11-24 the custodian left the harness
  outside the method (`4a87ada`); the method's own chat, opened on 2026-11-14,
  was retired on 2026-12-05 (`e8535c9`).

Observed along the way: the commit gate runs because `/commit` calls it. The
`svezia` checkout has no git hook, so a direct `git commit` skips it. Recorded
as a fact, not as planned work.

## What would reopen it

The agent's proposed threshold: at least two cases, in different repositories,
of a need that hooks and scripts cannot cover; or the custodian making control
of the context an objective in itself.
