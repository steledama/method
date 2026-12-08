# Wrapper of a canonical skill

An adopter does not fork a canonical skill: it keeps, for each harness, a
short wrapper that names the canonical protocol and the repository's profile.
The content lives once in the canon; the repository's part lives in
`o3/skills/<skill>.md`. Piloted in `sdr` and `nixos`, adopted on 2026-12-03
(prescription `skills-from-canon`, closed on 2026-12-06, in Git).

## Claude Code — `.claude/skills/<skill>/SKILL.md`

```markdown
---
description: <the canonical description, unchanged>
user-invocable: true
metadata: # only if the canonical frontmatter has it
  composes: <unchanged>
---

Follow the canonical protocol `method/../.claude/skills/<skill>/SKILL.md`
with this repository's profile `o3/skills/<skill>.md`: read both before
acting. The protocol says what the profile may add and what wins. This file
holds nothing else.
```

The description is copied from the canonical frontmatter, because the
harness triggers the skill on it before reading anything; it changes only
when the canon's does. `metadata` is copied too where the canon has it: a
composite such as `cycle` declares there the skills it composes, and
`skill_tools.py audit` reads it from the wrapper (`nixos` pilot). The
repository's own skills that the round invokes, such as a domain procedure,
are not added to `composes`: they go in the profile, called with a verb
(«invoke `/<skill>`»), and the audit reads the profile beside the wrapper and
lists them as `via profile` (issue #3, `v0.15.0`). A new
wrapper may be seen only by a new Claude Code session; `nixos` and `economia`
saw theirs in the same session.

A profile names its protocol as text, not as a link: a relative path through
`method/` resolves differently whether the symlink is followed or not
(`sdr` pilot). `method`'s own profiles link because they live inside the
canon.

## Codex — `.codex/skills/<skill>/SKILL.md`

```markdown
---
name: <skill>
description: <the canonical description, unchanged>
---

Read the canonical protocol `../../../method/../.claude/skills/<skill>/SKILL.md`
and this repository's profile `../../../o3/skills/<skill>.md`, and follow
them. Codex has no Skill tool: where the protocol asks to invoke a skill,
open that skill's wrapper and read what it names.
```

## In the canon itself

`method` has no wrapper for Claude Code: its `.claude/skills/` is the
canonical copy, which reads `o3/skills/<skill>.md` like any adopter's. Its
Codex wrappers stay as they are.
