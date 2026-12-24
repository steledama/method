---
summary: "A record of group episodes (sessions, rounds, messages) in SQLite outside Git, derived from transcripts and mail, distinct from versioned repository memory. Decided by the custodian on 2026-12-22: recollection enters, in mode on request (autonomy.md); the extractor and the first on-request query remain."
cycle: dev
---

# Group memory

## Origin

Split on 2026-11-24 from the closed `coordinatore-di-gruppi` task (in Git),
«Memory» section, when the rest was complete: home coordination moved to
`nixos`, the group site was built. The coordinator chat was retired on
2026-12-05: dialogue with the sessions goes through the current tool of the session
channel ([group communication](../kb/group-communication.md), «Current tool»).

The custodian considers memory an open question: the method currently closes
it, probably a gap. The `CLAUDE.md` «Memory» rule arose against harness memory:
opaque, host-bound, without governance. A method-governed SQLite is different if
it stays governed.

## Proposed form

Custodian's proposal: SQLite outside Git, with a decision on whether it may be
accessed in the interactive cycle or in no cycle.

Agent's proposed distinction:

- **memory**: knowledge, decisions, verdicts. Remains versioned in the repo;
- **recollection**: episodes — conversations, cycles, denials. Goes in SQLite.
  Some already exists, scattered among harness transcripts and the mail of the session channel.

## Conditions

So that recollection does not become the second memory criticized in Hermes
and Buzz (integration study closed 2026-11-24, in Git):

- **derived, never a source**: deleting it must not lose anything the repo
  cannot reconstruct, apart from the episode log;
- **access is declared in the delegation**: modes live versioned in
  `autonomy.md`; content does not;
- **start at none and advance in steps**, as with any delegation;
- **what matters returns to the repo**: recollection is never the only place
  for a decision, and the `/commit` gate is where it returns, as in filing back;
- **provenance**: a decision using a recollection cites it in the report;
- **one recollection per group, not per host**.

## Questions from real episodes (2026-12-22)

Each question below was asked in a real episode and Git could not answer it.
What Git already answers stays out: what changed, who decided it (the
`Autonomy:` trailer) and what each stage produced (`Outcomes:`).

- **Which procedure handled an item?** Issue #5 (2026-12-13) was accepted in
  `39cfd8e`, but neither the commit nor the task says whether `/intake` routed
  it, and the custodian does not recall (2026-12-22). So the skill's first
  real test cannot be counted ([incoming channel](incoming-channel.md),
  step 8).
- **What did a past session see, and what did it leave out?** Issue #2 waited
  three days. That the 2026-12-08 routing named only the forwarded issues is
  derived from step 6 of the same task and was not confirmed by that session.
- **What did the agent claim in chat before an act?** The delegation case of
  2026-12-03 ([capture](../i1/delegation-case-method-2026-12-03.md)): a chat
  claim was wrong on two points out of three. The check in
  [delegable reconstruction](../i3/delegable-reconstruction.md), «Does the rule
  work in chat?», depends on sample reviews of reports outside the rounds,
  and those reports leave no versioned trace.
- **Which tool calls were denied, and were they retried?** The `nixos` round
  of 2026-10-24 (`kb/agent-as-user.md`): a denied command was never retried,
  and no other tool of the round could see what it would have shown.
- **What passed between sessions, and at whose request?** A forward such as
  the `nixos` mail of 2026-12-21 (`4fd755c`), or the deadlock between two
  sessions in the `abbinatore` case of 2026-11-20.

One case shows the opposite path: empty outcomes «returned in conversation and
left no trace» until the `Outcomes:` trailer moved them into the repository
([tripartite arms](../i3/tripartite-skill-arms.md)). That is the condition
«what matters returns to the repo» at work. An episode that keeps recurring
becomes a versioned field; it does not stay in recollection.

### Where the episodes are now (measured on `luna`, 2026-12-22)

- **Harness transcripts** are per host and per project directory. On `luna`,
  `method` has two transcripts, the oldest from 2026-12-17, the day the home
  checkouts moved from `deck`. Everything earlier, including the #5 session,
  is on `deck` or lost. `deck` was not read. Retention is the harness default
  because `cleanupPeriodDays` is not set in `~/.claude/settings.json`; that
  default is declared by the vendor and was not measured here.
- **Session-channel mail** reaches the pane's inbox (message #24 is still
  readable there). TUIOS's saved session state (`~/.local/state/tuios/sessions/`)
  does not contain the mail. Whether mail survives the pane or the daemon was
  not checked.

The same group already has its episodes on two hosts: that is the reason for
the condition «one recollection per group, not per host».

## Form (proposed by the agent, decided 2026-12-22)

**Schema**: one SQLite file derived from the sources, which can be rebuilt by
reading them again:

- `episode`: group, repository, host, harness, source reference (transcript
  file and id, mail id), start, end, kind (`session`, `round`, `message`);
