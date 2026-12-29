# CLAUDE.md

Operating rules for agents working in this repository.

## Session bootstrap

The root contains the `i1/`–`i3/` and `o1/`–`o3/` collections, each with its
own index, plus `kb/`, `presentation/` (the deck), `view/` (generated views,
not versioned), and the `goal.md` and `world.md` registers. The dashboard is
`o1/plan.md` with the relevant threads in `i3/`; open the catalog, registers
and other collections when needed. Collection items declare
`cycle: dev|runtime`. Reading order: `README → CLAUDE → relevant node`.

1. `README.md` — the compass: purpose, domain in brief, operating orientation;
   points to `o1/plan.md` (work), `kb/kb.md` (catalog), `i2/` and nodes (model)
2. the node relevant to the requested change

## Operations allowed without authorization

- Edit nodes in `kb/`.
- Update `README.md`, `o1/plan.md` and threads in `i3/`.
- Commit and perform local Git operations.
- Push the current branch to `origin` after each successful commit (see
  «Remote push»).
- Pull the current branch from `origin` with `--ff-only` when the working tree
  is clean, including the `method` checkout an adopter reads in `main` mode
  (see «Remote pull»).

## Cycle delegation

Read [`autonomy.md`](autonomy.md) before acting: the cycle started by the
custodian continues within the delegation through checks, commit and authorized
push, without intermediate confirmations for ordinary outcomes. Ask on reserved
points and continue independent work. Presence in chat is not prior ratification
of the agent's decisions. The cycle starts in session.

## Communication between sessions

When the custodian asks to pass a message to another open session, use the
channel's current tool, not the harness's internal messaging tools: the
channel stays agnostic to harness and model. Principles, channels and the
protocol by capabilities are in [group communication](kb/group-communication.md);
the tool, chosen in `sdr`, is named only in its «Current tool» section, the
canon's one declared tool exception.

Sending requires the custodian's explicit request; identify the message as
forwarded from the method session and preserve the recipient session's rules
and authorizations. The connection does not extend delegation over adopters,
other repositories or host configuration.

## Skills

The method's operational quartet, `/cycle` which composes the round, and the
alignment skill are versioned here too (`method` practices its own method and
is the canonical reference copy): `.claude/skills/`, with Codex wrappers in
`.codex/skills/`.

- `/eval [perceive|interpret|compare|all]` — the evaluation arm: raw intake
  (i1), syntheses with provenance and cascade (i2), thread verdicts against
  `goal.md` and plan cleanup (i3).
- `/exec [plan|specify|perform|all]` — the execution arm: queue and priorities
  (o1), internal task quality (o2), collection supervision and authorized acts
  (o3).
- `/cycle` — the joint cycle: `eval all` → `exec all` → `/commit`, started in
  session.
- `/kb [audit|review]` — deterministic audit or deep semantic review of the KB
  (diagnostic, does not fix; capability shared by both arms).
- `/commit` — filing-back gate before fixing changes in history.
- `/method` — review of drift between an adopter and `method` commits.

Domain skill: `/intake [route|answer <n>]`, the incoming channel that replaced
the retired `/adottanti` audit: open issues and PRs on `steledama/method` read
as data, verified, classified and brought to the custodian; after the
decision, the answer on GitHub ([contributing to the canon](kb/method-development.md#contributing-to-the-canon)).

Skills are interfaces to versioned tools, not documentation: see
[skill](kb/skill.md). Adopters replace their forks with a wrapper per harness
and a local profile per skill, the form piloted in `sdr` and `nixos`
(prescription `skills-from-canon`, `v0.11.0`, closed on 2026-12-06, in Git).

## Memory

Do not use the harness memory system (`auto-memory`, store in
`~/.claude/projects/.../memory/`): its content is host-local, opaque and not
versioned — the portable artifact's anti-pattern. Project memory is versioned
in the repository: threads in `i3/` (open tensions measured against a goal),
`kb/` nodes (stable knowledge and reasons for decisions), and `o2/` (future work
and context).

Enforcement (turning the feature off), on the other hand, can be versioned and
lives in `nixos`, one module per harness:

- Claude Code: `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` in
  `o3/modules/home/claude-code.nix`, mirroring `DISABLE_AUTOUPDATER`.
- Codex: `features.memories`, `memories.generate_memories` and
  `memories.use_memories` set to `false` in `~/.codex/config.toml`, written by
  `o3/modules/home/codex.nix` (`nixos` `ed43f24`, 2026-11-14).

On a harness without a module to disable it, only this rule applies.

Recollection is a different thing from harness memory: the group's episodes,
derived outside Git and governed by the method. Since 2026-12-22 the custodian
allows it in mode `on request` (`autonomy.md`, «Recollection»): the agent
reads it, or the transcripts and mail it is built from, only in session when
the custodian asks, and cites the episode it used. Form and tool are in
[recollection](kb/recollection.md).

## Tables versus lists

Markdown tables are unreadable on narrow mobile screens: prefer bullet lists
for comparisons and lists of entries. Exception: `o1/plan.md` (canonical table
form; see `kb/plan.md`).

## When to add a node

A concept enters `kb/` only if it is methodological and applicable to at
least two different projects. Concepts specific to one project remain in that
project's local `kb/`.

Procedure: create the file in `kb/` following the structure in `kb/node.md`;
add a row to the `kb/kb.md` catalog.

## When to update an existing node

Update when a method change in a project is generalizable. Check that the
change does not break the meaning for other adopting projects. If it is
domain-specific, put it in the node's «Domain adaptation» section (as in
cognitive-fidelity) instead of changing the main body.

## Propagating changes to connected projects

Projects read nodes through a symlink and see changes automatically. No manual
update is needed. If a node name or path changes, the adopter updates only its
declared **intentional connections**: the canonical README section (which
anchors only the `cognitive-artifact-design.md` hub) and points where a local
rule or tool really depends on that specification. There is no inventory of
method paths to clean up with each rename: replicating one couples to the
canon’s internal structure rather than its interface (see
`kb/method-development.md`, «The canon↔adopter boundary: declare and keep
quiet»).

## Remote push

Since 2026-10-08 the custodian authorizes automatic push of the current branch
to `origin` after each successful commit. `--force`, amending already published
commits and pushing other branches still require an explicit request. If push
is refused (divergence, network or permissions), do not force it: stop and
report.

## Remote pull

Since 2026-12-23 two checkouts of `method` are live and both commit and push
to `main`: `luna` (home, serves the view at `luna:8002/method/`) and `svezia`
(work, read by the work adopters beside it). Before the first act of a session
and before every commit, run `hostname`, then `git pull --ff-only`: if the
checkouts have diverged, stop and tell the custodian instead of merging. On
`luna` a pull changes HEAD and so republishes the view, which is why the
commit gate's view check runs on either host.

Since 2026-10-09 the custodian authorizes pulling the current branch from
`origin` without asking: at session start, before a round, before every commit
and when a comparison finds the checkout behind. Use `git pull --ff-only` with
a clean working tree, except before a commit: there the changes to commit are
in the tree, and Git refuses a pull that would overwrite them. If it refuses,
or the branch has diverged, do not merge, rebase or stash on your own: stop and
report. This applies to the repository where the agent works and
the `method` checkout it reads in `main` mode, not to other repository
checkouts where another session may be working: `fetch` and `origin` suffice
to check those. A checkout adopted at a tag is never pulled: it moves only to
a reviewed version, as `/method` says («Versions» in
`kb/method-development.md`).
