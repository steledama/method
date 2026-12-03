# Profile of `kb` — method

The repository's own part of the canonical
[`kb`](../../.claude/skills/kb/SKILL.md).

## Canon root

`.`: this repository is the canon.

The canonical KB to read is `kb/`. The local corpus is `kb/**/*.md`, excluding
`kb/kb.md`; do not follow symlinks toward other corpora.

## Audit and perimeters

```bash
python3 o3/kb_profile.py --root .
python3 o3/kb_tools.py audit
python3 o3/kb_tools.py inventory
python3 o3/kb_tools.py coverage
python3 o3/kb_tools.py facets
python3 o3/skill_tools.py audit
python3 o3/skill_tools.py rank
```

`kb_profile.py` measures the local nodes, validates the maturity states and
produces the manifest for the reading; it does not check the truth of the
contents. `audit` checks structure, catalog, network and links in the
supported documents. `inventory` lists the code; `coverage` looks for mentions
in README, KB and collection indexes, without proving sufficiency of the
documentation. `facets` checks the declared attributes. `skill_tools.py` is
the quantitative guardian of the skills; `rank` compares the skills of
`method` and of the adopters. Interpret the false positives of the parser,
above all in templates; do not confuse presence of frontmatter with validity
of its values.

## Domain review

The domain is the method itself: concepts, norms and theoretical foundations.
Check that every node is methodological and applicable to at least two
projects. The snapshots of the adopters and the details of a single domain do
not become universal rules just because they are observed here.

For theoretical attributions go back to the editions and surfaces declared in
`world.md`: distinguish source read, mediated citation and provenance without
consultable text. Do not attribute to the author the operational translation
of the method. Local norms are choices of the custodian, checkable against the
contracts of the method; the code of the executors shows their
implementation, it does not prove the validity of the theory.

Possible navigation tests, to choose according to the real work:

- where to place a new piece of information, distinguishing knowledge,
  signal, interpretation, verdict and future work;
- how to tell a local adaptation from a principle to generalize;
- which source a foundational distinction derives from and which part is an
  elaboration of the method.

Check contradictions between nodes and instructions of the skills that
implement them. An operational procedure of the review lives in the skill; the
durable criteria in the nodes; the executors are registered in
`o3/prescriptions.md`.

## After an intervention

Format the changed Markdown files with `prettier --write <file...>` and the
Python ones with `ruff format <file...>`. Rerun the audit commands above; for
changes to the profiler run
`python3 -m unittest discover -s tests -p 'test_kb_profile.py'`. If the
sources of the views change, run `python3 o3/view/build.py`; check the diff of
the derived views.
