# Prescriptions

Index of `o3/`: the cycle's **o3 stage**, the versioned act prepared on the
runtime World. The stage's meaning lives in [perform](../kb/perform.md).
Method's runtime World is its adopters: method's o3 is the **propagation
runbook**, the per-repo recipe bringing an adopter to the new canon. The
adopter's `method` executes it: o3 prescribes, method acts
([action-cycle](../kb/action-cycle.md)). A prescription arises when an i1
signal ([perceptions](../i1/perceptions.md)) has been evaluated and produced a
canon change; it remains until the custodian's adopters record adoption in their
markers. For an adopter maintained by others, its declared version is
authoritative: adopting a tag means adopting its prescriptions
(`kb/method-development.md`, «Versions»). The skill scope maintaining this
stage is `perform` in [exec](../.claude/skills/exec/SKILL.md).

## Division of work

`method` prescribes the canon **through its own concepts**; the adopter
customizes the **last mile** against its real state.

- Here live the _what_/_why_ and the recipe in method vocabulary, plus
  per-repo touchpoints `method` already knows — **clues to verify locally**,
  not literal orders.
- The adopter's `method` maps to actual files, paths, names and structure after
  reading the updated repo: this is the [cognitive-fidelity](../kb/cognitive-fidelity.md)
  checkpoint. Method's model of a repo is an observatory snapshot and may
  drift, so do not precompute it where the represented territory changes.
- **Customize per repo** in a dedicated prescription only when application
  really differs across adopters; if the difference is only _which_ files
  exist, one runbook with per-repo notes suffices.

## Contents

Prescriptions adopted by all adopters leave the index; their history is in Git.

- [Pilot: canonical skills in `nixos`](skills-pilot-nixos.md) — for `nixos` only: forks mapped onto protocols, profiles with the coordinator's part and `/manutenzione`, one round, a report on expressiveness and precedence.

## Procedures

Permanent runbooks that `method` executes on itself as observatory, not recipes
for adopters to adopt: they remain as long as needed.

- [Adopter entry](adopter-entry.md) — the group coordinator checks local
  adoption and adds the new repo to its members; `method` records the territory
  entry. Neither governs the new repository's queue.
- `skills/` — profiles of the canonical skills: `method`'s own
  (`skills/commit.md`, `eval.md`, `exec.md`, `cycle.md`, `kb.md`, read by the
  protocols like any adopter's) and the
  [wrapper form](skills/wrapper.md) adopters use instead of a fork. Pilot of
  [skills from the canon](../o2/skills-from-canon.md).

## Tools

The **deterministic executors** of the development cycle (`cycle: dev`) act on
the artifact, not the runtime World. Their runtime counterpart in code-based
adopters is the domain's `scripts/`. They live in `o3/` because Perform is
their stage: executable rather than narrative prescriptions.

- `kb_tools.py` — core KB audit. Commands: `audit`, `backlinks <node>`,
  `orphans`, `readme`, `migration`, `terms`, `facets`, `tasks`, `inventory` /
  `coverage`. The `audit` report is an i1 diagnosis on stdout. With `--root DIR`
  it checks another repo, which declares its profile in `o3/kb_tools.toml` and
  domain checks in `o3/kb_domain.py`. Method's domain check verifies every
  `o3/` tool is registered here. Tests: `python3 -m unittest discover -s tests
-p 'test_kb_tools.py'`; domain check in `test_kb_domain.py`.
- `kb_profile.py --root .` — shared quantitative profile and `kb/` manifest:
  node size, maturity, exclusions and fingerprints; exits 1 for invalid
  states/frontmatter, 2 for unreadable corpus. Does not verify facts or
  sources. Test: `python3 -m unittest discover -s tests -p 'test_kb_profile.py'`.
- `deadlines.py` — checks plan deadlines and recurrences, of another
  repository with `--root`
  ([plan](../kb/plan.md), «Check of deadlines and recurrences»). Test:
  `python3 -m unittest discover -s tests -p 'test_deadlines.py'`.
- `last_round.py` — the repo's last round and last `Next:` (`--root` for
  another one), without
  spellings to quote. Tests in `tests/test_last_round.py`.
- `adopters.py` — read-only view of adopters declared in `world.md`: `status`,
  `log` and `show` of their interface with the canon. With `--root DIR`, reads a
  group instance's members for its coordinator; members declared on another
  host are not read, and their version is authoritative. Test:
  `python3 -m unittest discover -s tests -p 'test_adopters.py'`.
- `prescriptions.py` — `check <name>` reports adopters that have adopted a
  prescription; `close <name>` removes it when those readable here have
  adopted it, while off-host adopters' versions are authoritative: the only
  `o3/` act delegated to the cycle. With `--root DIR`, a coordinator checks
  its members without closing. Test:
  `python3 -m unittest discover -s tests -p 'test_prescriptions.py'`.
- `canon.py` — read-only canon history from an adopter instead of `git -C`.
  Test: `python3 -m unittest discover -s tests -p 'test_canon.py'`.
- `commit_gate.py` — deterministic `/commit` gate: `before` formats and runs
  checks in `commit_gate.toml`, `check` compares the working tree before
  staging, `after` checks trailers. Test:
  `python3 -m unittest discover -s tests -p 'test_commit_gate.py'`.
