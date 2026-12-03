---
cycle: dev
---

# Pilot: canonical skills in `sdr`

A prescription for **one adopter**, `sdr`, the first pilot of
[skills from the canon](../o2/skills-from-canon.md): it installs the
canonical `cycle`, `eval`, `exec` and `commit` without forking them, and
reports what the form costs and where it breaks. `nixos` follows, with the
substantive extensions; nobody else adopts before the two pilots are read.
The `sdr` session does the work, with its own rules and the custodian; the
paths below are clues to verify locally.

## What to read first

- `method/skill.md`, «Canonical protocol and local profile»: the contract.
- `method/../o3/skills/wrapper.md`: the wrapper per harness.
- The four protocols in `method/../.claude/skills/`, and `method`'s own
  profiles in `method/../o3/skills/` as examples of a filled profile, not as
  text to copy.

## Steps

1. **Wrappers**: `.claude/skills/<skill>/SKILL.md` for `cycle`, `eval`,
   `exec` and `commit`, in the form of `wrapper.md`, with the canonical
   description unchanged. Add the Codex wrappers only if `sdr` is worked
   from Codex.
2. **Profiles**: `o3/skills/<skill>.md` only where `sdr` has something of its
   own to say, in the sections each protocol lists. A missing profile is a
   valid answer: the protocol holds alone, with `<canon>` at `method/..`.
   Write nothing that `CLAUDE.md` already says.
3. **`CLAUDE.md`**: the rule «No method skills are installed: the cycle is
   done by hand» becomes the list of installed skills and their profiles.
4. **First round**: the custodian starts `/cycle` in session. It is the test.
5. **Marker**: `i3/method-alignment.md` moves past this prescription with its
   outcome.

## What to observe and report

Report to `method` in session with the custodian (Herdr or an issue), as a
case with situation, behavior and check:

- **invocation**: each wrapper triggers its skill, and `cycle` invokes
  `eval`, `exec` and `commit` through it;
- **reading**: the agent read protocol and profile before acting, and the
  canon's nodes and tools were reachable through `<canon>`;
- **precedence**: where profile, protocol and `CLAUDE.md` met, which won,
  and whether it was the expected one;
- **missing registers**: `sdr` has no `autonomy.md` and no
  `o3/commit_gate.toml`. Say how the protocols behaved without them: without
  `autonomy.md` there is no delegated cycle, so every outcome beyond the
  ordinary is a proposal; without the gate's profile, which checks ran. Either
  may be a gap of the protocol rather than of `sdr`;
- **friction**: a step that only made sense in `method`, a section the
  profile needed and the protocol did not name, a sentence that had to be
  read twice.

## Closing

The prescription closes when `sdr` has run one round with the canonical
skills and its report is in `method`, as an `i1/` capture or in the task.
The verdict on the form waits for `nixos`.
