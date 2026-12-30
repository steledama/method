---
status: draft
---

# View publishing

How derived views reach a reader: the build that produces them, the service
that exposes them on the private networks, publishing from a clean commit and
the site that gathers the views of a group. The discipline a view answers to —
derived, verified, no older than its sources — lives in `view`. This node keeps
the contract and its reasons; commands, options and formats are in the
docstrings of the tools in `o3/view/`.

## The build

The output is HTML with relative paths, openable with a double click: no
deploy, no service, no `fetch` of local files, which browsers block under
`file://`. Whoever lacks the toolchain consults the published view.

The builders are canon and live in `method`. The adopter launches them from the
canon's checkout, `python3 method/../o3/view/build.py --root .`, and keeps in
its own `o3/view/` only `project.py`, the domain modules and the tests: a copy
of the builders drifts from the canon without anyone seeing it. The path is the
same in every repository and `build.py` is the only entry point, so neither
humans nor agents have to discover how a project builds its views. It is Python
because it must run on Windows hosts too; it depends only on Pandoc and
Prettier.

Three properties hold whatever the build renders:

- **a failure leaves no half-built view**: it writes into a temporary folder
  and replaces `view/` only on success;
- **it is deterministic**: two consecutive builds give the same output, so
  regenerating is a mechanical gesture and not a decision;
- **`--check` verifies without writing**: contracts between the sources and
  watertight compartment, for the commit gate.

Views are uniform across projects. A repository declares what sets it apart in
`o3/view/project.py`: code, language, stage descriptions, deck, exclusions. The
home is pure navigation: the registers in summary, the six stages, the deck and
the domain pages the repository names. It also shows two things that wait for
the custodian's eye: the proposals, that is the `o2/` tasks with the `decide:`
field, and `autonomy.md`. A scope of autonomy that no surface makes assessable
opens the gulf of evaluation the artifact should close (`action-cycle`).

## Service on the private networks

`python3 o3/view/serve.py` serves the preview to the other devices of the
private networks, with the same command in every repository. It serves only its
folder and does not touch the firewall: the port is allowed for the private
networks only, never for the public network.

A permanent service is legitimate under these conditions:

- **real consumers**: people on the private networks who consult the project
  without the checkout. Without them the service is not created;
- **every rendering declares its version**, as «Publishing» says. Any host may
  then serve a view, and two renderings at different versions coexist without
  deceiving: the reader sees which one is behind;
- **publishing from a clean commit**, with no copy maintained by hand;
- **user service**, manageable by an agent without privileges and available
  after a reboot without an interactive session;
- **declared exposure**: the adopter records what enters the perimeter and who
  sees it where it keeps its own constraints on data, and authenticates the
  service when «Authentication» requires it.

**Whether to serve at all** is the host's choice, declared in the host's
configuration together with ports, service and publishing trigger. The
repository declares nothing: a versioned switch would make every clone inherit
someone else's choice, and a host name means nothing to whoever clones. What a
host serves is read from the view itself, through its provenance and `/_status`
(decided by the custodian on 2026-12-22).

### Authentication

The private networks protect from outside, not from the devices already
inside: a child's PC, a guest on the Wi-Fi, every peer of the VPN. A site that
serves more than one member, or views with sensitive data such as health or
finances, is therefore **authenticated on the private networks too**, with a
password and TLS. A single repository served by hand for a preview may stay
open, its exposure declared.

`serve.py` covers it with the standard library, and three of its choices are
part of the contract:

- the password is read from a file and never enters argv, where `ps` and the
  service manager would show it;
- `/_status` is protected too: an exemption for loopback would open it to
  everyone behind a reverse proxy;
- a password on a non-loopback address without TLS is refused at start, because
  it would cross the LAN in clear. With a reverse proxy that terminates TLS,
  `serve.py` listens on loopback.

There is one password per site: access by person or by member is not a need
declared today. Its file and the certificate are matters of the host. The home
has no credentials for a member served elsewhere: a remote member behind a
password reads as not reached.

