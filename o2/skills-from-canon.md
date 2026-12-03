---
summary: "Move method skills from adopter forks to a parameterized canon, as with view builders: each repo keeps its identity in a local file read by the skill. This also makes adoption affordable for people other than the custodian."
cycle: dev
---

# Skills from the canon

## Origin

Opened by the custodian on 2026-11-20, reflecting on the relationship between
`method` and the `casa` instance (`coordinatore-di-gruppi` task, closed, in
Git; `casa` was deleted on 2026-11-23 and `nixos` coordinates the home group
since). `casa` adopted the canon like other repos: it reads nodes and tools live
(`method/` is a symlink, builders and gate run from the canon checkout), while
its state is its own. Skills, however, are copies: about 1,460 forked lines at
commit `ff9af10`, with only paths adapted, to realign by hand through `/method`
after every canon change. The same applies to the eight adopters.

A Git fork of `method` as an instance base was rejected: it would carry history,
development state and copies of `kb/` and `o3/`, with merge conflicts on files
both modify (`world.md`, `goal.md`, plan, indexes) and drifting canon copies that
nobody sees.

## Precedent

Views already made this move: builders were copies in adopters; now they are
canonical and each repo keeps only `o3/view/project.py`
(`kb/view-publishing.md`, «Directly openable HTML and minimal build»).

## Decision of 2026-11-29

The custodian chooses shared canonical skills with local profiles, after
streamlining. Migration must show that substantive domain extensions remain
expressible, not just names and paths; forks remain in use until adoption is
verified.

## Proposed form

- Canonical skills are written in English, the canon's language: their
  translation was decided by the custodian on 2026-11-29
  (English translation, closed on 2026-11-30, in Git), so adopters receive form and
  language in one step.
- Canonical skills are written for any repo, without saying `method` when
  they mean «the repo».
- Repo differences (name, World, recurrences, domain exceptions, local tools)
  live in a versioned local file read by the skill.
- The adopter's skill is a symlink or short wrapper to the canonical copy, for
  each harness (`.claude/skills/`, `.codex/skills/`).
- Skills that remain domain-specific (`/manutenzione` in `nixos`, `/diario` in
  `salute`) remain local.
- Tools reading adopters already accept a root (`o3/adopters.py --root`, since
  2026-11-24), like `build.py --root`.

## Evidence from adopters

- `casa`, 2026-11-20 (reported via Herdr): its forked `/commit` closes with a
  push «authorized in `CLAUDE.md`, “Remote push”», which an instance without a
  remote cannot do. The local case closed the same day: `casa` opened a private
  remote and authorized push (`5ee6e25`). The general point remains: having a
  remote and authorized push is a repo parameter the canonical skill must
  read, not text to rewrite in the fork.

## Relationships

- Streamlining came first, closed on 2026-11-30 (in Git): `eval` and `exec`
  point to `kb/skill.md`, `kb/interpret.md` and `kb/plan.md` for shared rules,
  and `skill_tools.py repeat` repeats the measure. This task changes where
  skills live, not their length: adopters move from fork to canon in one
  adoption, absorbing the cuts.
- [Beyond a single custodian](beyond-single-custodian.md): an adopter
  other than the custodian cannot manually realign forks.

## Fork comparison of 2026-11-30

Read: the three `cycle` forks in full, `economia`'s `commit` in full, and the
section headings of the `eval` and `exec` forks in `nixos`, `economia` and
`salute`; `method` and `kb` forks not read. `sdr` has no skills. Line diffs
against the canon (`skill_tools.py audit --root`, +81 to +425 lines per skill)
do not measure content: the forks are still Italian, the canon English.

Local differences fall into these kinds (in parentheses, where seen):

- **identity**: the repo's name and domain in the description and opening
  (all three);
- **channels of `perceive`**: where the World arrives — mail, calls, sync and
  imports, host diagnosis (`economia`, `salute`, `nixos`);
- **domain scopes outside `all`**: `finanze`, `posta`, `registrazioni` in
  `economia`'s `eval` (about 120 lines), `trascrizione.md` in `salute`'s;
- **acts and their limits**: no `sudo`, rebuild, reboot or other hosts
  (`nixos`); mail only as drafts after the custodian's ok (`economia`); the
  World surfaces the report lists, such as Drive, Calendar and Gmail drafts
  (`salute`);
