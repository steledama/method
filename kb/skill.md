---
status: mature
---

# Skill

A skill is a recurring capability made invocable by the agent. It holds the
operational procedure and uses versioned tools for the deterministic parts; it
does not duplicate the stable knowledge of the nodes. Unlike a task, it is not
consumed when it is executed.

The canonical skills of the method are:

- `eval [perceive|interpret|compare|all]`, the evaluation arc;
- `exec [plan|specify|perform|all]`, the execution arc;
- `kb [audit|review]`, quick structural diagnosis or deep semantic review of
  the knowledge;
- `commit`, the gate before filing back into the history;
- `cycle`, the joint cycle `eval all` → `exec all` → `commit`: it composes the
  arcs without merging them, in session;
- `method`, alignment of the adopters with the canon.

## Atomicity: one act, one contract

As a node holds one idea, a skill performs one act with a contract: clear
input, declared outcome, `o3/` tools underneath for the deterministic parts,
KB as reference. Skills compose on two levels, base and composite, and the
branches of a composite live as files in its folder (`skill-composition`).

A skill is a purpose-driven selection of the KB: `kb/kb.md` is the global
index, the skill a partial index oriented to an act. In the skill stay
objectives, constraints, sequence, decision points and form of the outcome; the
rest lives in the nodes, the registers and the tools, and the skill points
there. The reference is conditional, tied to the point where it is needed («if
branch X is due, read node Y in section Z»): a list of fixed readings at every
run would cost more than the text it replaces (`agent-as-user`). A skill that
has grown is extracted before it is split: what is not procedure goes toward
`kb/`, the registers and the scripts, and often the rest fits in a short core
that no longer asks to be split.

## Independence from the harness

The content of a skill lives in neutral files, markdown readable by any agent;
harnesses bind to it with thin and replaceable adapters. Skills follow the form
shared by several harnesses: a folder with `SKILL.md`, `name` and
`description` in the frontmatter, support files next to it. An option specific
to a harness is used only as an optimization and its absence must not break
anything: the structure works even with a harness that can only read files.
Tying the method to a harness is lock-in, and that holds for names too: a
generic name can collide tomorrow with a built-in command.

## Invocation permissions in Claude Code

The `Skill(name)` allow rules pre-authorize the corresponding invocations; they
are not an exclusive list. The official documentation tells explicit
restrictions apart from the addition of allows and states that Skill can ask
for confirmation for frontmatter with `allowed-tools`, `disallowed-tools` or
`hooks`. `dontAsk` denies what would require confirmation; actions that do not
require it can pass even without a specific allow.

A `nixos` case (2026-11-15, Claude Code 2.1.321 in `dontAsk`) saw
`Skill(manutenzione)` accepted without a specific allow and without those
fields in the frontmatter: it is consistent with the documentation, it does not
prove a bypass.

To diagnose a denial one compares version, effective settings, frontmatter and
the decision of the call; the absence of an allow alone is not enough. The
technical permission does not grant methodological authority: delegations and
the obligation to invoke the arms stay those of the repository. The case is not
generalized to all releases.

Official sources consulted on 2026-11-15:

