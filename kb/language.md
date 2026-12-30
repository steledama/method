---
status: mature
---

# Language

The canon has one language, English. Nodes, README, catalog, deck, registers,
collections, rules, skills and code are written in English only, with no
translated copies: two languages maintained side by side double every write
and leave open the question of which one tells the truth, and a twin that
lags behind is a second source of truth in disguise. Git keeps the Italian
history of the canon.

An adopter chooses its own language for its own content. What is shared
across repositories follows four rules:

- **structural keys are always English**, in every repository: the names the
  tools parse — frontmatter fields and their values, the footer label,
  sections of the plan and of the registers, table columns, commit trailers,
  configuration fields. A key has one spelling, so that one tool reads every
  repository and no parser carries two vocabularies;
- **names of the canon stay as the canon spells them**, even when a host
  wraps them: a method concept, a canon tool and its subcommands keep their
  English name in a host's command, module or alias (`recollection build`,
  not a translated `ricordi costruisci`). A concept has one name in every
  repository, so whoever moves between the canon and an adopter does not map
  two words onto one thing. A domain's own commands and skills, such as an
  adopter's maintenance procedure, follow the repository's language (decided
  by the custodian on 2026-12-22, on the `nixos` wrapper of `recollection`);
- **domain facets follow the language of the repository**: the name and the
  values of an attribute an adopter declares in its own profile (`node`), such
  as `tipo: persona | immobile | successione` in `economia`, belong to its
  domain. The tool reads them from the profile, so no parser carries two
  vocabularies;
- **labels follow the language of the repository** where a choice is
  possible: the names of the stages, the headings and the navigation of the
  views are rendered in the language the repository declares (`LANGUAGE` in
  `o3/view/project.py`). Where only one can be chosen, it is English.

The language of the files is distinct from that of the conversation with the
custodian, which stays theirs.

## Structural keys

The keys the tools parse, with the Italian spelling they replace:

- node frontmatter: `status` (`draft`, `mature`), was `stato` (`bozza`,
  `maturo`; `iniziale` has no successor); footer `Connections:`, was
  `Connessioni:`; section `## References`, was `## Riferimenti`;
- collection items: `cycle: dev|runtime`, was `ciclo`; tasks `summary`, was
  `sintesi`, and `decide`, was `decidere`; threads `objective`, was
  `obiettivo`;
- plan: sections `## Direction`, `## Tasks`, `## Deadlines`,
  `## Recurrences`, `## Sources to process`, were `## Direzione`, `## Task`,
  `## Scadenze`, `## Ricorrenze`, `## Fonti da elaborare`; columns
  `Cycle · Obj. · Task · Dep.`, were `Ciclo · Ob. · Task · Dip.`; recurrence
  columns `Next · Cadence · Executor · Obj. · Recurrence`, were
  `Prossima · Cadenza · Esecutore · Ob. · Ricorrenza`; cadences `daily`,
  `weekly`, `monthly`, `quarterly`, `semiannual`, `yearly`, `biennial`;
  executors `scheduler`, `round`, `session`, `task`; a term imposed by the
  World `by <date>`, was `entro <date>`;
- registers: `## Development goal` in `goal.md`, was `## Goal di sviluppo`;
  `## Members` in `world.md`, was `## Membri`, with `Title:`,
  `Introduction:` and the fields `address`, `outside method`, `description`;
- commit trailers: `Autonomy: agreed|agent`, `Impact: low|medium|high`,
  `Impact-reason:`, `Outcomes:` with `matter|empty` per stage, `Next:` with
  `(confirmed)`, `(changed, was <task>; <cause>)` or `none (<reason>)`;
- configuration: `o3/view/project.py` fields `CODE`, `LANGUAGE`, `ACCENT`,
  `DESCRIPTIONS`, `EXCLUDED`, `LOCAL_CSS`, `DECK`, `DECK_BUILDER`, were
  `SIGLA`, `LINGUA`, `ACCENTO`, `DESCRIZIONI`, `ESCLUSE`, `CSS_LOCALI`, and
  `HOME_PAGES`, added later;
  `o3/commit_gate.toml` with `[[formatter]]` and `[[check]]`, fields `glob`,
  `command`, `when`, `fails_if`, were `[[controllo]]`, `comando`, `quando`,
  `fallisce_se`; `o3/deadlines.toml` with `closing_markers` only, dates are
  ISO;
- tools: tool file names in English (`adopters.py`, `canon.py`,
  `prescriptions.py`, `deadlines.py`, `last_round.py`, `view/group.py`,
  `view/repo_root.py`); `commit_gate.py before --scope`, `check`, `after`;
  `prescriptions.py check|close`; `adopters.py status|log|show`;
  `canon.py log|distance --from`;
  `serve.py --group BASE --instance NAME`, status route `/_status`;
  the marker `i3/method-alignment.md`, whose
  entries say `adopted`; a checkout on another host declared as
  ``checkout `~/name` on `host` ``; the round commit `docs(cycle)`.
- `kb_tools.py` JSON: audit `connections_count`, migration `connections`, term
  candidates `term`, `files`, `occurrences`, hub entries `node`, `backlinks`,
  and `backlinks` command field `node` replace the former Italian field names.

Some Italian stays in the canon's tools on purpose, because it serves adopters
that write in Italian: the `it` label tables of `o3/view/sources.py` and
`o3/view/group.py`, the Italian alternatives of the heuristics that read prose
(`skill_tools.py`, `kb_tools.py terms`) with the test fixtures that exercise
them, and earlier Italian slugs quoted as history.

The list is the reference for the adoption; the contract of each key lives in
the node that owns it.

Connections:

- [node](node.md)
- [readme](readme.md)
- [view](view.md)
- [presentation](presentation.md)
- [project-structure](project-structure.md)
- [kb-tools](kb-tools.md)
