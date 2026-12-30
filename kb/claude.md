---
status: mature
---

# CLAUDE

`CLAUDE.md` holds the operating rules an agent needs before acting in the
repository. It answers «how should I operate here?»; the stable knowledge of
the domain lives in the nodes.

## Content

- bootstrap order and context to read;
- authorizations, bans and actions that require confirmation;
- safety guardrails and domain constraints;
- required environment and minimal high-frequency commands;
- available skills and conditions of use;
- conventions that change the way the project is modified;
- pointers to the nodes that explain architecture and procedures.

A paragraph that explains how the system stably works belongs to the KB. A
paragraph that must be present before the action to guide it or prevent damage
belongs to CLAUDE. Length is only a signal: high-stakes guardrails stay even
when they make the file long.

`AGENTS.md` is a short wrapper for the harnesses that look for it: it points to
`README → CLAUDE → relevant node` and does not duplicate rules. It does not
require an autonomous conceptual node.

## Harness files

The files the harness looks for in `.claude/` are bindings, not the home of the
content. `.claude/settings.json` stays where it is because the session's harness
reads it only from there. An option specific to a harness is used only as an
optimization: its absence must not break anything (`skill`, «Independence from
the harness»).

`.claude/settings.local.json` is a transit area, not versioned and tied to the
host. Periodically what is durable is promoted into `settings.json` and the rest
is discarded.

In auto mode the Claude Code classifier denies the agent the change of its own
permissions in `settings.json`, even when the rule that motivates them is
already canon: it is an intended constraint. The adoption goes through the
custodian, who leaves auto mode and grants the edit in session or does it
themselves (`nixos` `723a1e7`, adoption of `fa46bdf`).

## Harness memory

The memory a harness keeps for itself, such as Claude Code's auto-memory, is
not used for the project: it is bound to one host, opaque and not versioned, so
another agent, host or harness does not see it. What must last goes to the
repository, by function: stable knowledge in `kb/`, open tensions in `i3/`,
future work in `o2/`. `CLAUDE.md` states the rule, because it must be read
before the act; where the harness allows it, the feature is turned off in the
host's configuration, which holds even if the line is not read. The record of
episodes is something else (`recollection`).

## Review criteria

- does every rule really change an action of the agent?
- can descriptions and rationales consultable on demand move into the KB?
- can rare or complete commands live in a node or in `--help`?
- are README, Goal or World duplicated?
- are the guardrails needed before a risky act still visible?
- does every written ban have a real constraint behind it, and is every
  requested gesture granted in the context in which the agent performs it
  (`agent-as-user`)?

CLAUDE is the operational level of the division «README orients · CLAUDE
instructs · KB deepens». It is not a source of facts for audit or cognitive
fidelity.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [readme](readme.md)
- [project-structure](project-structure.md)
- [skill](skill.md)
- [kb-tools](kb-tools.md)
- [agent-as-user](agent-as-user.md)
- [recollection](recollection.md)
