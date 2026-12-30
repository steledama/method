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

Tried on `exec specify`, by the session that wrote the files: weak evidence. No
full `/cycle` has run on the new form yet.

Lines of `SKILL.md` before the work, measured on 2026-12-30 with
`skill_tools.py audit`:

- `exec`: 352, from 292 thirty days before and 180 at birth;
- `eval`: 293, from 266 and 162;
- `method`: 262, from 202;
- `kb`: 227, from 224;
- `commit`: 181, from 152 and 63;
- `cycle`: 61, from 39 and 70.

What the numbers mean:

- `eval` is read whole even when one stage is invoked, and
  the `audit` of `/kb` reads the text of the review too.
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

1. **Next**: run one full `/cycle` in a new session, which has not seen the
   files being written, and check in its transcript that each stage file of
   `exec` was opened before the stage and its minimum performed.
2. If it holds, repeat on `eval`: first extract what is reason, dated case or
   repetition (the heaviest part is `compare`), then move the stages to files.
   Then judge `method`, `kb` and `commit` one by
   one: a skill that always runs whole gains only from extraction.
3. Decide with the custodian whether adopters need a version note.

## Completion criterion

A single-stage run of `eval` or `exec` reads less than today, and so does an
`all` run, both counted in lines over `SKILL.md` and the files it opens.
`skill_tools.py audit` reports no new finding, and one `/cycle` in `method` and
one in an adopter close with every stage's minimum performed.
