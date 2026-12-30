---
name: kb
description: Structural and quantitative audit or semantic review of the knowledge base.
user-invocable: true
---

# kb

Use `/kb [audit|review]` from the root of the repository; default `audit`.

- `audit`: quantitative profile and deterministic checks, without corrections;
- `review`: audit followed by a full reading, check of the claims selected by
  relevance and judgment on the usefulness of the knowledge. Its procedure is in
  `review.md`, beside this file: once the audit is closed, read it in full
  before any other gesture of the review. An `audit` does not open it.

First read the profile of the repository, `o3/skills/kb.md`, under the
contract of `<canon>/kb/skill.md`, «Canonical protocol and local profile».
Its sections:

- **canon root**: written `<canon>` below;
- **audit and perimeters**: the corpus, its exclusions and the commands of
  the audit;
- **domain review**: what the domain asks of the review, its sources and the
  navigation tests to choose from;
- **after an intervention**: formatters, tests and builds to rerun.

Operational paths are relative to the root of the repository. This file is
the canonical protocol, shared by every repository that adopts the method;
the profile stays local, also in the canon.

A request for diagnosis does not authorize corrections. If the custodian has
already asked for the intervention too, apply it after formulating the
judgment, within that scope; do not ask again for a consent already available.
The review of a procedure does not authorize its execution on the World.

## Audit

Run the commands declared in the profile. Record checkout and relevant local
changes; check the actual outcomes, not only the exit codes. If a command or a
source is not available, declare the check not run and continue the
independent ones.

The quantitative profile identifies the corpus, the exclusions, the sizes and
the maturity states. The local audit adds catalog, network, references and
facets. For every measure report object, numerator/denominator when
applicable, exclusions and limit: code `coverage` is not coverage of the
sources nor of the knowledge. Do not compare percentages with different
perimeters.

Classify errors, warnings and false positives with their reason. A textual
mention does not prove sufficient documentation; an existing path does not
prove that its contract is described correctly. Clusters, backlinks, sizes,
declared maturity and frequent terms direct attention, without quality
thresholds or obligations to create nodes.

The profile also declares the guardian of the skills, `skill_tools.py audit`,
launched from the canon's checkout (`<canon>/o3/skill_tools.py`): size and growth,
references, commands written against the session permissions, bans written
with or without deny, calls between skills, trailer examples against the gate,
divergence from the canonical copies. They are candidates: the classification
stays a judgment (`<canon>/kb/agent-as-user.md`, `<canon>/kb/skill-composition.md`).

Close the audit with corpus, checks run/not run, anomalies and limits. Do not
start the review implicitly. The light checks of the entries that the profile
may require stay distinct from the full reading.