- `skill_tools.py` — deterministic skill and permission measurements and
  checks, without judgment ([skill](../kb/skill.md)): `audit`, `rank`, and
  `repeat` for verbatim repetition of nodes and other skills per section. Test:
  `python3 -m unittest discover -s tests -p 'test_skill_tools.py'`.
- `chat/` — group site chat, under development
  ([coordinator chat](../o2/coordinator-chat.md)):
  - `trial_acp.py` — ACP trial client from 2026-11-14: launches
    `claude-agent-acp` or `codex-acp` in a directory, sends prepared prompts
    and responds to permission requests, with a JSON Lines log. No test because
    it talks to an external adapter.
  - `serve.py` — loopback-only chat server:
    `python3 method/../o3/chat/serve.py --instance <instance checkout>`, port 8100. Renders `chat.html`, opens sessions in group repos (the instance and
    `## Members` with neighboring checkouts), and rejects non-loopback `Host`
    and foreign `Origin` values.
  - `acp.py` — one ACP session for chat: launches the adapter, translates the
    protocol into numbered events and holds permission requests until the
    custodian chooses; no automatic response.
  - `chat.html` — page for repo and harness choice, streaming messages, tool
    calls, plan, permissions with diff and adapter-declared modes. Tests of
    `serve.py` and `acp.py` with a fake adapter:
    `python3 -m unittest discover -s tests -p 'test_chat.py'`.
- `view/` — view builders launched from this checkout for each repo (canon,
  see [view](../kb/view.md)):
  - `build.py` — **single entry point**: `python3 o3/view/build.py` checks
    source contracts, regenerates pages, deck, home and assets in `../view/`,
    removes outputs no longer produced, formats with Prettier and checks the
    watertight boundary (no emitted URL leaves `../view/`). It builds in a
    temporary directory and touches `../view/` only after success; `--check`
    verifies without writing, `--publish DIR` publishes from a clean commit.
    Python also runs on Windows hosts.
  - `repo_root.py` — root of the repo to render: with `--root DIR` this
    checkout's builders render another repo, which keeps only `project.py` and
    domain modules in `o3/view/` (`python3 method/../o3/view/build.py --root .`
    from the adopter). Test:
    `python3 -m unittest discover -s tests -p 'test_repo_root.py'`.
  - `publish.py` — clean-commit publishing called by `build.py --publish`:
    sources exported with `git archive`, one directory per version, `current`
    pointer swapped only after successful build, `status.json` for the last
    attempt, PID lock and queued request. Test:
    `python3 -m unittest discover -s tests -p 'test_publish.py'`.
  - `project.py` — the one file each repo keeps locally: code, language,
    accent color (written to `view/assets/theme.css`), stage descriptions on
    home, deck source, domain CSS and scope exclusions.
  - `sources.py` — shared library: plan, task and register parsing, plan × o2
    and i3 × goal contracts, Pandoc and deck rendering; not invoked directly.
    Plan contract tests: `test_direction.py` (`## Direction`),
    `test_legend.py` (`w`/`p` markers against legend entries) and
    `test_recurrences.py` (`## Recurrences`); `test_deck_exit.py` checks deck
    output, common fragment and build.
  - `build_pages.py` — 1:1 pages for `goal.md`, `world.md` and the six
    collections, at the same repo paths, with common navigation, links rewritten
    within the boundary and images copied beside them. Regression tests:
    `python3 -m unittest discover -s tests -p 'test_build_pages.py'`.
  - `build_system_image.py` — minimalist static home: summarized registers, one
    primary link per stage and the deck as its own entry.
  - `serve.py` — serves only `../view/` on private networks:
    `python3 o3/view/serve.py`, port 8000, Ctrl-C to stop; the privileged host's
    permanent service launches the same script with `--port`. With
    `--publish-root DIR` it serves the published version and `/_status`, and
    exits 3 without a valid version (`--check` only checks); with `--group BASE
--instance NAME` it serves the group site. Standard library only, no
    dotfiles or directory listings.
  - `group.py` — group site: reads members from `## Members` in an instance's
    `world.md` (the build renders them in `../view/group.json`) and composes
    the group home on demand from members' published views. Test:
    `python3 -m unittest discover -s tests -p 'test_group.py'`.
  - `assets/` — canonical CSS copied into `../view/assets/`: `page.css` for
    pages, `system-image.css` for home, `deck.css` for the deck.

Every file in `../view/` has a canonical source; the generator checks source
contracts ([view](../kb/view.md)):

- `../view/<path>.html` ← `../<path>.md`, for `../goal.md`, `../world.md` and
  every `.md` in the six collections;
- `../view/presentation.html` ← `../presentation/presentation.md`, with the
  plates copied from `../presentation/`;
- `../view/index.html` ← `../README.md` title, `../goal.md` and `../world.md`
  register intros and slot configuration; it _links_ collections, not renders
  them;
- `../view/group.json` ← `## Members` in `../world.md`, only in a group
  instance.

`view/build.py` and `kb_tools.py audit` are the minimum check after structural
changes.
