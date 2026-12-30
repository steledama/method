---
status: mature
---

# KB tools

KB tools make repetitive checks deterministic: link parsing, backlinks,
catalog, frontmatter, format and coverage. They do not decide which concepts
are true or useful. The script produces evidence; custodian and agent
interpret it and change the knowledge.

`o3/kb_tools.py` is the core used by the `kb` skill. It lives in the canon and
is launched from there on the repository to check,
`python3 method/../o3/kb_tools.py --root . audit`: a copy in the adopter stops
receiving the core without anyone seeing it. The commands:

- `audit [--format markdown|json]`: full structural report; links are checked
  also outside the node inventory — pole registers, compass, rules and
  collection indexes — because a reference to a removed thread would otherwise
  stay invisible;
- `backlinks NODE`, `orphans`: topology of the network;
- `readme`, `migration`: catalog and documentary conventions;
- `facets`: domain attributes declared in the frontmatter;
- `tasks`: frontmatter of the open tasks, for the contract between plan,
  index and collection files;
- `terms`: terminology candidates to evaluate, not automatic new nodes;
- `inventory`, `coverage`: inventory and coverage for projects with code.

Link checks ignore examples in fenced blocks with backticks or tildes, even
unclosed ones; catalog, clusters and backlinks use the same filter. Link
recognition remains heuristic: this filter does not interpret inline code,
indented blocks or fences inside Markdown containers (lists and quotes), nor
does it replace a full Markdown parser.

The common core stays independent of the domain, and the domain does not copy
it. The adopter declares what is its own in two optional files of its
repository:

- `o3/kb_tools.toml`, the profile: document folders, catalog, code extensions
  and exclusions, local facets, and a different maturity field with its values
  for a domain lifecycle (`node`). The structural keys stay in English
  (`language`);
- `o3/kb_domain.py`, the checks that are code, such as `facts` or `fidelity`
  when readable primary sources are available. The module adds subcommands,
  brings its own violations into the `audit` report and can replace
  `inventory` and `coverage`, which depend on the language of the
  repository.

The other base commands are not replaced, so that skills and comparative
audits use the same interface in every repository.

`o3/kb_profile.py --root <repo>`, launched the same way from the canon,
produces the common quantitative profile: manifest of the local nodes with
fingerprints, lines, size distribution and declared maturity. It excludes the
catalog, hidden files and symlinks; it also lists uncataloged nodes. The
`--states` parameter adapts the closed domain of allowed states. It reports
missing frontmatter and duplicated or invalid states; it is not a general YAML
validator. The manifest identifies what must be read, without attesting that
the reading happened.

`o3/skill_tools.py` is the quantitative guardian of the skills, independent of
the harness like the other tools: `audit` measures size, growth and share of
references, compares the commands written with the session permissions, finds
the prohibitions written with or without deny and the calls between skills,
tests the `Next:` trailer examples of the skills against the `commit_gate.py`
gate, flags prose that ties the reason for a confirmation to the trailer instead
of the body, and measures the divergence of copies from the canon. `repeat`
measures, per section, the share of six-word runs also found in the `kb/` nodes
(the canon's too, in an adopter) and in the other skills: the verbatim
repetition a streamlining starts from, while paraphrase stays to reading.
Commands, prohibitions, calls and trailers are read also in the files next to
`SKILL.md`: an extracted branch carries procedure, and outside the check the
measure would improve by hiding the gestures. Commands and prohibitions are also
listed in `CLAUDE.md` and `AGENTS.md`. Calls between skills are searched with a
verb in the line or in the previous one; mentions without a verb come out as
candidates, because an imperative referral may lack one. `rank` ranks the skills
of `method` and of the adopters; `permissions` lists the permission rules one by
one. The tool does not depend on the domain, so an adopter launches it from the
canon's checkout instead of copying it. The judgment on atomicity and
composition remains with the review (`skill-composition`).

Every measure declares object, denominator and exclusions. The corpus profile,
code coverage and source verification are different objects; fork counts are
compared only at an equivalent perimeter. Network and catalog checks stay in
the local backend, with its parsing limits; a mention found does not prove
documentary sufficiency.

Documentation follows a single hierarchy: the README makes the tool findable,
CLAUDE says when to use it, the nodes define its capabilities and limits,
while the collection indexes register concrete prescriptions and executors.
That is why `coverage` considers README, KB and collection indexes: requiring
a node for every internal module would turn the KB into an inventory of the
machine already kept by `o3/prescriptions.md`. Repeating procedures, options
and files everywhere creates drift.

Rules of use:

- prefer the versioned script to parsers improvised in session;
- keep structural audit and semantic review separate;
- compare facts with primary sources, documentary ones included, without
  using copies of the synthesis as independent confirmation;
- keep in the threads only the change of judgment produced by the audit, not
  the regenerable report;
- keep extensions local, in the domain module, and when possible free of
  external dependencies.

The intended scope is the structure of the KB and of the supported documents.
The quality of decisions, routers and prescriptions remains a qualitative
assessment (`cognitive-fidelity`).

Connections:

- [knowledge-base](knowledge-base.md)
- [node](node.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [source-of-truth](source-of-truth.md)
- [method-observatory](method-observatory.md)
- [skill-composition](skill-composition.md)