## Publishing

`build.py --publish DIR` publishes into a folder of the host, outside the
checkout, and `serve.py --publish-root DIR` serves it. The contract does not
depend on the host's system:

- **clean sources**: the view derives from a commit, exported without local
  changes or untracked files. Builders that come from the canon are exported
  the same way, from the current commit of its checkout;
- **last good view**: only a successful build is published, with an atomic
  swap. An error leaves the previous version served, and the error can be read
  in `/_status`. Without any valid version the server does not start;
- **provenance**: the home exposes the commit it was built from and, when the
  builders come from the canon, the canon's commit too. The version is that
  pair together with the assigned accent: a change in any of them republishes
  the view;
- **recovery**: the trigger that follows an update can miss a change, so a
  periodic check flanks it. It costs almost nothing when the commit is already
  served, and it also recovers a transient error;
- **the swap reloads the views, not the server**: the process keeps the code it
  loaded at startup. The host restarts it when the code of `o3/view/` changes,
  its own or the canon's, and a periodic trigger relaunches it if it is not
  running. The supervisor's restart-on-failure is not enough: on `danea2` an
  exit for changed builders left the views stopped from 13 to 16 November 2026;
- **verification distinct from freshness**: an audit checks separately the
  build, the served revision against the remote reference and the reachability
  of the port. Equal hashes do not prove a correct rendering, and an
  unreachable port is «not verified», not fresh by presumption.

## Group site

A group is an instance of the method plus the repositories it coordinates. It
is consulted from a single site, on the coordinator's host, and not from one
port per repository: a member does not also keep a port of its own.

The instance is one of the repositories of the group, elected to coordinate it,
because a repository that only keeps the list of members costs more than it
gives. If it writes on the members, its visibility must not be more open than
theirs. An instance without members serves itself alone: it is the minimal case
from which the group grows. The canon's repository can be a member like any
other, and membership does not make it an adopter.

The instance declares the members in the `## Members` section of its
`world.md`, and only what the site cannot deduce: the name of the site, its
introduction, the URL of a repository, the address of a view served by another
host, a member outside the method. The format is in `o3/view/group.py`. What a
member does is said by its own README: the incipit, the first paragraph of
prose under the H1 or the block between `<!-- incipit -->` and
`<!-- /incipit -->`, becomes the text of its tile.

The site rebuilds nothing. Every member publishes its own view with the
contract of «Publishing», and `serve.py --group BASE --instance NAME` routes:

- `/` is the home of the group, composed at every request from what the members
  published. Every tile shows the version actually served, and a requested
  commit not yet served or a failed publication. A member without a valid
  version stays in the list, declared unpublished: the home must show a member
  behind, not a member declared fine;
- `/<repo>/` is the published view of that repository and `/<repo>/_status` its
  state. The watertight compartment lets it live under a prefix without a
  rebuild.

The group server depends only on the publication of the instance. If it waits
for the publishers of all the members, and each of them restarts it when it
ends, the service manager stops it for too many starts (`svezia`, 2026-11-23).

The site does not hold the dialogue with the agents, which goes through the
current tool of the [session channel](group-communication.md), «Current tool».
If a future tool does not reach the browser, the absence of a chat on the site
is reconsidered.

### Accent of the group

The coordinator assigns the colors, with the rule in
[group communication](group-communication.md), «Accent of the group». On the
views it passes each member's accent with `--accent`. `ACCENT` in the member's
`project.py` is only the fallback, for the preview and for a view built where
the coordinator's configuration does not reach; without either the view is
grey, like the members outside the method.

The definition of group and coordinator lives here, in a node about views,
although other group rules live in `group-communication`. It moves there at the
first case of a group rule not applied because it was read as a rule about
views; moving it earlier would change a path adopters cite.

Connections:

- [view](view.md)
- [action-cycle](action-cycle.md)
- [group-communication](group-communication.md)
- [presentation](presentation.md)
- [constraint](constraint.md)
- [project-structure](project-structure.md)
- [method-development](method-development.md)
