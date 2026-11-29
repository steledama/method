---
status: draft
cycle: runtime
---

# KB center of gravity: where four adopters' content sits

A cross-repo interpretation rereads the `kb/` catalogs of four adopters —
`economia`, `nixos`, `bi`, `salute` — to ask what is invisible inside a single
node: **what** a KB's content is about and **where** it sits in the action
cycle. It arises from the tension «is the KB a system image _or_ a World
representation?», misplaced in the verb: system image is the **function** — the
channel between agents that do not speak to each other, and the entire artifact
of which the KB is the formalized core (see [system-image](../kb/system-image.md));
World representation is the **content** (what it denotes). They do not compete.
This interpretation looks at content and finds it heterogeneous: it tiles the
cycle's poles and each repo has a different **center of gravity**.

It is **i2-runtime**, not i2-dev: its World is the four adopters, not method
nodes. It is the first concrete instance of the cross-repo observatory that a
cold rereading of the dev/runtime axis recognized as method's actual runtime
i2/o2 (see [action-cycle-matrix](../kb/action-cycle-matrix.md), runtime cells
and seams and asymmetries). It remains `draft`: classification uses catalogs
plus a verified sample per repo, not every node. Full verification belongs to
each artifact's first slide (see [action-cycle-matrix](../kb/action-cycle-matrix.md),
filling protocol).

> **THE RISK IS COMPLICITY WITH OURSELVES.** A typology seeking its own
> categories always finds them. It holds only if each center receives an honest
> verdict and «forced» or «the category is insufficient» is a _welcome_ outcome,
> not smoothed away. The action repertoire and sources as nodes stay explicit.

## Classification scale

Each node is classified by **where its content sits on the cycle**, not how it
is written:

- **G — Goal / ought** (upper pole): concepts, values, objectives; where I want
  to go. See [goal](../kb/goal.md).
- **M — runtime World / is** (lower pole): the domain reality on which the
  artifact acts. See [world](../kb/world.md).
- **A — Machine / development World** (the seam in between): how the artifact
  itself is made, the development cycle's World (see
  [development-meta-cycle](../kb/development-meta-cycle.md)).
- **N — Machine norm**: how the artifact must be built or maintained —
  invariants, conventions and engineering principles. Distinct from G (domain
  purpose and values) and A (machine description).
- **O — Act / repertoire** (o3 content, toward the membrane): how to act —
  procedures and practices prescribing acts on runtime World.
- **S — Source / authority**: teachers and sources promoted to nodes. Not a
  cycle pole: a **structural anomaly**, since sources canonically live in
  `sources.md`/`world`, not as nodes. Kept because it _emerges_ from the data.

G/M/A/N are the four primary regions. O is a lateral act form and S a structural
anomaly: honest signals, not failures to absorb.

## Verdict by repo

**economia — M center (runtime World / is).**

- M (overwhelming majority): `carla-tacchi`, `francesco-vannoni`,
  `conto-condiviso`, `deposito-personale`, `successione-pompa-renato`,
  `prima-casa`, `automobile`, `cronologia-decessi`, `nucleo-familiare`, real
  estate agencies.
- A (sliver): `ocr`, `struttura-json`, `trascrizione-audio`, `setup-client`,
  `strumenti-google-workspace`.
- G (one node): `obiettivi`, a strategic reference against which every decision
  is read. Explicit single Goal pole.
- _Honest line:_ a World model filtered through goals, almost pure. No forcing.

**nixos — A+O center (machine and act), with some M.**

- A: `server-role` (NixOS pattern, single source of truth),
  `configuration-patterns`, `service-management`, `nix-flakes`, `home-manager`.
- O: `server-reboot`, `disaster-recovery`, `update-workflow`,
  `post-installation`, `nixos-rebuild` — repertoire of acts on hosts.
- M: `network-architecture` (five real hosts, two networks, IPs),
  `hardware-inventory`, `ssh-matrix`, `wireguard-*`.
- G: absent, legitimately: the goal is codifiable (lean + reliable), not a
  values KB.
- _Honest line:_ Norman's **original system image**, the self-documenting
  artifact. World is present but in the minority.

**bi — A↔M center (full artifact–World span).**

- A: `scripts-fornitori`, `scripts-utility`, `architettura-database`,
  `ciclo-vita-prodotto` (no script directly updates the meta-table),
  `matching-engine`, `baserow-api`.
- M: real suppliers (`axro`, `biuromax`, `dtk`, `imcopex`, `orikon`,
  `sovamax`), `fornitori-backorder`, `danea`, `sites`, `clienti`.
- G: `obiettivi-strategici`, a full single Goal pole (diversification, efficiency).
- _Honest line:_ World↔machine continuity. The widest center of the four, and
  the one that works.

**salute — G+S center (ought and authority), with thin M and O.**

