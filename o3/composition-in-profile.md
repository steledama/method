---
cycle: dev
---

# The local composition lives in the profile

A prescription for **every adopter**, with work only where a wrapper added
skills to `metadata: composes:`. A wrapper copies the canonical frontmatter
unchanged; the skills the round invokes inside its stages, such as a domain
procedure, are called with a verb in the profile, and `skill_tools.py audit`
lists them as `via profile` beside the canonical composition. Asked in issue
#3 on `steledama/method` by `bi`, decided by the custodian on 2026-12-08. The
adopter's session does the work, with its own rules and custodian.

## Why

Extending `composes` in the wrapper made it a fork of the frontmatter, which
`/method` step 4 could not tell from drift; leaving the canonical line hid
from the audit what the round does. The profile is where the repository's
part already lives (`kb/skill.md`), and the audit now reads it.

## Steps

1. **Wrappers**: `metadata: composes:` in each `.claude/skills/<skill>/SKILL.md`
   is the canon's, unchanged.
2. **Profile**: each skill that line carried in addition is called in the
   profile with a verb, such as «invoke `/<skill>`», under the section the
   protocol names (for `cycle`, «domain procedure»).
3. **Check**: `python3 method/../o3/skill_tools.py audit`, section
   «Composition», shows `<skill> composes: <canonical>; via profile:
<local>`. The marker's intentional adaptation about `composes`, if any, is
   absorbed and leaves the ledger.
4. **Marker**: `i3/method-alignment.md` records this prescription as adopted.

## Notes per adopter

- **`bi`**: the `cycle` wrapper drops its two domain skills from `composes`;
  its profile `o3/skills/cycle.md` already names them under «domain
  procedure», and needs only the call verb if missing.
- **The others**: nothing to change if their wrappers copy `composes`.
