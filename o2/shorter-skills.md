---
summary: "The canonical skills cost less at every run: a short core in SKILL.md, the stages and branches in files read only when due, without losing a gesture of the protocol."
cycle: dev
---

# Shorter skills

## Origin

Finding of the full `/kb review` of 2026-12-30, added to the plan by the
custodian the same day. The agent rereads every line of a skill at every
invocation; the suitable form is a short core with the branches in separate
files ([agent as user](../kb/agent-as-user.md), «The specifics of the agent»).
The canonical skills go the other way.

## Current state

`exec` is rewritten: a core of 65 lines, `plan.md` 219, `specify.md` 28 and
`perform.md` 25. Lines read per run, from 352:

- `exec plan`: 284; `exec specify`: 93; `exec perform`: 90;
- `exec all`: 337 (words from 3173 to 2941, 7% less). The stage files add their
  own headings and the routing, so extraction gains less than the split.

One full `/cycle` ran on the new form on 2026-12-30, in a session that had not
seen the files being written: it opened each stage file before the stage and
performed its minimum, read back from its transcript the same day. Two stage
files were opened together with other reads, not before them, and the session
knew of the test from this task.

`eval` is rewritten in the same form: a core of 67 lines, `perceive.md` 39,
`interpret.md` 55 and `compare.md` 113. Lines read per run, from 293:

- `eval perceive`: 106; `eval interpret`: 122; `eval compare`: 180;
- `eval all`: 274 (words from 2668 to 2414, 10% less).

The core adds one rule: a domain scope opens the file its profile names and
those of the stages it crosses. No round has tried it: `method` has no domain
scope.

One full `/cycle` ran on the new `eval` too, on 2026-12-30, in a session that
had not written the files: each stage file was opened before its stage, read
back from the transcript, and each minimum was performed, declared by the
session. `interpret.md` and `compare.md` were opened together, in one command,
and the session knew of the test from this task. The text removed from the old
`eval`, reread in that round against the three files, shows no lost gesture.

The first `/cycle` of an adopter, `nixos` `1f6681c` on 2026-12-30, read back
from its transcript at the custodian's request: starting from a wrapper that
names only `SKILL.md`, it opened the six stage files of `eval` and `exec`.

`method` and `kb` keep in `SKILL.md` what every run needs. Lines read per run:

- `/method`, from 262: 206 in `main` mode, 247 in `tag` mode (`tag.md`); 248 in
  `main` mode without a current marker (`first-marker.md`);
- `/kb audit`, from 227: 66; `/kb review`: 231 (`review.md`).

Not tried in use yet; the `tag` mode cannot be tried from the home adopters,
which read `main`.

`commit` is trimmed and not split: 156 lines from 181 (words from 1565 to 1286,
18% less). Its final bans are unchanged, word for word. The commit that carries
it was made by following the new text, in the session that wrote it.

Lines of `SKILL.md` before the work, measured on 2026-12-30 with
`skill_tools.py audit`:

- `exec`: 352, from 292 thirty days before and 180 at birth;
- `eval`: 293, from 266 and 162;
- `method`: 262, from 202;
- `kb`: 227, from 224;
- `commit`: 181, from 152 and 63;
- `cycle`: 61, from 39 and 70.

What the numbers mean:

- The growth is not verbatim repetition: `skill_tools.py repeat` finds little
  shared with the nodes. The preambles of `eval` and `exec` share 39% and 37%
  of their runs with other skills. Dated cases told inside the procedure are
  another candidate, by reading.

## Constraints

- **Extract before splitting** ([skill](../kb/skill.md), «Atomicity: one act,
  one contract»): first what is not procedure goes to nodes, registers or
  tools, then what is left is divided.
- **A stage file is a support of the base**, not a new skill
  ([skill composition](../kb/skill-composition.md), «The three forms»): no
  entry is added to the list, `eval` and `exec` stay two bases and the
  tripartition does not change
  ([its thread](../i3/tripartite-skill-arms.md)).
- **No gesture is lost**: each stage keeps its minimum, outcome and gates. A
  cut rule is named in the commit with its reason or its destination.
- **The interface holds**: adopters' wrappers name `SKILL.md`, whose path does
  not change, and Codex must reach the files by reading alone. References by
  section title, in nodes, skills and profiles, are searched before moving one.
- **An `all` run reads everything anyway**: splitting helps the single scopes,
  only extraction helps `/cycle`. The two gains are measured apart.

## Steps

1. **Next**: read the first uses in the adopters, when the custodian starts
   them: `/method` in `economia`, `salute` or `sdr`; one domain scope of `eval`
   in `economia` or `salute`; a `/commit` in `sdr`, which has no
   `commit_gate.toml` and runs its checks by hand.
2. Decide with the custodian whether adopters need a version note, then close.

`cycle` and `intake` stay as they are: short, and always read whole.

## Completion criterion

A single-stage run of `eval` or `exec` reads less than today, and so does an
`all` run, both counted in lines over `SKILL.md` and the files it opens.
`skill_tools.py audit` reports no new finding, and one `/cycle` in `method` and
one in an adopter close with every stage's minimum performed.