- G (majority): `sofferenza`, `attaccamento`, `vacuita`, `non-se`,
  `impermanenza`, `liberazione`, `equanimita`, `corpo-mente`.
- S (whole layer): `de-mello`, `goenka`, `mahasi`, `thich-nhat-hanh`, `pirsig`,
  `fromm`, `hillman`, `popper`, `donald-norman`.
- O: postures — `saluto-al-sole` (asana sequence, repertoire of acts on the
  body), `cobra`, `ujjayi`, `kapalabhati`.
- M (sliver): `storia-clinica`, `sindrome-vasovagale` (a complete node
  explaining a bodily alert), `sistema-nervoso-autonomo`, `respiro`.
- _Honest line:_ all ought, abundant authorities, bodily is at the margin. This
  is the failure, and the most instructive case precisely because least
  successful.

## Unsparing reading

**The four centers tile the cycle.** economia sits low (World/is), nixos in the
middle (machine/act), bi spans low↔middle, salute sits high (Goal/ought). This
is not aesthetic symmetry: four different centers on the same cycle. The
typology describes a repo's **position**, not the repo itself. This result
supports the rest.

**salute contradicts its own `principi-salute`.** Its principles node says it
does not aim at a spiritual encyclopedia, calls for theory tested in practice,
and treats body and mind as one field. The catalog says the opposite: it _is_
an encyclopedia weighted toward theory, with body at the margin. The gap
between declared methodological ought and actual center is visible only by
placing principle beside catalog, not from inside individual nodes.

**The aneurysm: the sharpest test.** It is not wholly absent — a line in
`storia-clinica` records an October 2025 confirmation of an ascending aortic
aneurysm of 46 mm. But no `aneurisma` node explains what it is, means or what
to do, while `sindrome-vasovagale`, a less acute and long-standing alert, has a
complete node. In cycle terms, the World signal was **captured (i1)** but never
**interpreted (i2)** into a node on which the cycle can act. The old familiar
alert is modeled, not the new acute one. This is a literal evaluation gulf: an
all-ought KB does not interpret the new bodily is.

**Gulf mechanics.** A cycle calculates a gap only with both poles: an is (World
response) and an ought (Goal). salute has almost only the upper pole; without
the lower term there is no comparison, no gulf and thus no generated action.
This is why enriching the KB with self-analysis (the real body and emotions as
they _are_) is a structural necessity, not merely honesty: without the World
pole the evaluation arm has nothing to act on.

**bi: full span, blocked runtime action arm.** The broad center is artifact
health, but the machine builds scripts (acts on development World) and almost
never on data (runtime World). The AI agent's downward move onto World is
missing: weak runtime output in the matrix, an arrested autonomy gradient.

**Sources as nodes (S) are a second symptom.** Only salute promotes teachers
to nodes; in the other three, sources live in `sources.md`/`world`. This fits
the conflict with `principi-salute`, which treats sources as maps rather than
replacements for direct knowledge: a KB collecting who said it instead of what
is true for me.

## Verdict on the 2026-06-20 snapshot: typology held, with two tensions

- The then-tested **G / M / A** triad covered all four repos without forcing:
  each center fell cleanly.
- **Tension 1 — «Machine» splits.** Artifact structure (A: `server-role`,
  `architettura-database`) versus act repertoire (O: `server-reboot`,
  `saluto-al-sole`): the former describes development World, the latter
  prescribes an act on runtime World (o3 content). The next test showed that
  «how» is not one region: A describes the machine, N prescribes its form, O
  prescribes the act.
- **Tension 2 — sources (S)** are not a pole: they are misplaced sources. The
  typology flags them as an anomaly instead of inventing a home: a welcome
  outcome.

Zero «forced» in the matrix sense: no center required bending reality to
theory. But the anti-complicity caveat remains: we shaped the four repos using
the method. The real external test is a repo built _without_ the method: would
its center still fall cleanly? Until tested, the result is encouraging, not
conclusive.

**2026-08-12 external-test update.** `crm` entering as fifth adopter does
**not** supply it: it was founded with the method, structure before code and
zero declared adaptations — the most shaped of the five, worsening the caveat.
The candidate is `danea-auto` (grown without the canon, evaluated at sixth
entry), with the limit that its recent articulation comes from the same hand
that keeps the canon: condition, pre-adoption specimen and result limit are in
[foundational node maturation](../i3/foundational-node-maturation.md). This
synthesis's count of four remains the 2026-06-20 snapshot, not a number to
update.

**The test was executed the same day, exercising the failure condition above.**
The outcome is in the thread; here what affects _this_ synthesis matters. The
specimen's center (machine↔is) falls where typology predicts, so the June
verdict substantially holds. But the two tensions become **three**: there is
**machine-normative content** — engineering norms with reasons for rejected
alternatives — which ought cannot host because ought here is the Goal pole
(values, objectives). And «zero forced» must be **qualified**: it applied to
four catalogs, not external material, where one forced case appeared and **4 of
11 units** fell on two faces rather than cleanly. Both quantities were
**manually measured** on the declared classification of snapshot `fb83c0d`, not
estimated or derived from third-party statements.

