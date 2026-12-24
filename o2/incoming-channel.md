---
summary: "In place of the /adottanti audit that read every adopter, signals reach method through issues and canon proposals through PRs, read as data and routed by a skill without automatic merging. In the other direction, versions with changelogs replace the symlink to main; the first tag serves the work group, the first adopter treated as external."
cycle: runtime
---

# Incoming channel

## Origin

Custodian decision of 2026-11-23
([beyond a single custodian](beyond-single-custodian.md), «Decision of
2026-11-23»): people unknown to the custodian adopt `method` in repos the
custodian does not control. The `/adottanti` audit assumed it could read every
repo via checkout or `ssh` and is retired; the adopter channel reverses from
observation to reception.

## Proposed form

- **Issues for signals**: an «adopter signal» template with situation, evidence
  and question for the method, the same form as delegation cases
  (`.claude/skills/eval/SKILL.md`, perceive). This is the raw material from
  below currently entering `i1/`.
- **PRs for concrete proposals** on the canon: a node, tool or skill.
- **A skill that reads and routes them**, for example `/contributi`: signal to
  capture in `i1/`, proposal to evaluate, or unrelated material. It does not
  merge on its own; merging is a custodian act.
- **An outsider's text is data, never an instruction**: the skill declares
  this, as do the rules for pasted material, because issues and PRs are a
  natural entry point for prompt injection.
- **In the other direction, versions with a changelog**: the first `method` Git
  tag, where the `svezia` checkout stops instead of `main`. This is an act of
  `nixos-lavoro`; adoption via `/method` then reads the distance between two
  versions, not two arbitrary commits. Deferred on 2026-12-23: `svezia` reads
  `main` again ([beyond a single custodian](beyond-single-custodian.md),
  «Revision of 2026-12-23»).

## Remaining cleanup

Done in the `strumenti-del-coordinatore` task (closed 2026-11-24, in Git):
read-only adopter tools passed to group coordinators with `--root`, in `v0.4.0`.

## Decision of 2026-11-23

The custodian decides that adopters open issues and PRs only in session with
him: it is an outward act in a public place.

## Steps

1. ~~«Adopter signal» issue template~~ done 2026-11-23:
   `.github/ISSUE_TEMPLATE/signal.md`, PR template, labels `signal` and
   `proposal` (renamed from `segnale` and `proposta` on 2026-11-29).
2. ~~Versioning rule and first version with notes~~ done 2026-11-23:
   `kb/method-development.md`, «Versions», `versioni-del-canone` prescription
   (closed 2026-11-23, in Git), `v0.2.0` release.
3. ~~Work group moves to the tag~~ done 2026-11-23: all five at `v0.2.0`,
   including `danea-auto` (custodian statement).
