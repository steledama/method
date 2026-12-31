---
summary: "The method moves beyond a single custodian: on 2026-11-23 distribution became a project purpose. Versioned method can be adopted by people unknown to the custodian in repos he does not control; signals arrive through issues and PRs rather than audits. tt-sviluppo is the first adopter treated as external. View publishing became its own task on 2026-12-03 and was decided on 2026-12-22; the versioned package remains, after the project name. On 2026-12-23 the custodian deferred the work group's tag and outsider role: method is his alone today, so luna and svezia are both live checkouts on main."
cycle: dev
---

# Beyond a single custodian

## Origin

Until 2026-11-13 this task was «Publishing decided by the repo»: the repo
declares where it publishes; the host keeps one port with a router in front of
one server per repo and a list of allowed checkouts (`nixos` proposal of
2026-10-31, adopted by the custodian on November 8). That design was abandoned
and remains in Git with its point-by-point evaluation.

On 2026-11-13 the custodian reconsidered it in session, starting from the need
to show method's view at the office. A second view on `svezia` would have lagged
behind `deck` or required a separate clone: the request to `nixos-lavoro` was
canceled before any change. The view remains one, on the home server. Since
2026-12-06 it is served under `/method/` of the home group site (`nixos`
`ef0066d`), today `luna:8002/method/`. By custodian decision the office does
not reach it: no port forward, because a forward of 8002 would expose the
whole home site, and `norvegia`, a home VPN peer limited to `luna` for TUIOS,
finds the site's port closed (`nixos` `4ec6ec4`, 2026-12-17).

## The question

At the time the method assumed one custodian, eight mostly local repos and
hosts he configured himself. What needs rethinking if an adopter is someone the
custodian does not know, with their own hosts and repos?

Two surfaces already show it:

- **View publishing**: the host says who serves what (`kb/view-publishing.md`,
  «Service on private networks»).
- **Adopter observation**: `/adottanti` and `o3/adopters.py` read a closed
  list in `world.md` through local checkouts and `ssh`.

## Findings on 2026-11-13

The three findings on view publishing moved on 2026-12-03 to the view
publishing task, closed on 2026-12-22 (in Git): the decision is in
[`kb/view-publishing.md`](../kb/view-publishing.md).

- The production and standby roles of `nixos-lavoro`, on which the old task's
  evidence rested, no longer exist: `svezia` is the server, `norvegia` the
  development workstation.
- The adopter audit assumes the custodian can read every repo. With unknown
  adopters, the observatory changes nature or disappears.

## Distribution

Added by the custodian on 2026-11-20, reflecting on the relationship between
`method` and the `casa` instance. This is a third surface beside publishing and
observation: how to adopt the method without being the custodian. Adoption then
assumed a `../method` checkout beside the repo on the same host, a symlink
always reading the latest canon, and an instance assembled manually by copying
structure, skills and `CLAUDE.md`. This works for the custodian's dogfooding,
not for an adopter unfamiliar with canon history.

The emerging form, to decide when resuming the task:

1. **Canon as a versioned dependency**: an installable package with builders,
   gate, nodes and skills, plus a harness plugin (Claude Code marketplace and
   the Codex equivalent). Updating becomes a deliberate version choice, not a
   canon moving underneath the adopter.
2. **A creation command**: something like `method init` creates the instance
   skeleton (`goal.md`, `world.md`, collections, identity file), only what the
   adopter owns and maintains.
3. **Skills from the canon**: prerequisite, because one cannot distribute what
   each adopter must then rewrite; met in `v0.11.0`, protocols with local
   profiles (`kb/skill.md`; prescription `skills-from-canon` closed on
   2026-12-06, in Git).
4. **A group that grows on its own**: start with one instance and add members
   in its `world.md`, the minimal case already supported by the group site
   (`kb/view-publishing.md`, «Group site»).
5. **Name and language**: [project name](project-name.md); the English
   translation closed on 2026-11-30 (in Git).

The symlink remains the custodian's and `method`'s own development mode; the
versioned package would be the distribution mode from the same source. A Git
fork of `method` as the instance base was rejected
(task skills from the canon, «Origin», closed 2026-12-03, in Git).

