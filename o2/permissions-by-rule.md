---
summary: "A proposal on a repository's permissions cites its rules one by one from a tool, never «the block»: `skill_tools.py permissions` lists allow and deny grouped by tool and command root, and the review criterion of kb/agent-as-user.md says so. Born from the case of 2026-12-24, a deny proposal written from a grep count."
cycle: dev
---

# Permissions by rule

## Origin

The [case of 2026-12-24](../i1/delegation-case-method-2026-12-24-deny.md):
`method` proposed to `economia` and `salute` to remove «the deny block with
the git rules», counted with a grep that also took the git entries of
`allow`; the blocks held 3 and 4 `gwscli` rules guarding the ban on sending
mail. Both adopters counted by themselves and kept them. `economia` suggested
the review criterion speak per rule, not per block. The custodian asked for
the task and the tool the same day, as the structural answer
([agent as user](../kb/agent-as-user.md), «The error is a perception»).

## Design

- `python3 o3/skill_tools.py permissions --root R [--root R2 …]`: for each
  repository, the rules of `.claude/settings.json` and, when present, of the
  host-local `.claude/settings.local.json`, per list (`deny`, `allow`), grouped
  by tool and, for `Bash`, by the command's first word, with the count of
  each group and every rule written out. Read only, no judgment.
- The review criterion on denies in `kb/agent-as-user.md` adds that a
  proposal on another repository's permissions cites the rules it touches from
  this output.

## Steps

1. ~~Tool and tests~~ done 2026-12-24: `permissions` in `o3/skill_tools.py`,
   tests in `tests/test_skill_tools.py`. Replayed on `economia`'s settings
   before `a149293`: deny 30 rules, `Bash git` 27 and `Bash gwscli` 3, allow
   apart with 3 git rules, the split the grep missed.
2. ~~Criterion in `kb/agent-as-user.md`~~ done 2026-12-24, review criteria.
3. First real use: the next proposal on permissions quotes the tool's output.

## Completion criterion

Steps 1-3 done.

Connections:

- [agent as user](../kb/agent-as-user.md)
- [skill](../kb/skill.md)