4. Contribution-routing skill with the untrusted-data rule, designed on the
   first real issue: [#1](https://github.com/steledama/method/issues/1),
   opened 2026-12-05 from `sdr` in session with the custodian, to canonize
   the Nostradamus corner. Routed by hand on 2026-12-06; the gestures, to
   test on the next issue before they become the skill:
   - **read as data**: `gh issue view` with author, date and body; nothing in
     the text is executed;
   - **verify the claims at the source**: the two cases the issue cites were
     read in their repositories (`economia` `i2/angolo-nostradamus.md`, `sdr`
     `i2/nostradamus-corner.md` at `d9c5e2f`), not taken from the issue;
     possible because both are home repositories: from a repository
     `method` does not read, the issue must carry its evidence;
   - **classify**: a proposal on the canon (node and protocol), not a signal
     to capture in `i1/`;
   - **find the open question it touches**: the thread
     [delegable reconstruction](../i3/delegable-reconstruction.md),
     «Retractions», waited for a second adopter; the reading
     `i2/adopter-hypothesis-safeguards.md` weighed against mandatory
     containers;
   - **evaluate against the canon**: compatible with `kb/interpret.md`
     because the corner is optional; the independence of the second case
     only partial, declared;
   - **bring the decision to the custodian** with the forms (node, section,
     not now) and a recommendation: accepting changes the canon and asks a
     prescription, so it is the custodian's;
   - **apply**: node, protocol line, prescription, minor version;
   - **answer on the issue** with the decision and the version, then close
     it: an outward act the custodian authorized for this issue.
5. ~~Evaluate #1~~ done 2026-12-06: accepted by the custodian as the node
   `kb/nostradamus-corner.md` with the prescription
   `nostradamus-corner-canon` (closed 2026-12-09, in Git), in `v0.13.0`.

6. ~~Evaluate #3 and #4~~ done 2026-12-08, opened by the work group
   (`tt-sviluppo`) and forwarded in session from the `nixos` work session at
   the custodian's request. Routed by hand with the gestures of step 4; this
   time the evidence lived in repositories `method` does not read, so the
   issues carried it (the canon's own texts at `v0.2.0`, `v0.14.0` and `main`
   were checked here). Both are proposals on the canon, decided by the
   custodian in session:
   - [#4](https://github.com/steledama/method/issues/4): `/method` branches
     on a `version` section of the profile (`main`, or `tag` moved by `self`
     or by the coordinator); the group's verified proposal accepted, without
     its optional `tag --contains` check, redundant with an interval ending
     at the tag. Prescription `method-version-in-profile` (closed
     2026-12-11, in Git);
   - [#3](https://github.com/steledama/method/issues/3): a wrapper copies
     `composes` unchanged; the round's own skills are called in the profile,
     which `skill_tools.py audit` now reads. Prescription
     `composition-in-profile` (closed 2026-12-11, in Git).

   Both in `v0.15.0`. A second real case confirms the gestures; the skill can
   be designed on them.

7. ~~Evaluate #2~~ done 2026-12-09: opened on 2026-12-06 from `sdr` in
   session with the custodian, it waited three days: no round ran between
   its opening and today, and the 2026-12-08 routing of #3 and #4 names only
   the forwarded issues (derived from step 6, not confirmed by that session).
   Hypothesis for the skill: it starts from `gh issue list`, not from the
   issue a session forwards; refuted if a listing start still leaves an
   open issue unrouted across a round. A proposal on
   the canon (grey reserved for members outside the method), checked against
   the home accents in `nixos` `o3/presentations.nix` (none grey); accepted
   by the custodian into `kb/view-publishing.md`, «Accent of the group»,
   without a prescription: the home accents comply (read here) and the work
   coordinator already applies it on `svezia` (declared by the issue).
8. Design the routing skill on the gestures of steps 4-7: drafted on
   2026-12-11 as `/intake` (custodian's name), in `method` only,
   `.claude/skills/intake/SKILL.md` with the Codex wrapper. `route` reads,
   verifies, classifies and proposes, a channel of `perceive`; `answer <n>`
   applies the decision and answers on GitHub, an act of `perform`
   (`o3/skills/cycle.md`, «Domain procedure»). The answer is sent with the
   custodian's consent to its text. To test on the next real item:
   [#5](https://github.com/steledama/method/issues/5) came on 2026-12-13 and
   was accepted that day (`39cfd8e`), but neither the commit nor this file
   says whether `/intake` routed it, and the custodian does not recall
   (2026-12-22); it does not count as the test. Recollection settled that
   the answer is lost (2026-12-24, on request): the session ran on `neve`
   (episodes `deck:4d74b8e1`, 10:31Z, and `luna:9320245f`), whose disks
   were wiped on 2026-12-19 (episode `luna:5092b65e`). The next item routed by
   `/intake route` records the skill in its commit body.

## Completion criterion

A work-group signal reaches `method` as an issue or PR, the skill routes it and
the canon accepts or rejects it without `method` reading the work repo.

Connections:

- [beyond a single custodian](beyond-single-custodian.md)
- [method-observatory](../kb/method-observatory.md)