## Decision of 2026-11-23

The custodian decides that distribution is a project purpose: `method` must be
distributable with versioning and adoptable by people he does not know on repos
he does not control. The approach begins immediately:

- **`/adottanti` is retired**, with its monthly recurrence and
  `i3/audit-adottanti.md` thread (in Git): it assumed every adopter could be
  read. For home, looking across repos passes to the `nixos` coordinator
  (`coordinatore-di-gruppi` task, closed 2026-11-24, in Git).
- **The channel reverses**: `method` no longer goes to look; adopters write
  issues for signals and PRs for proposals (`kb/method-development.md`,
  «Contributing to the canon»).
- **`tt-sviluppo` is the first outsider**: the custodian removes its write
  access to `method` (done 2026-11-23; only `steledama` remains among
  collaborators). Work sessions on `svezia` and `norvegia` no longer write to
  the canon: they open issues or PRs. The custodian accepts the cost.
- **Versions instead of `main`**: the work group reads a fixed canon version,
  initially a Git tag at the `method` checkout on `svezia` (an act of
  `nixos-lavoro`); the versioned package (Distribution, point 1) comes later.
- **Nothing changes on the home server**: symlink and dogfooding remain the custodian's
  development mode.

## Revision of 2026-12-23

The custodian revises two points of the decision of 2026-11-23, reopened from
the `sdr` session after `sdr` moved to two live checkouts (`sdr` `81f3d56`).
His reason: `method` is still immature and today it is used only by him, in
two domains of his own, home and work; for now practicality and immediacy
come before the elegance of simulated outside adoption. He also set aside the
middle way the `sdr` session proposed, a full checkout on `svezia` with
changes from there through branch and PR.

- **Two live checkouts**: `luna` and `svezia` both commit and push to `main`.
  Before the first act of a session and before every commit, `hostname` and
  `git pull --ff-only`; if the checkouts diverge, the agent stops and tells
  the custodian instead of merging ([CLAUDE.md](../CLAUDE.md), «Remote pull»;
  [world](../world.md)). It is the scheme `sdr` adopted for itself.
- **Versions instead of `main`** is deferred: the `svezia` checkout reads
  `main`, pulled, no longer a tag. Pulling also matters for the adopters beside
  it: a work repository updated against a stale `method` can fail its audit.
