---
status: mature
---

# Cognitive fidelity

Cognitive fidelity is the KB's ability to represent the real project in a form
that human and agent can rebuild. A network can have perfect links and
frontmatter and still be unfaithful because it keeps outdated history, dead
examples or misleading entry points.

Verification has three levels:

- **structural**: is the network intact? Links, catalog, orphans and format
  can be checked with `kb-tools`;
- **factual**: do high-drift facts agree with readable primary sources? Code,
  filesystem, structured data and authoritative documents depend on the
  domain;
- **semantic**: is the KB still a good cognitive interface? This requires
  judgment.

The semantic review asks a few questions:

- do README, CLAUDE, catalog and nodes have distinct functions and entry
  points consistent with the real intents?
- does every node have a dominant function, describe the present and justify
  its own weight?
- are outdated editorial chronicle and open work kept apart from the history
  of the domain and from the lessons still needed?
- do important decisions record the assumption that would force their
  revision?
- do the examples, entities and boundaries described still exist in the
  domain?
- do new operational distinctions require splitting a node, or would the
  separation only add vocabulary?

Factual checks start from a primary source and from a claim whose cost of
error, uncertainty or volatility justifies the check. Even a stable fact may
require it if it holds up a fundamental distinction. A synthesis is not
checked against a narrative copy of itself; a contract, a deed or a documented
decision can instead be primary sources. It must be made explicit who has
authority over the fact and which evidence is independent of the synthesis.
If a source is missing, the limit is declared without promoting agreement
between texts to proof.

The limit is intentional. Scripts catch known regressions and direct
attention; they do not simulate objectivity where the source is interpretive.
The useful outcome of the review is not a score, but a reasoned judgment on
what to keep, enrich, update, merge, split or remove.

Coverage has three distinct meanings: which nodes were read, which claims were
checked and which real questions find a usable answer. A full reading does not
certify all the facts; the editorial disposition of a node does not replace
the judgment on its claims. When a decisive source is missing, that judgment
stays suspended. For every quantitative metric, corpus, denominator and
exclusions matter: code coverage does not measure the coverage of sources or
of knowledge needs.

The reference for usefulness comes from the Goal and from use. An access test
starts from a question of the domain and follows entry, node, source and limit
up to the decision the knowledge can inform. It can reveal a missing node, but
also a weak router, an inaccessible source or knowledge already present
elsewhere. The gap does not require a new catalog entry.

Facts, hypotheses, interpretations, norms and attributions do not have the
same authority. Before declaring two claims contradictory, one compares
object, time, conditions and meaning; discordant observations may both be
worth keeping. Git keeps the history of the documents, but does not replace a
clinical, documentary or causal reconstruction still needed.

Machine output is regenerable; the rationale of a semantic judgment is not in
the same sense. There is no need to archive every report: what must be kept is
the knowledge, the synthesis or the verdict that changes in the relevant
surface.

Connections:

- [knowledge-base](knowledge-base.md)
- [node](node.md)
- [kb-tools](kb-tools.md)
- [source-of-truth](source-of-truth.md)
- [action-cycle](action-cycle.md)
