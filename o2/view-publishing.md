---
summary: "How an adopter the custodian does not know publishes its views, or chooses not to: whether it serves is declared readably by the checkout, not by a host list in the versioned repo, and the single-host rule is kept or dropped on evidence. Split from beyond a single custodian on 2026-12-03 so it does not wait for the project name."
cycle: dev
---

# View publishing

## Origin

Split on 2026-12-03 from [beyond a single custodian](beyond-single-custodian.md),
whose completion criterion asked for view publishing and the versioned package
to become executable work. The custodian chose to separate it so that it does
not wait for the [project name](project-name.md): only the package needs the
name. The abandoned design («Publishing decided by the repo»: one port, a
router, a versioned list of allowed checkouts) remains in that task's Git
history with its point-by-point evaluation.

## The question

`kb/view-publishing.md` («Service on the private networks», «Publishing»)
assumes one custodian who configures the hosts: the host decides who serves
what, and a permanent service lives on «a single privileged host per project».
For an adopter the custodian does not know, with its own hosts, the canon must
say how publishing is chosen and declared without naming hosts it cannot know.

## Findings already gathered (2026-11-13)

- Publishing is the checkout owner's choice: work lean on text alone, or serve
  the view, convenient for humans but with build and serving costs.
- A versioned host list in the repo does not scale: cloners have their own
  hosts, and listed names mean nothing to them. A checkout-local switch
  remains, but it was unversioned: it needs a readable form, for example
  declared by the rendering itself.
- Host exclusivity exists to prevent renderings at different versions. Each
  rendering already starts from a clean commit and declares the commit served
  (`kb/view-publishing.md`, «Publishing», provenance): whether the single-host
  rule is still needed is decided here, not in advance. Until then the canon
  stays as it is.

## Steps

1. Reread `kb/view-publishing.md` and the home and work hosts' services
   (`nixos`, `nixos-lavoro` through its coordinator) as the map of what
   publishing does today; read-only.
2. Decide the readable form of the checkout-local switch: who reads it (the
   host's trigger, the group site, an adopter's agent) and where it is
   declared.
3. Decide the single-host rule on the provenance evidence: keep, relax to
   «renderings declare their commit», or drop.
4. Write the canon change in `kb/view-publishing.md`; if it changes an
   interface adopters use, it goes out with a minor version and a prescription
   (`kb/method-development.md`, «Versions»).

## Feedback

An adopter that is not the custodian can serve its views, or decide not to,
following the canon alone, without a host name of the custodian's in its
versioned files; a home adopter's service keeps working unchanged.

## Constraints

- Nothing changes in the custodian's development mode on the home server before step 4
  is decided.
- Dialogue with the sessions is not on the site: it goes through the current tool of the session
  channel ([group communication](../kb/group-communication.md), «Current tool»); this task decides views
  only.
- Hosts, ports and triggers remain matters of the host, not of the canon.

## Open question: where the group is defined

The definition of group and coordinator lives in «Group site» of
`kb/view-publishing.md`, while the group-wide rules have started to leave the
node: «Accent of the group» moved to `kb/group-communication.md` on issue #5
(`39cfd8e`, 2026-12-13), after a coordinator applied it to the views only. The
definition stays where it is until a miss shows its placement misleads, as the
accent did: no such case is known, and moving it would change a path adopters
cite. Refuted, and the definition moves to `group-communication` or a group
node, at the first case of a rule about the group not applied because it was
read as a rule about views.

Connections:

- [view-publishing](../kb/view-publishing.md)
- [beyond a single custodian](beyond-single-custodian.md)
- [group communication](../kb/group-communication.md)