- `event`: episode, time, kind (`skill`, `denial`, `message`, `question`,
  `answer`, `claim`), actor, a short excerpt, never the whole transcript;
- `ref`: event → commit SHA, issue or pull request, file. These links let a
  commit lead back to its episode and an episode lead to its commits.

**Location**: on the coordinator's host (`luna` for the home group), outside
every checkout and never served by the group site. That site has no
authentication of its own
([capture](../i1/group-site-auth-nixos-2026-12-08.md)), and the episodes of
`salute` and `economia` carry health and finance data. The extractor would be a
canon tool with `--root`, like the coordinator's tools. Which hosts it collects
from and when is the host's concern, declared in `nixos`.

**Access modes**, written in `autonomy.md` and advanced one at a time:

1. `none`: the rule until 2026-12-22.
2. `on request`, the current mode since 2026-12-22: in session, when the custodian asks, the agent queries
   recollection and cites the episode id in its report.
3. `perceive`: a round reads it as a channel, for example to count denials or
   to find an item routed without a trace.

The agent never writes into recollection; only the extractor does.

The change to the `CLAUDE.md` «Memory» rule is applied (decision below).

## Git first (custodian, 2026-12-22)

Rereading the five questions against the fear of memory in host dotfiles: two
are better answered in Git. The procedure that handled an item goes in the
commit body (incoming channel, step 8). The denials of a round belong in the
round's report and commit body. The canonical `cycle` protocol asks for them since 2026-12-22 (step 8). Recollection keeps the other three, which by
nature do not reach a commit. The rule is in `autonomy.md`, «Recollection».

## Decision of 2026-12-22

The custodian decides that recollection enters the method, in mode
`on request`: criterion `recollection-access` in `autonomy.md`, «Recollection»,
and the «Memory» rule of `CLAUDE.md` updated. Until the extractor exists, an
on-request query reads the sources directly (transcripts, mail), read only.
That is the agent's reading of «on request», written into the criterion.

## Steps

1. ~~Questions from real episodes~~ done 2026-12-22, above.
2. ~~Schema, location and access modes~~ done 2026-12-22, above.
3. ~~Custodian's decision~~ done 2026-12-22: `on request`.
4. ~~Write the extractor~~ done 2026-12-22 for Claude Code:
   `o3/recollection.py`, tests in `tests/test_recollection.py`. It takes
   `--db` with no default and refuses a path inside a Git working tree.
   `build` drops and rebuilds the file; a second run gives the same rows.
   `search`, `episode` and `refs` open the file read only. Measured on `luna`
   on 2026-12-22, with the file in the session's scratch folder: 24 episodes
   from five repositories and 1224 events. `refs 4fd755c` leads back to the
   episode that made that commit. Codex is not read: there was no Codex
   session on `luna` to check its format against.
5. ~~Declare the location on `luna`~~ done 2026-12-22 in `nixos` `676090b`
   (read here): `~/.local/state/recollection/recollection.sqlite`, folder 0700
   and file 0600, outside every checkout and the group site. The home command
   `recollection build|search|episode|refs` wraps `o3/recollection.py` with
   that `--db`, keeping the canon's names (`kb/language.md`). It rebuilds only
   on request, with no timer. Transcripts are kept 365 days
   (`cleanupPeriodDays` in `claude-code.nix`, the custodian's value), active on
   `luna` and, since 2026-12-24, on `deck`: the `nixos` round `1a0c297`
   declares `deck`'s system and home aligned to `nixos` `30abc59`, which
   contains `676090b` (measured here). `game` is off and not aligned.
6. Collecting from `deck`: `build` copies the `deck` transcripts into a
   temporary folder through `ssh` and `tar`, read only, deletes the copy after
   the build, and prints the hosts included and missing (declared by the
   `nixos` session). Not done yet: `deck` suspends and wakes only when the
   custodian wakes it (No route to host on 2026-12-22 and again at the
   2026-12-24 round; awake that morning per `nixos` `1a0c297`). The first
   build gave 25 episodes and 1269 events, with `deck` missing. The deletion
   of the #5 transcript expected around 2027-01-12 under the harness default
   no longer applies once the 365 days are active on `deck` (derived from the
   alignment above, not measured on `deck`). On 2026-12-24 the custodian
   chose to leave the step waiting rather than wake `deck` in the round.
7. First query on request: whether `/intake` routed #5, on the `deck`
   transcript of 2026-12-13. The answer closes or keeps open step 8 of
   [incoming channel](incoming-channel.md).
8. ~~Denials in the cycle report~~ done 2026-12-22, decided by the custodian:
   the canonical `cycle` lists the round's denied tool calls in the report and
   in the body of the round's commit.

## Completion criterion

Recollection answers an on-request question that Git cannot answer (step 6),
with the episode cited in the report. The episode tables come from the
extractor, and anything that has to last has returned to the repository.

Connections:

- [group communication](../kb/group-communication.md)
