---
summary: "How an adopter the custodian does not know publishes its views, or chooses not to: whether it serves is declared readably by the checkout, not by a host list in the versioned repo, and the single-host rule is kept or dropped on evidence. Split from beyond a single custodian on 2026-12-03 so it does not wait for the project name."
cycle: dev
decide: "Does whether to serve stay the host's declared choice with no switch in the repo, and does the single-host rule relax to «renderings declare their commit»?"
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

## Map of today's publishing (2026-12-22)

Read only, on `luna`, in `method` and `nixos`. The work hosts were not read:
they are territory, and `nixos-lavoro` was not asked.

- **Who decides what is served**: the host's configuration, versioned in the
  host's repository, not in the member. In `nixos`, `o3/presentations.nix`
  lists the published repositories (`published`), the group sites by host and
  port (`groups`, today `luna` → `nixos` on 8002), the accents and the
  authentication. `o3/modules/home/presentations.nix` turns them into user
  units: a publisher per repository (`build.py --publish`, triggered by a
  change of `HEAD` and by a 5-minute timer, never a fetch) and one group
  server. No member repository names a host or says whether it is published.
- **What the rendering declares**: the publishing state next to the output
  (`status.json`: commit served, date, outcome, commit requested) and, on the
  home, the commit, the canon commit, the toolchain and the accent
  (`o3/view/publish.py`). Measured: `luna` serves `method` at `c3d0816`,
  published on 2026-12-22 at 09:26, the latest commit at the time.
- **Stale keys in the node**: `kb/view-publishing.md`, «Group site», still
  named the Italian fields (`Titolo:`, `indirizzo`, `fuori metodo`, …) and
  `gruppo.py`, while the code reads `Title:`, `address`, `outside method` and
  `group.py`. Corrected on 2026-12-22.

## Proposal (agent, 2026-12-22)

**Step 2, the switch.** The «checkout-local switch» of the 2026-11-13
findings is not needed. The home setup already shows the form: whether to
serve is an act of the host, declared in the host's own configuration in
whatever form it has, and the view declares what it serves through its
provenance and `/_status`. A repository the custodian does not know declares
nothing: whoever clones it decides on their own host. Alternative: a field
in `project.py` (`PUBLISH`), versioned and naming no host, but every clone
would inherit someone else's choice, which is the defect of the host list.
Recommended: no switch, with the rule written in the canon.

**Step 3, the single-host rule.** It exists so that renderings at different
versions do not circulate. Provenance now makes them detectable: every
rendering states its commit, and the group home highlights a member behind.
Across custodians the rule cannot be checked anyway, because no one sees
another custodian's hosts. Options:

- **keep**: one privileged host per project, as today;
- **relax**, recommended: any host may serve a rendering, provided it
  declares its commit and its canon commit. Within a group the site stays one,
  on the coordinator's host. A second rendering is a reader's choice, not a
  silent copy;
- **drop**: no rule, provenance only. It also loses the single site per group,
  which the coordinator needs.

The 2026-11-13 case (a second view on `svezia` lagging behind `deck`, cancelled
by the custodian) fits the relaxed rule: the second view would have been
allowed only with its commit visible, and the custodian could still decline
it.

Neither change touches an interface adopters run: no prescription, the node
changes in `main` and reaches tagged adopters with the next version.

## Steps

1. ~~Reread the node and the hosts' services~~ done 2026-12-22 for the home
   host, «Map of today's publishing» above; the work hosts were not read.
2. The custodian decides (`decide:`, proposal above): the readable form of the checkout-local switch: who reads it (the
   host's trigger, the group site, an adopter's agent) and where it is
   declared.
3. The custodian decides the single-host rule on the provenance evidence: keep, relax to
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
