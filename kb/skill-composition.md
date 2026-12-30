---
status: draft
---

# Skill composition

The KB is horizontal: nodes link without hierarchy. Skills instead act, and for
what acts composition is natural: a wider act is performed by coordinating
simpler acts. The method keeps composition on two levels with two rules,
without imposing the levels by decree: a third level appears only if a
composite composes other composites, and then it shows.

## The three forms

- composite skill: listed, with a description; it decides which acts to
  perform, in what order and under what conditions;
- base skill: it performs one act with its contract, can also be invoked on its
  own and is listed with a very short description;
- branch: a file in the folder of the composite, read only when the branch is
  due; it is not invocable and not listed.

The branch is the portable answer to the cost of the list: no harness sees it
as a skill, and every harness that reads files reaches it. A part that the
composite needs almost always is a branch, not a base. A harness can offer to
keep a base listed by name only: it is used as an optional optimization, not as
the way the method hides the bases (`skill`, «Independence from the
harness»).

A base can keep files next to it too: they are a support, the part of its own
act read only when needed, for example on a single scope. It is not a branch
and does not break the first rule, because it does not carry another act: it
stays inside the contract of the base, which answers for it as for its
SKILL.md. The criterion of choice is the contract, not the file:

- the text continues the act of the base on a condition: support of the base;
- the text is an act that serves only the composite: branch of the composite;
- the text is an act with a contract of its own, useful alone or to several
  composites: base.

A base with conditional supports stays a base: it does not become a
second-level composite nor ask for a third level `cycle → base → support`.

## The two rules

- a base does not call other skills: it performs its act and returns the
  outcome. It can always use deterministic tools: the ban concerns skills;
- a composite holds no domain procedure: it decides only order, conditions and
  the passing of outcomes.

A composite declares in its frontmatter the skills it composes, in the
`metadata` field of the Agent Skills specification
(`composes: eval exec commit`). Composition can then be read without inferring it from the text, where
a name can also appear to exclude it; the guardian follows it in cascade and
compares it with the calls written in SKILL.md and in the files next to it,
flagging the composite that calls undeclared skills and the base that calls
other skills. When a base needs another skill it does not call it: it returns
the handoff in its own outcome («the outcome signals it for `/exec plan`»), and
whoever composes or the custodian decides. Mentions without a verb stay
candidates to classify: they describe the contract or are references to rewrite
as handoffs. A harness that does not know the field ignores it without breaking
anything.

The frontmatter holds the canonical composition, which an adopter's wrapper
copies unchanged. The repository's own part, such as the domain procedure a
round invokes inside its stages, lives in the skill's local profile, called
with a verb: the guardian reads the profile beside the skill and shows that
part as declared there, so the composition read is the one the round performs
without forking the frontmatter (issue #3 of the `bi` adopter, 2026-12-08).

The canon is its instance. `cycle` is the composite: it composes `eval all`,
`exec all` and `commit`, and passes to `commit` the per-stage outcomes that
become trailers. `eval` and `exec` are bases: they close with their own outcome
and the commit proposal, and the commit is performed by `commit` when the
custodian or the composite asks for it. `commit` is a base too, from the
working tree to a verified and published commit; its deterministic core is a
tool.

## Arguments or separate skills

If the branches share the procedure, the arguments of a single skill are
enough, like the stages of `eval`. If they share little they are separate
bases, or branches of a composite. A skill that divides by argument acts with
different contracts is an umbrella disguised as an atom: the right axis is the
act, and the object on which the act is performed can be the argument.

## The cost of the list

Every listed skill brings its description into the context of every session,
even when it is not used (`agent-as-user`). Splitting a skill reduces how much
the agent reads per run; multiplying skills lengthens what it always reads.
Atomicity is therefore balanced with very short descriptions and with branches,
which cost nothing until they are needed.

Dividing a base into supports helps only the runs that skip some of them: a run
of every stage still reads everything, plus the routing and headings the split
adds. Only cutting what is not procedure lightens the full run. So extraction
comes before the split, and the two gains are measured apart. In the canon, on
2026-12-30, `exec specify` went from 352 lines to 93, `exec all` only to 337. A
base that almost always runs whole, like `commit`, is trimmed and not split.
The files stay reachable from an adopter's wrapper that names only `SKILL.md`,
if `SKILL.md` says which file to open and when.

## Measure

The skill of an artifact is measured by how well it manages to isolate atomic
and simple cores that coordinate toward the goals of the domain. Observable
indicators:

- atomic cores and their reuse: a base used by several composites;
- denials observed in the session;
- average weight read per run;
- share of lines that are references to `kb/` and `o3/`;
- growth of the copies of a canonical skill with respect to the canon.

The number of cores is not a goal in itself: it is read together with reuse and
weight, because more skills cost more list.

Connections:

- [skill](skill.md)
- [agent-as-user](agent-as-user.md)
- [node](node.md)
- [connection](connection.md)
- [tasks](tasks.md)