- [Restricting access to skills](https://code.claude.com/docs/en/skills#restrict-claudes-skill-access)
- [Skill tool](https://code.claude.com/docs/en/tools-reference)
- [Permission modes](https://code.claude.com/docs/en/permissions#permission-modes)

## Canonical skills and stages

The stage scopes correspond to the atoms of the cycle. The full procedure lives
in their `SKILL.md`; the node keeps only the model and the boundaries. After an
event of the World the order is `eval` → `exec`: first what is true is updated,
then what must be done. Within `delegated-cycle` the ordinary outcomes are
applied without intermediate confirmations; the points reserved by the
autonomy register stay proposals for the custodian.

Every stage of an arc closes with an explicit outcome, and the empty closing is
legitimate. The outcome, however, stays in the history: the round closes with a
commit that carries one word per stage, `matter` or `empty`, even when it did
not change files. Without this trace an empty closing cannot be told from a
stage never invoked, and the judgment on the division into stages loses its
only measure.

`empty` means the stage ran with its **minimum** — the readings, written at the
end of its section, that leave a trace in the transcript — and found no
matter; a skipped stage stays out of the trailer. A line that records only the
round itself, such as a marker, a cursor or the count of a reading that does
not move, is not matter (`nixos` round of 2026-11-08). An adopter adapts the
minimum by adding the gestures of its domain, without removing any (`nixos`,
2026-11-07: for twenty days six stages declared, `goal.md` never read). A
round without changed files is committed with `--allow-empty`: the all-empty
round is what the measure must count, with
`git log --format='%(trailers:key=Outcomes,valueonly)'`.

The arms are bases (`skill-composition`): they close with checks, one outcome
per stage and a commit proposal, and `/commit` writes the trailers from the
outcomes received. In session the moment of the commit is agreed (`consent`):
a cycle requested up to the commit includes it, the following exchanges do
not, and invoking one arm does not extend the scope to the other. The final
report separates applied decisions, reasons, uncertainties and pending
proposals; the custodian's presence does not ratify every change, and the
trailers follow whoever decided it.

The round that goes through `exec plan` also leaves in the same commit its
point of arrival: the **next task**, confirmed or changed with respect to the
previous one (`Next:` trailer). It is the outlet of the chain of the cycle,
new perceptions → interpretations → verdict against the Goal → dependencies and
priorities, and it makes it verifiable: a confirmation is a recorded act, not a
silence, and a change of priority is seen by comparing two rounds without
depending on the agent's judgment. `plan=empty` with `Next: … (confirmed)`
says that the queue has been reexamined and holds.

## Canonical protocol and local profile

A canonical skill is a protocol shared by every repository that adopts the
method; what belongs to one repository lives in its **profile**,
`o3/skills/<skill>.md`, which the protocol reads before acting. An adopter
does not fork the protocol: it keeps, for each harness, a short wrapper that
names protocol and profile (`o3/skills/wrapper.md` in the canon). The canon
itself reads its own profiles in the same way. The form was piloted in `sdr`
and `nixos` and adopted on 2026-12-03 (prescription `skills-from-canon`, in Git); the
contract holds for every protocol:

- **canon root**: the profile declares where the canon's tools and nodes are,
  `.` in the canon and `method/..` in an adopter with the symlink; the
  protocol writes it `<canon>` and cites nodes as `<canon>/kb/<node>.md`;
- **sections named by the protocol**: each protocol lists the sections its
  profile may carry, such as the channels of `perceive` or the checks before
  the gate; a profile does not invent others;
- **domain scopes**: files the profile names, read only when their scope is
  invoked, outside the `all` sweep;
- **precedence**: the local registers (`CLAUDE.md`, `autonomy.md`) over the
  profile, the profile over the protocol for its parameters. A profile adds
  gestures to a stage's minimum and never removes one, and it does not
  restate the registers, which the protocol already reads;
- **without a profile** the protocol holds alone, with `<canon>` at
  `method/..`;
- **without a register** the protocol does not invent it: without
  `autonomy.md` there is no delegated cycle, every outcome beyond the checks is
  a proposal the custodian ratifies at the commit (`Autonomy: agreed`), and
  the steps that read the register, such as the delegation cases, have no
  object; the report says so (`sdr` pilot, 2026-12-03);
- **language**: what a tool or another repository reads or counts stays
  verbatim in English: the criterion keys of the registers
  (`delegated-cycle`, `delegation-boundary`), the section titles of the
  profile, the outcome tokens (`matter`, `holds`, `updated`…) and the
  trailers. The prose of profile, report and commit body, and the titles of
  the registers' sections, are in the repository's language; a protocol
  cites a register's section by its role, not by its title. The language of
  the history is a rule of `CLAUDE.md`, not of the profile (`nixos` pilot,
  2026-12-03).

## Domain skills

A capability dependent on the domain lives in the repository that uses it. It
can stay autonomous or become a scope of `eval` or `exec` when it bears entirely
on that arc. If the argument selects branches belonging to different arcs, it
stays autonomous: the name must not force the caller to declare a false arc.
Domain scopes do not automatically enter the `all` sweep.

The name indicates the capability or the object maintained, not the cadence.
The rhythm lives in the `## Recurrences` of the plan or in declarative
configuration: the same skill can serve several portions of the World with
different cadences, or be triggered by an event. Different rhythms are not
enough to split a capability; different procedures or judgments are.

The skills directory is the executable inventory. `CLAUDE.md` offers its
initial router and the wrappers of other harnesses ensure its discovery without
duplicating the canonical procedure. This holds for every file read by a
harness: it is a binding toward the content, which lives versioned in the stage
it belongs to (cf. `claude`, «Harness files»). Every skill declares scope,
limits, authorizations and expected outcome, and prefers versioned scripts to
fragile logic rewritten in the prompt.

The agent rereads the skill at every invocation and does not remember the
previous one: length is a recurring cost, and a short core with branches read
only when due is the suitable form. Every gesture the skill requires must be
granted in the context in which it runs; a denied gesture is closed on the
permission or on the tool, not with an instruction that asks the agent to adapt
(`agent-as-user`).

A portable skill can separate a common protocol and a local profile. The first
defines procedure, required evidence and form of the outcome; the second
declares sources, checks, conventions and tests specific to the domain. The
canonical repository has a domain too: its profile does not implicitly become
universal. On 2026-11-29 the custodian chose to bring the common skills toward
a shared canonical protocol and versioned local profiles, keeping the
substantial extensions of the domain. After two pilots the
custodian judged the form to hold (2026-12-03): each adopter replaces its
forks following the prescription `skills-from-canon` of `v0.11.0` (closed
for the readable adopters on 2026-12-06, in Git), and an adopter on an
earlier version keeps its forks operational until it adopts that version.
Conceptual criteria stay in the nodes, without becoming a second procedure.

Connections:

- [perceive](perceive.md)
- [interpret](interpret.md)
- [compare](compare.md)
- [plan](plan.md)
- [specify](specify.md)
- [perform](perform.md)
- [goal](goal.md)
- [tasks](tasks.md)
- [kb-tools](kb-tools.md)
- [claude](claude.md)
- [skill-composition](skill-composition.md)
- [agent-as-user](agent-as-user.md)
