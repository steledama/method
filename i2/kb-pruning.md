---
cycle: dev
---

# Minimalist KB pruning

First snapshot of the semantic review requested by the custodian. Mechanical
audit does not detect the problem: a network can be intact yet require too much
vocabulary to understand.

## Criterion

A concept merits retention if at least one condition holds:

- it changes a decision or behavior;
- it distinguishes cases otherwise confused;
- it compresses several operating rules into a simpler explanation;
- it is needed by a theoretical source supporting a part of the method actually
  used.

If it fails, delete or merge it. Explanatory elegance alone is insufficient.

## First batch

The `atrio`, `ali` and `stanze` metaphors described root, components and
directories without operational difference. They had entered 23 Markdown files:
`atrio` appeared 53 times and structural `ali` 7 times. Removing them did not
change names, locations, tools or bootstrap.

`project-structure.md` combined current structure, migration history, adopter
snapshots, examples and rationales present elsewhere. The first batch reduced it
to the current specification; Git keeps history and the observatory snapshots.

## Second batch

Review of documentary components distinguished actual functions:

- `readme` stays because it defines domain orientation;
- `claude` stays because it defines what the agent must know before acting;
- `project-structure` stays as location and convention specification;
- `agents` is absorbed into `claude` and `project-structure`: it documented a
  short wrapper without an independent concept;
- `index` is absorbed by the live `kb/kb.md` catalog, `node` and `kb-tools`:
  it added no behavior beyond indexing all nodes.

**Measured** before/after: cluster from 3,171 to 1,088 words; KB from 52,159 to
50,014 words; nodes from 48 to 46. From the pruning starting point, the KB fell
from 55,861 to 50,014 words.

## Third batch

Three maintenance nodes remain distinct because they answer different questions:

- `knowledge-base`: what must survive sessions and its function;
- `kb-tools`: which repetitive checks are entrusted to deterministic code;
- `cognitive-fidelity`: how to verify what format and links cannot decide.

The review removed theory already covered elsewhere, adopter snapshots,
historical examples, installation procedures and mutual repetition. One
account each remained for identity, tool interface and qualitative checklist.
The `kb` skill was also corrected because it pointed to the retired name
`fedelta-cognitiva.md`.

**Measured** before/after: cluster from 3,675 to 796 words; KB from 50,014 to
47,129 words; nodes unchanged at 46. From the pruning starting point, the KB
fell from 55,861 to 47,129 words.

## Fourth batch

Four work and agent nodes retain distinct responsibilities:

- `plan`: order, objectives and queue dependencies;
- `tasks`: temporary specification of substantial work;
- `verdict`: current judgment on tensions against goals;
- `skill`: recurring, invocable capability distinct from consumable tasks.

Genealogies of forms, adopter chronicles, extended examples and procedures
already prescribed in `SKILL.md` files were removed. The canonical plan schema,
task frontmatter, epistemic constraints on verdicts and criteria distinguishing
standalone skills, scopes and cadences remain.

**Measured** before/after: cluster from 7,840 to 1,116 words; KB from 47,129 to
40,371 words; nodes unchanged at 46. From the pruning starting point, the KB
fell from 55,861 to 40,371 words.

## Fifth batch

The theoretical framework retains one node per function: cycle model, matrix
protocol, processing layers, two arms, six acts and development meta-cycle. No
merger would reduce the number of concepts without confusing scale, direction
or function.

Extended source exegesis, repeated demonstrations, dated adopter snapshots,
historical cases and prescriptions already in skills were removed.
`action-cycle-matrix` no longer incorporates results destined to age: it keeps
the falsifiable protocol and leaves snapshots to the observatory.

**Measured** before/after: cluster from 11,935 to 2,054 words; KB from 40,371
to 30,371 words after catalog update; nodes unchanged at 46.

## Overall outcome

Pruning is complete. The KB moves from 55,861 to 30,371 words and from 48 to 46
nodes. Two nodes without independent functions were absorbed; all remaining
nodes passed the criterion. The reduction is 25,490 words, about 46% of the
starting point, without changing collection structure, tools or operating
contracts.
