# `/kb review`

Support of [kb](SKILL.md), whose profile, limits on corrections and audit apply
here; `<canon>` is the root the profile declares.

## Reference and coverage

Read in full, in the canonical KB resolved by the profile:

- `cognitive-fidelity.md`;
- `kb-content-typology.md`;
- `node.md`;
- `source-of-truth.md`.

Read README, CLAUDE, `goal.md`, `world.md`, catalog and all the local nodes.
The inventory comes from the filesystem, not from the catalog alone: include
the unindexed nodes. Do not sample a review declared full. You can read by
groups, but come back to the relations between groups before the final
judgment.

Use the manifest of the profile for a temporary ledger, one entry per node:

- path and fingerprint of the content read; full or still partial reading;
- dominant function and region of content, admitting mixed contents;
- relevant claims: type, source, check and limit of the verification;
- proposed disposition and motivation.

Coverage is proven by reconciling ledger and manifest, not by automatically
compiling judgments on the files. Reread the changed parts if the corpus
changes during the work. An interrupted review is partial: make explicit the
files not read and the missing checks, without extending the verdict to the
whole corpus.

Reading all the nodes does not mean checking all their claims. Select those to
check by cost of error, uncertainty, volatility and foundational importance;
make the selection visible. If a decisive source is missing, suspend that
judgment, continuing the independent checks.

## Claims and sources

For the selected claims distinguish:

- observed fact: object, period, conditions and source of the observation;
- interpretation or hypothesis: evidence, inferential step and conditions that
  could refute it;
- local decision or norm: authority that establishes it and field of
  application;
- attribution to an author or tradition: text and context that support it,
  distinct from the interpretive use the project makes of it.

Record checks as `confirmed`, `contradicted` or `not verified`, with source
and limit; a missing check is not a refutation. Do not treat a synthesis, its
view and a text that repeats it as independent proofs. For external sources
distinguish availability, actual consultation and relevance; a bibliographic
citation is not a verification.

Before reporting a contradiction compare object, time, conditions, meaning of
the terms and authority of the claims. Keep discordant observations when you
have no evidence to resolve them. Distinguish configuration, reference setup
and state actually observed.

Also look for references in backticks or plain text: the link checker does
not guarantee to cover them. A volatile fact has a documentary home of
reference, but can have several primary observations: do not delete them to
impose uniqueness.

## Function, accessibility and gaps

Assign a dominant function: model of the domain or of the machine, norm,
reference, router, orientation or procedural knowledge. The function is not
the region of content. Assess the center of gravity on the observed domain,
not on an ideal distribution equal for all.

Check the distinction between README, CLAUDE, registers, catalog and nodes.
Also check that the descriptions of the catalog agree with the content. A
young KB can be small; a network of short concepts can be well atomized; a
highly connected hub can be a good entry.

Choose concrete questions from the goals, from the observed frictions and from
the local profile. For each one walk entry → node → source/limit → informed
decision. Report the actual path and the point, if any, where knowledge,
orientation or evidence is missing. Reading a runbook does not require running
it.

Also look for knowledge needed but absent. Before proposing a new node, check
whether enriching a node, linking a source or improving the router is enough.
Do not turn an unanswered question into a series of nodes for thematic
coverage; state, signals and future work may belong to other collections.

## History, boundaries and pruning

Separate outdated editorial chronicle from history of the domain still needed:
Git keeps the first; clinical dates, titles, reconciliations and causal chains
can be current knowledge. Rebuildability in Git is not enough to justify the
loss of an explanation used in decisions.

Keep invariants, lessons, assumptions and discarded alternatives that prevent
recurring errors. Distinguish reusable procedural knowledge from prescriptions
set up for a specific act; apply the declared local boundary. Current verdicts
live in i3, future work in o1/o2.

Assess responsibility and use, not mere lexical similarity:

- merge nodes without an autonomous function;
- split responsibilities consulted separately or with different rhythms;
- make router the overviews that duplicate reference and troubleshooting;
- refine title, opening, vocabulary and examples where they hinder access.

Classify the nodes `keep`, `refine`, `merge`, `split`, `remove`; add
`judgment suspended` when decisive elements are missing. Keep editorial
disposition and factual checks separate: `keep` does not certify all the
facts. List the gaps apart, with question of use and minimal remedy.

A content justifies its weight if it informs decisions, distinguishes cases,
compresses rules, keeps evidence or supports a real use. Do not set reduction
quotas nor use the deleted lines as a measure of quality.

Before proposing a merge or a removal, check the destination of every content
still useful and the paths that lead to it. If a new surface is needed,
propose its creation before the removal. No pruning until the destination
exists and is faithful. Distinguish live references from historical mentions
in i2, i3 or Git: the latter are not rewritten automatically.

## Skills

Read the local skills against `skill.md`, `skill-composition.md` and
`agent-as-user.md`, starting from the guardian's output. For each one: does it
perform one act with a declared outcome contract? Is it a base, a composite or
a branch, and does it respect the two rules of composition? Do the sections
that are not procedure duplicate a node or belong to `kb/`, to a register or
to a script? Are the references conditional, tied to the point where they are
needed? Does every written ban have a real constraint behind it?

## Outcome and intervention

The review returns:

- corpus and coverage of the reading, sources consulted and limits;
- distinct verdicts on structure, checked facts and semantic usefulness;
- findings prioritized by consequences, with file/line, evidence, inference
  and proposed correction;
- the full ledger, also in a temporary appendix, including kept nodes and
  suspended judgments; no certification by omission;
- navigation tests, gaps and successful nodes to preserve;
- order of intervention, destinations and risks of information loss.

If only a diagnosis is requested, present the corrections for the custodian's
decision. If the intervention is already authorized, first correct
contradictions and dead references, then gaps and overlaps; update the
catalog once the boundaries have settled. Do not change the goal to make the
KB consistent.

Do not duplicate documentation to satisfy a badly bounded check: correct the
check when the appropriate source already exists. After merges or removals
classify the residual references; format, regenerate the relevant views and
repeat audit and local checks. Compare counts with the same perimeter, making
any variations explicit.

The deterministic output stays regenerable; the ledger is temporary working
material, not a new register of the KB. Do not automatically archive the full
report. During the authorized intervention keep instead what changes: durable
knowledge in the nodes, necessary interpretive syntheses in i2, current
judgment in the i3 thread, future work in o1/o2. A semantic conclusion is not
reproducible like a count; preserve its rationale in the relevant surface. The
`/commit` gate checks this filing back when requested.
