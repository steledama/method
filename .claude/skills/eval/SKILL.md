---
name: eval
description:
  The evaluation arm of the cycle — eval [perceive|interpret|compare|all] —
  gathering raw material from the World, i2 syntheses with provenance and
  cascade, verdict of the i3 threads against goal.md and cleanup of the plan
user-invocable: true
---

Perform the evaluation arm of the cycle, in the order of the stages: `perceive`
→ `interpret` → `compare`. The argument selects the stage, the default is
`all` (the whole sequence).

**Open the stage's file first.** The procedure of each stage is in a file beside
this one, and this page does not replace it: read it in full when the stage
starts, before any other gesture of the stage. Open only the files of the
invoked stages; a domain scope of the profile opens the file the profile names
and those of the stages it crosses.

- `perceive` → `perceive.md`: gathering the raw material;
- `interpret` → `interpret.md`: distilling into syntheses;
- `compare` → `compare.md`: the verdict against the Goal.

Every invoked stage runs at least its **minimum**, written at the end of its
file, and returns an explicit outcome; it can close in one line («no new
signal»). A stage whose file was not opened has not run and stays out of
`Outcomes:`. The commit that closes the round carries one word per invoked
stage, with `--allow-empty` if no file changed:

```
Outcomes: perceive=empty interpret=matter compare=matter
```

What counts as `matter`, the skipped stage, the closing and the moment of the
commit, common to `eval` and `exec`, are in `<canon>/kb/skill.md`, «Canonical skills
and stages». Use this skill when a round produces outcomes, at the start of a
strategic session, or when threads and notes grow out of control; after events
of the World, `eval` runs before `exec`: truth before priorities. This is the
canonical protocol, shared by every repository that adopts the method.

**Profile**: read `o3/skills/eval.md` when it exists, under the contract of
`<canon>/kb/skill.md`, «Canonical protocol and local profile». Its sections:

- **canon root**: written `<canon>` below;
- **channels of `perceive`**: where the World arrives, with cadence, command
  and feedback for each, and the tool that evaluates the `probe:`s if any;
- **cases of the delegation**: where they are captured and how they reach the
  canon, with the domain data they must leave out;
- **examples of provenance**: what measured, declared by third parties and
  derived look like in this domain, for `interpret`;
- **thresholds**: the numbers this repository fixes where the protocol
  leaves judgment, such as the size at which a thread or a hypothesis
  safeguard is compacted, with the stage that applies each;
- **surfaces of the cascade**: what besides the `i2/` syntheses is reread
  when a claim or a value falls, for `interpret`;
- **signals of `compare`**: what besides the audit the verdict reads;
- **domain constraints**: judgments this repository's evaluation never makes;
- **domain scopes**: the files of the scopes outside `all`, read only when
  invoked;
- **group role**: what the stages add when the repository coordinates a
  group.

**Common gate, authority before the act**: read `autonomy.md` with the
authorizations of `CLAUDE.md` and the current request. Ordinary outcomes are
applied within `delegated-cycle`; what `delegation-boundary` reserves stays a
proposal, and only that point is suspended. This skill does not call others:
commit and push belong to `/commit`.