- **Write access**: sessions on `svezia` write to the canon directly instead of
  opening issues and PRs. The incoming channel stays for adopters that are
  not the custodian's (`/intake`). Made precise by the custodian on
  2026-12-28: the session that writes is a `method` session, on `luna` or
  `svezia`; a session of an adopter forwards the case to it
  ([contributing to the canon](../kb/method-development.md#contributing-to-the-canon)).

Deferred, not canceled. The old choice had its reasons: changes from work
passed through the incoming channel as a third party's would, and the only
adopter at a tag kept the distribution path in use (`/method` in `tag` mode,
the `method_version` marker, release notes as the list of prescriptions to
adopt). Those parts stay in the canon (`kb/method-development.md`,
«Versions»), until the condition returns: the first adopter outside the
custodian, or a domain that is not his. Then the work group can go back to a
tag, if it is still the closest test available.

Outcome, reported by `nixos-lavoro` to the custodian the same day: the `svezia`
checkout and the work adopters moved from the tag to `main`. One checkout stays
at a tag: the `bi` checkout of the only other real person who uses the method,
on `svezia`. It keeps `tag` mode in use on the field, and it is the case to
watch for the resume condition: an adopter not the custodian's, in a domain he
shares.

Acts outside this repository, left to the custodian and the work sessions:

- ~~moving the `svezia` checkout from the detached tag to `main`~~ (done);
- ~~the push credentials used on `svezia`~~ (done: the custodian gave
  `tt-sviluppo` write access to `method` again, and the trial push passed);
- ~~the work adopters' profiles changed from `tag` to `main` mode through their
  coordinator `nixos-lavoro`~~ (done; the `bi` exception above stays at a tag).

## Revision of 2026-12-31

The custodian removes the exceptions left by the revision of 2026-12-23:

- **No adopter at a tag**: every repository that adopts the canon has a checkout
  and reads `main` directly. `danea-auto`, with its own checkout on `danea2`,
  moved with `4f6a474`; the clone of `method` read by the only other person
  using it moved the same day, and `bi` `814374b1` fast-forwards it at the start
  of that person's sessions, without touching it in any other state.
- **In or out**: a repository adopts the method in full or keeps no link to it.
  `manager` read nodes through a symlink without adopting: it wrote the rules it
  used as its own and removed the link (`b9f6dfb`). `ecomm` entered (`e0924d0`).
- **One owner per repository**: only the owner writes, colleagues read. The
  partial write access to `bi` of its second user is a temporary exception,
  until the task that needs it closes.

The field test of `tag` mode ends with this: no repository exercises it now. The
mode stays in the canon (`/method`, `kb/method-development.md`, «Versions») for
the condition named on 2026-12-23, an adopter outside the custodian.

## `sdr` adoption, 2026-11-29

The custodian has `sdr` (Setup Decision Records) adopt the method: a public
English repo recording workstation decisions, the «why» of which `nixos` is
the «how». Adoption is manual, without a tool: a `method init` written then
would generate forked skills that streamlining and skills from the canon
(closed 2026-12-03, in Git) were about to change. `sdr` is a
field test; its steps and friction become empirical specification here.

Setup forwarded through the session channel to `sdr` and `nixos` sessions:

- In `sdr`, from its own session: README Method section (`kb/readme.md`),
  `method/` symlink, `goal.md`, `world.md`, `CLAUDE.md`; collections only when
  needed.
- No skill forks, or at most `/commit`: `sdr` awaits the parameterized canon
  and meanwhile runs the cycle manually.
- `decisions/` records are `sdr` KB nodes, as agreed by the custodian; exact
  form (index, node structure, relation to `kb/node.md`) is decided by the `sdr`
  session with the custodian.
- `nixos` declares `sdr` in its `world.md` and adds it to the home group, with
  the relationship: `sdr` prescribes, configurations follow and declare
  divergences.

The language is not forced: `sdr` stays English and at that time coexisted with
an Italian canon. As the first public English adopter, the custodian considered
it a reason to bring forward the English translation, closed on 2026-11-30
(in Git).

### Outcome and evidence

Minimal adoption on 2026-11-29 (`sdr` `cb3c091`): README «Method», `method/`
symlink, `goal.md`, `world.md`, Method section in `CLAUDE.md`; no `AGENTS.md`,
collections, skills or marker. Notes reported by the `sdr` session through the session channel at
the custodian's request. `nixos` declared `sdr` as source and home-group member
(`nixos` `64316c8`).

Record form decided in `sdr` with the custodian:

- Hybrid superseding: refinement in place with history in Git; new record only
  when the choice changes.
- Frontmatter with only `status: proposed|accepted|superseded` instead of
  `stato`.
- Inline links kept for GitHub readers as a declared deviation, plus the
  `Connections:` footer.
- Catalog in the README «Records» list.

Skeleton copied by hand — what `method init` would need to generate: symlink,
Method-section sentence, Goal register discipline and «Signals / Measurement
gap» pattern, opening of `world.md`'s «Membrane surfaces», and in `CLAUDE.md`
bootstrap, tools in `method/../o3/` and the session-channel rule. All translated by hand: for
an English adopter `init` must have texts in its language. `CLAUDE.md` already
had its own rules: `init` adds a section, it does not generate the file.

Friction observed at the time:

1. **`kb_tools` tied to Italian** (blocking): it recognized only `stato:`, its
   values and `Connessioni:`, hard-coded; `kb_tools.toml` did not rename them,
   so an English adopter could not pass audit. Addressed with translation
   (English translation, closed on 2026-11-30, in Git).
2. **`status` instead of `stato`** (blocking): `kb/node.md` allowed domain
   facets _in addition to_ `stato`, not instead. ADR lifecycle and node
   maturity are different axes; accept or reject that substitution.
3. **Symlink in a public repo**: on GitHub `method/` is dangling and the hub
   link fails for readers; `sdr` adds a link to `github.com/steledama/method`.
   `kb/readme.md` assumed the neighboring checkout.
4. **Catalog in README**: for a small public KB the catalog is the reader's
   path, against `kb/readme.md` (README should not become the catalog) and the
   canonical catalog in `kb/`.
5. **Required marker**: `o3/adopter-entry.md` asked for
   `i3/allineamento-metodo.md`, against «collections only when needed».
6. **Empty signals**: without `i3/`, every `goal.md` objective is a
   «measurement gap»; `init` should propose this as an explicit default.
7. **`AGENTS.md`**: `kb/project-structure.md` lists it; the setup did not say
   whether `init` needs a minimal one.
8. **English for «custode»**: `sdr` uses «custodian»; the translation glossary
   needed to fix it.

Custodian decisions that day:

- **Symlink** (friction 3): exception for the custodian's development repos on
  this host, not the adoption form. Like work repos, every adopter references a
  published canon version with a repo link; the symlink is added for dogfooding
  (`kb/readme.md`, «Method section in adopters»).
- **Catalog** (4): no exception. The catalog lives in its stage register and
  README points to it; `sdr` must create it in English.
- **Marker** (5): mandatory even in minimal adoption, with English name
  `i3/method-alignment.md`. At the time tools read both names; existing markers
  were to be renamed with translation (`o3/adopter-entry.md`).
- **Keys and lifecycle** (1 and 2): `kb_tools` reads maturity field, values and
  connection label from profile; an ADR lifecycle such as `status` can replace
  `stato` when fulfilling its role (`kb/node.md`). The home-repo prescription
  is `o3/published-canon-in-readme.md` (closed on 2026-11-29, in Git). Inline links in `sdr` records
  remained open, a declared deviation still flagged by audit.

Adoption in `sdr` (`925fb8b`, `9ffbf42`, `568efc3`): clean audit except inline
links, marker `i3/method-alignment.md`. The `sdr` session reports that the first
placement, the whole KB in `decisions/`, caused the friction; rereading the
repo by function across six stages removed it. This led to `kb/adoption.md`.
For an existing repo, `method init` starts from a «today → stage → why» map,
decided with the custodian.

Inline links, decided by the custodian that day: not a deviation to declare in
the profile but a new general rule. Inline is allowed consciously, and each
target also appears in the still-mandatory footer (`kb/connection.md`,
`kb/node.md`); `kb_tools` checks inline links outside the footer instead of
the old `LINK-INLINE-CORPO`.

Language friction closed that day: plan parser, development Goal and marker
adoption entry accept English (`Cycle`, `Development goal`, `adopted`). At that
point the following remained open:

- The build requires `i1/perceptions.md` and `o2/tasks.md` even when empty,
  against «collections only when needed»: making them optional affects
  navigation and collection pages, not just the check.
- Maturity by node type, when `sdr` has a node that is not a record.

## Dependencies

The direction was decided 2026-11-24: method keeps its own entry point and
group site instead of running on an existing runtime; since 2026-12-05 the
dialogue with the sessions goes through the current tool of the session
channel, a declared exception ([group communication](../kb/group-communication.md), «Current tool»); publishing and installation remain
in this task. The dependency on [project name](project-name.md) holds for the versioned
package only: a package published under a provisional name would make the
rename reach registries and strangers (custodian, 2026-12-03). View publishing
was decided on 2026-12-22 without it (`kb/view-publishing.md`). The English translation closed on
2026-11-30 (in Git).

On 2026-11-14 the custodian set the group coordinator's direction: one site per
artifact group, not per repo. For view publishing this is a partial answer,
valid while there is one custodian; adoption by strangers remains here.

## Completion criterion

Distribution became a purpose on 2026-11-23. The task closes when the three
surfaces are divided into executable work: observation in the
incoming channel (`/intake`, closed as a task on 2026-12-24), view publishing
decided on 2026-12-22 (`kb/view-publishing.md`); the versioned package
remains, after the project name.

Connections:

- [view-publishing](../kb/view-publishing.md)
- [method-observatory](../kb/method-observatory.md)