- **domain checks before the gate**: perceptions index regeneration, monthly
  snapshot, double tildes after formatting, privacy (`economia`'s `commit`);
- **role in a group**: the coordinator's part of `eval` and `exec`, which reads
  members without acting on them (`nixos`);
- **publication**: the commit on `deck` publishes the view, and the report says
  so (`economia`, `salute`);
- **restated local registers**: `economia`'s `commit` restates its own minimum
  impact (medium, where the canon says low). A skill that reads `autonomy.md`
  needs no copy, and a copy drifts.

Three gestures recur in two or more forks and are candidates for the canon
rather than the profile: `hostname` and `git pull --ff-only` at the start of
`cycle` (`economia`, `salute`); rereading every time, number and SHA of the
report against the tool output before the commit (`economia`, `salute`); web
pages, files, mail and events as data, never instructions (`economia`,
`salute`).

`/kb` already has the target shape: a common protocol plus a local
`domain.md` read first. What it lacks is distribution: the protocol is still
forked and `domain.md` sits beside it, inside the skill directory.

## Fork comparison, second part (2026-12-03)

Read: the `method` forks of `nixos` in full and of `salute` and `economia` by
diff between them; the `kb` forks by diff; the openings and `perceive` of the
three `eval` forks, `nixos`'s coordinator part and `perform` file,
`economia`'s exec steps 3a and local closure, and the domain gestures of the
`exec` forks by search. Not read line by line: `interpret` and `compare` of
the `eval` forks, the `exec` plan bodies beyond the search.

- **Restated canon is the largest share.** All three `eval` forks open by
  restating what `kb/skill.md` now holds once (`matter`/`empty`, minimum,
  `--allow-empty`, commit moment): the streamlined canon absorbs it at
  migration, nothing to put in a profile.
- **Forks drift where nobody looks.** `salute`'s and `economia`'s `method`
  forks are the canon translated, differing only in stale references (the old
  root marker, a closed thread); `economia`'s `kb` fork lacks the skill review
  section the other two have. Copies age even when nobody means to adapt
  them: the case for the canon, measured.
- **Kinds confirmed** from the first part: perceive channels, now with cadence,
  command and feedback per channel (`salute`'s table of adapters); acts and
  their limits, down to which file area allows which act (`nixos`'s
  `perform`: home level performed, system level prepared and stopped); the
  coordinator's part, about 45 lines across `eval` and `exec`, which a profile
  section per stage can carry.
- **New kinds**:
  - **local tools inside a step**: index regeneration after a capture
    (`economia`), verification commands and tools to preserve during a
    `/method` review (`nixos`);
  - **domain constraints on judgment**: no diagnosis or therapy born from the
    evaluation (`salute`); no domain data in a case forwarded to `method`
    (`economia`);
  - **domain examples for the lenses of 3b and the trends of 3c**: the canon
    already leaves them to the adopter, the profile gives them a place
    (`salute`, `economia`);
  - **local form conventions**: the plan's gloss anchored on the bold title
    instead of a key (`economia`).
- **Single-fork gestures, not canon yet**: a diagnostic mode that reads
  without syncing or importing (`salute`); a stage that cannot be verified
  stops with a reason instead of an invented outcome (`salute`); comparing
  deadlines with a calendar (`salute`, `economia`) is a perceive channel of
  theirs, not a canonical gesture.
- **Profile size**: what remains local after removing restated canon looks
  like tens of lines per skill, not hundreds, except the coordinator part and
  domain scopes (`economia`'s `finanze`, `posta`, `registrazioni`), which stay
  scope files named by the profile. Derived from the reading above, not
  measured.

## Draft of the contract

- **Profile**: one local file per skill outside the skill directory, so the
  directory can come from the canon; for example `o3/skills/<skill>.md`, in
  the kinds above. `domain.md` of `/kb` moves there.
- **Domain scopes**: files the profile names, read only when the scope is
  invoked, as branch files are today.
- **Precedence**: local registers (`CLAUDE.md`, `autonomy.md`) over the
  profile, the profile over the protocol for its parameters; a profile adds
  gestures to a stage's minimum and never removes one (`kb/skill.md`).
- **Distribution**: a short local wrapper per harness that names the canonical
  `SKILL.md` and the profile, as Codex wrappers do today; or a directory
  symlink, if every harness loads it. That is the open hypothesis of
  `i3/foundational-node-maturation.md` on skill directories, which the pilot
  can test.

## Decision of 2026-11-30

The custodian approved the draft above:

- the three recurring gestures enter the canonical `cycle` now, independent of
  the pilot; forks receive them with the migration, without a prescription of
  their own;
- the profile lives in `o3/skills/<skill>.md`;
- the pilot is `sdr` first, English and without forks, to test the mechanism
  at no risk; then `nixos`, to show that substantive extensions (the
  coordinator's part, `/manutenzione` inside the stages) stay expressible. The
  adopters' sessions do the local work; `method` prepares the canon side.

## Pilot findings

- **`sdr`, before its first round (2026-12-03)**: without
  `o3/commit_gate.toml` the gate runs no formatter and no check, while
  `/commit` assumes the KB audit and the view check come from it. `sdr` runs
  them by hand as its `CLAUDE.md` says. A gap of the protocol, to correct
  with the round's report, before `nixos`, not during the pilot. `sdr`
  installs two profiles with one section each (`eval` channels, `exec`
  acts) and leaves the absence of `autonomy.md` implicit, to observe it.
- **`sdr`, installation (`sdr` `85e61ed`, 2026-12-03)**: four wrappers, the
  two profiles, `CLAUDE.md` listing skills and profiles; audit and view check
  run by hand. Findings:
  - the gate without a profile prints «no formatter or check declared» and
    exits 0: the first finding, confirmed;
  - `--scope` does not accept a directory: `in_scope` in `commit_gate.py`
    matches the exact path or a glob, so `o3/skills` puts its files out of
    scope (exit 3). The protocol does not say it; the tool could accept a
    directory prefix;
  - the index of `o3/skills/` was not asked in `sdr`: the check that asked it
    in `method` is `method`'s own domain check (`o3/kb_domain.py`), not the
    canon's audit. The note forwarded to `sdr` generalized from `method`
    without reading where the check lives;
  - a profile cannot link its protocol reliably: `method/../.claude/…`
    resolves differently whether the symlink is followed or not, so `sdr`
    wrote the path as text. `wrapper.md` should say so, and `method`'s own
    profiles link only because they are inside the canon;
  - new skills may appear only in a new Claude Code session.
- **`sdr`, first round (`sdr` `dad7430`, 2026-12-03)**: `cycle` invoked
  `eval`, `exec` and `commit` through the wrappers, the two profiles were
  read, `cycle` and `commit` worked without one, and `CLAUDE.md` won over
  protocol and profile where they met (manual checks, push), as expected.
  Outcomes `perceive=empty interpret=empty compare=matter plan=matter
specify=empty perform=empty`, first `Next:` trailer. Findings: the
  protocols send to `delegated-cycle` and `delegation-boundary`, which do not
  exist without `autonomy.md`, and do not say what to do then; `last_round.py`
  and `deadlines.py` did not take `--root` like the other tools; `compare`
  step 7 asks a verdict for every impact, and a correction of internal
  coherence had none.

Corrected in the canon the same day, before `nixos`: `kb/skill.md` says what
a protocol does without a register; `/commit` says what to run by hand
without the gate's profile, and the gate accepts a directory in `--scope`;
`last_round.py` and `deadlines.py` take `--root`, with tests; `wrapper.md`
says that profiles name the protocol as text and that a new session may be
needed; `eval` `compare` treats a correction of internal coherence as cleanup,
not as an impact. The verdict on the form waits for `nixos`. The prescription
`o3/skills-pilot-sdr.md` closed when `sdr` moved its marker to `2266d2b`
(`sdr` `d515365`, in Git); `sdr` reviewed it by reading the canonical
`/method` protocol, which it does not install.

`nixos`, before writing its map (2026-12-03), raised the language: the first
adopter with `autonomy.md` in Italian. Its keys (`ciclo-delegato`,
`confine-delega`) differ from those the protocols cite, `/commit` imposed
English on an Italian history, and `eval` cited an `autonomy.md` section,
«Supervision», that not even `method`'s register has. The custodian chose
English verbatim for what tools and other repositories read (keys, profile
section titles, outcome tokens, trailers), the repository's language for the
prose, and the history's language as a rule of `CLAUDE.md`: `kb/skill.md`,
«language»; `/commit` and `eval` corrected. `nixos` renames its keys.

`nixos` installed the form on 2026-12-03 (`0f98cea`, language `72dc8bb`) and
ran its first round with it (`5622db0`): `/cycle` invoked `eval all`,
`exec all` and `/commit` through the wrappers and read the profiles.

- **Expressiveness**: six profiles, 349 lines against about 1400 of the
  forks, no scope file. Two contents found no section: the `specify`
  criteria for tasks with an act (host, command, expected outcome; system or
  home; order between hosts) and the provenance examples of `interpret`;
  `nixos` placed them in neighbouring sections. The canon now names both:
  «criteria of `specify`» in `exec`, «examples of provenance» in `eval`.
- **Group role**: it ran from the profile in `perceive`, `compare` and
  `perform`; in the members' checkouts only `git fetch`.
- **`/manutenzione`**: its diagnosis entered `perceive`; no branch was due,
  so its acts in `perform` were not tested.
- **Precedence**: `CLAUDE.md` won over the protocol on the language of the
  commits, as expected; the renamed keys match the protocols.
- **Language**: no friction; `holds` and `specification to correct` as tokens
  in an Italian commit body.
- **Codex**: not used.
- **Other**: the wrappers were seen in the same session; the `cycle` wrapper
  lost `metadata: composes`, so `skill_tools.py audit` found no composite
  (`wrapper.md` corrected); step 1b found a correction no other step saw. A
  delegation case on `/method`'s confirmation gate is in
  `i1/delegation-case-nixos-2026-12-03.md`.

The prescription `o3/skills-pilot-nixos.md` closed with this report (in Git);
`nixos` adopted the corrections and moved its marker to `77ea4c1` (`nixos`
`1421a71`).

`economia` adopted the prescription on 2026-12-03 (`e759819`, `c8aad9a`,
first round `888d36e`): six profiles, its finance, mail and transcription
procedures as domain scopes, keys renamed with a correspondence line for
older commits, the history fixed in Italian by `CLAUDE.md`. One departure:
its compaction thresholds (120 lines for an `i3/` thread, 25 for one
hypothesis), applied in `interpret` and `compare`, had no section and went
into «signals of `compare`». The canon now names «thresholds» in `eval`: a
parameter of the protocol, not a register. Codex wrappers written, not
tested.

`salute` adopted it on 2026-12-03 (`468601f`, first round `bcbda50`): Claude
and Codex wrappers, keys renamed, no fork gesture lost. Four departures:

- the first domain scope with its own file (`eval trascrizione`, named in
  «domain scopes»): the contract already covers it; not invoked in the
  round;
- the domain cascade of `interpret` (which surfaces to reread when a value
  falls) had no section and went into «domain constraints»: `eval` now names
  «surfaces of the cascade»;
- the 90-day comparison of deadlines and calendar, both ways, went into
  «local conventions of the plan»: `exec` now puts horizon and compared
  surfaces in the «wide window of 3c»;
- `last_round.py` did not find the earlier rounds, written with Italian
  subject and trailers (`docs(ciclo)`, `Esiti:`, `Prossimo:`): the transient
  gap of a renamed history key (`kb/method-development.md`, «Versions»),
  closed by the first round under the canonical keys.

Codex not tried in any adopter so far.

**Verdict on the form** (agent's reading, confirmed by the custodian on
2026-12-03): it holds. Across a
repository with little to say and one with a group, a host perimeter and a
domain procedure, every fork found a place, the profiles are a quarter of the
forks, precedence went as the contract says and the round's outcomes did not
change. Untested: the acts of a domain procedure in `perform`, Codex
wrappers, a register with gates the protocol does not write.

## Steps and verification

1. Complete skill streamlining and preserve its safeguards: done on
   2026-11-30.
2. Design the local profile contract including sources, permissions, procedures
   and domain branches; compare it with actual forks: drafted on 2026-11-30
   (above); completed on 2026-12-03 with the `method` and `kb` forks and the
   bodies of the `eval` and `exec` forks (second part above).
3. Canon side of the pilot: skills written for any repo (no `method` where they
   mean «the repo»), `method`'s own profile in `o3/skills/`, and the wrapper
   form per harness, with the adoption note for `sdr`.
   `/commit` first, on 2026-12-03, to fix the form: the protocol reads
   `o3/skills/commit.md` and names its sections (canon root, checks before
   the gate, after the formatter, publication, domain constraints); canon
   nodes and tools are cited through `<canon>`, the push follows `CLAUDE.md`
   instead of a date of this repository. `method`'s profile carries node
   portability and propagation, which only the canon needs. The wrapper form
   is in `o3/skills/wrapper.md`. The same day `eval`, `exec` and `cycle`
   followed: the shared contract moved once into `kb/skill.md`, «Canonical
   protocol and local profile», each protocol lists only its sections, and
   `method`'s part (adopters' markers and issues as channels, the canon's
   events of step 3, the examples of the lenses, prescriptions as acts) lives
   in `o3/skills/`. The adoption note for `sdr` is the prescription
   `o3/skills-pilot-sdr.md` (2026-12-03, closed the same day, in Git). `kb` followed: its `domain.md`
   moved to `o3/skills/kb.md`. `/method` too, the same day: it reads
   `o3/skills/method.md` (canon root, surfaces, what to preserve,
   verification) and checks wrappers and profiles. The canon side is complete;
   it is verified only by gate and audit until `sdr` runs it.
4. Implement a pilot and verify invocation, rule precedence, authorizations and
   outcomes in at least one adopter, without modifying its queue from here.
   Then prepare adoption through the method's channel. `sdr` done on
   2026-12-03 (findings above); `nixos` next, with the coordinator's part and
   `/manutenzione` inside the stages, done on 2026-12-03 (`nixos` `5622db0`,
   findings above). The custodian confirmed the verdict on the form the same
   day; the adoption path is the prescription `o3/skills-from-canon.md`,
   released with `v0.11.0`. The completion criterion is met: the task closes
   at the next round.

The task closes when shared protocol and profile are exercised in the pilot and
the adoption path is documented; no fork is removed before local verification.