The third tension does not come from the specimen: `kb/design-principles.md`
(mature) is of the same kind. It was hidden because **this synthesis classified
four adopter catalogs and excluded `method`**, while adopter domain principles
lived in their READMEs by prescription, not as nodes: the sample design kept
the kind out of frame. The first internal check had never been done: apply the
typology to method's `kb/`.

## Internal check on method's KB (2026-08-16)

Units and criteria were fixed before classification: the **48 unique indexed
nodes** in `kb/kb.md` at commit `6c17107`, one per unit; primary code assigned
by what the node denotes, not maturity or form. The check used the old G/M/A/O
set: a node was marked **F** (_forced_) when its primary content was a machine
norm. Custodian ratification on 2026-08-16 introduced **N** for that kind;
secondary faces remain separately recorded and are not counted twice.

Complete classification, reproducible against the catalog:

- **G — 15**: `cognitive-artifact-design`, `kb-content-typology`,
  `augmentation-system`, `action-cycle`, `affordance-signifier`, `constraint`,
  `agent`, `processing-layers`, `cognitive-artifact`, `cognitive-system`,
  `goal`, `development-goal`, `world`, `development-meta-cycle`, `pace-layering`.
- **M — 1**: `adopter-comparison`.
- **A — 12**: `knowledge-base`, `kb-tools`, `method-observatory`, `system-image`,
  `action-cycle-matrix`, `output`, `input`, `perceive`, `interpret`, `specify`,
  `perform`, `compare`.
- **O — 5**: `cognitive-fidelity`, `zettelkasten`, `karpathy-pattern`,
  `method-development`, `consent`.
- **N — 15** (F under the old set): `node`, `project-structure`,
  `design-principles`, `view`, `connection`, `agents`, `claude`, `readme`,
  `index`, `plan`, `tasks`, `verdict`, `git-history`, `skill`, `source-of-truth`.

Quantities were **manually measured** on the then-current catalog: 15 + 1 + 12

- 5 + 15 = 48. They are not estimates or derived from third-party statements.
  Node maturity was not evidence: N cases included mature (`node`,
  `design-principles`, `connection`) and draft nodes.

Substantial secondary faces, also verified against content: `knowledge-base` and
`system-image` are G↔A; `method-observatory` A↔O with M material;
`action-cycle-matrix` A↔M; `cognitive-fidelity` O↔A; `zettelkasten` O↔G;
`design-principles` N↔G; `source-of-truth` N↔M. **Eight of 48 nodes measured**
have two substantial faces; duality does not force the primary region.

### What the internal sample shows

Machine norm is a coherent kind, not a handful of exceptions: **15 of 48 nodes
measured** share that primary form. Nine component nodes (`agents`–`skill`) say
the function and form of each artifact part; `node`, `project-structure`,
`view`, `connection`, `design-principles` and `source-of-truth` prescribe
cross-cutting invariants. Placing them in A confuses description and norm;
placing them in G expands the Goal pole to construction conventions that are
not domain motives, values or objectives.

The custodian ratified the fourth region **N — machine norm** on 2026-08-16.
The choice keeps both boundaries narrow: G remains purpose/value/objective and
A remains machine description. The test's 15 F become 15 N in the revised
scale; F stays the historical outcome that falsified the old cell set, not a
fifth region. No frontmatter of the 48 nodes needs migration: typology remains
analytical classification, not a facet.

## Effect on the canon

This interpretation is the observation (i2-runtime). The **generalization**
lives in [kb-content-typology](../kb/kb-content-typology.md): G/M/A/N as four
regions, O and S as lateral forms, center of gravity as diagnosis. It connects
to [knowledge-base](../kb/knowledge-base.md),
[development-meta-cycle](../kb/development-meta-cycle.md), [goal](../kb/goal.md)
and [world](../kb/world.md). The node remains `draft`: the internal gap is
resolved, but a second external specimen independent of the custodian is not
yet available.

## References

- `kb/` catalogs of the four adopters (`economia`, `nixos`, `bi`, `salute`),
  read 2026-06-20 from checkouts declared in `world.md`; verified sample per
  repo. At the time a root `world/` symlink was used, later abolished by the
  canon; checkouts are declared in the register. Provenance is updated to the
  real surface, not its former form.
- [system-image](../kb/system-image.md), [knowledge-base](../kb/knowledge-base.md),
  [action-cycle-matrix](../kb/action-cycle-matrix.md),
  [development-meta-cycle](../kb/development-meta-cycle.md), [goal](../kb/goal.md),
  [world](../kb/world.md).
