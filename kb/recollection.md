---
status: draft
---

# Recollection

Recollection is the record of a group's episodes: the sessions, the rounds and
the messages between sessions, derived from the harness transcripts and kept
outside Git. It is distinct from **memory**, which is knowledge, decisions and
verdicts and stays versioned in the repository: `kb/` nodes, `i3/` threads,
`o2/` tasks. Recollection keeps only what by nature does not reach a commit:
what was said in chat, what a session saw, what passed between sessions.

Harness memory (an opaque store, bound to one host, without governance) is the
anti-pattern the method rejects ([claude](claude.md), «Harness memory»). Recollection differs
because the method governs it: its access is a criterion of the delegation,
its tool is versioned, and its file can be rebuilt from the sources.

## Conditions

- **derived, never a source**: deleting the file loses nothing the
  transcripts do not have; the extractor drops and rebuilds it;
- **Git first**: a question about episodes that comes back becomes a
  versioned field (a trailer, a line in the body of the round's commit, a
  step of a task), not a query asked again. The procedure that handled an
  item and the denied tool calls of a round go in the commit body;
- **access is declared in the delegation**: the modes live in the adopter's
  `autonomy.md`, advanced one at a time;
- **what matters returns to the repository**: recollection is never the only
  place of a decision, and `/commit` is where a finding comes back;
- **provenance**: an answer that uses recollection cites the episode;
- **one recollection per group, not per host**: the episodes of one group
  already live on several hosts.

## Form

- **Schema**: `episode` (group, repository, host, harness, source reference,
  start, end), `event` (episode, time, kind such as `skill`, `denial`,
  `message`, `question`, `answer`, `claim`, actor, a short excerpt, never the
  whole transcript) and `ref` (event to commit SHA, issue or file), so that a
  commit leads back to its episode and an episode to its commits.
- **Location**: on the coordinator's host, outside every checkout and never
  served by the group site, because the episodes of health or finance
  repositories carry their data. The host declares the path; the tool has no
  default and refuses a path inside a Git working tree.
- **Collection**: the host declares which hosts it reads and the transcript
  retention there; the build prints the hosts included and missing.
- **Access modes**: `none`; `on request`, where the agent queries it in
  session when the custodian asks and cites the episode; `perceive`, where a
  round reads it as a channel. The agent never writes into it; only the
  extractor does.

## A host that leaves takes its episodes

The episodes of a host exist only as long as its transcripts do. The first
on-request question, on 2026-12-24 in `method`, asked whether a procedure had
handled an issue of 2026-12-13. Recollection answered where the session had
run, a host that was wiped on 2026-12-19 when it left the group, and so that
the answer was lost; Git could say neither. One case: before a host leaves the
group or is wiped, its transcripts are collected, or the loss is declared.

## Domain adaptation

In `method` and the home group: tool `o3/recollection.py` (Claude Code
transcripts only, since no Codex session was available to check that
format), mode `on request` since 2026-12-22 (`autonomy.md`, «Recollection»),
file and `recollection` command declared on `luna` by `nixos`, which collects
from `luna` and `deck`. Since 2026-12-30 the custodian leaves the sessions of
`salute` out of the collection, because they carry health data (`nixos`
`df783f9`): the build does not read them and every query names the excluded
repository, so that zero results are not read as an answer about it. What
sessions of other repositories quote of it stays in the file.

In the work group: the same tool, mode `on request` since 2026-12-28
(`autonomy.md` of the work `nixos`, «Recollection»), file and `recollection`
command declared on `svezia` by the work `nixos`, which collects from
`svezia` and `norvegia`. The two groups keep separate files, one recollection
per group. The mode holds for the repository that declares it: another member
of the group declares its own.

`git commit -q` prints no SHA, so the tool links a commit to its episode from
what the same command prints next: a log line, the SHA alone, the range of a
push. A commit whose command shows none of these, for example one pushed by a
later command, has no link.

Connections:

- [group-communication](group-communication.md)
- [claude](claude.md)
- [consent](consent.md)
- [agent-as-user](agent-as-user.md)
- [verdict](verdict.md)
