---
summary: "English-only canon: code, view API and prescriptions done and adopted by all nine adopters at v0.9.0; only the Italian text embedded in the deck illustrations remains, for a dedicated session."
cycle: dev
---

# English translation

## Decision

On 2026-11-29 the custodian decided that the canon is English only: no parallel
Italian translations or Italian fallbacks in code, nodes, collections or
skills. Adopters keep their own content language and use English structural
keys. The rule and key mapping are in [language](../kb/language.md). Git
preserves the earlier Italian canon and the previous bilingual approach.

## Outcome of 2026-11-29

- **Canon.** README, KB, skills, operating rules, registers, plan and every
  collection item, with their filenames, are English; so are the code,
  comments, reports, tests, configuration comments and the contribution
  channel (`.github/ISSUE_TEMPLATE/signal.md`, labels `signal` and
  `proposal`). The rescan for Italian lines and identifiers finds only the
  Italian kept on purpose (below).
- **Versions.** `v0.8.0` (`cb39aac`) carried `english-only` and the renamed
  `published-canon-in-readme`; `v0.8.1` (`6073804`) made the language-dependent
  heuristics bilingual; `v0.9.0` (`7bf8cbc`) carried `english-view-api` (the
  `sources.py` names adopters import, and `canon.py log|distance --from`) and
  the internal translation.
- **Adoption.** All nine adopters are on `v0.9.0` or `main` and recorded the
  three prescriptions: the four home repositories by marker, the work group
  and `danea-auto` by their coordinators' reports. All three prescriptions are
  closed; `o3/` has none open.
- **Fallbacks dropped.** `kb_tools.py` no longer reads a `metodo/` folder by
  default and `publish.py` no longer reads the old `i3/allineamento-metodo.md`
  marker: the work coordinator confirmed no adopter used either.

What the translation taught, for the next interface change:

- heuristics that read prose (`skill_tools.py` prohibitions and call verbs,
  `kb_tools.py terms` stopwords) silently stopped finding anything when the
  canon's language changed: they must read both languages, with tests in both;
- a command line can escape a prescription that claims to list them all
  (`canon.py distanza --da` reached `v0.9.0`): search the tools' `argparse`
  definitions, not only the documentation;
- adopters' local tests may pin canon diagnostics (`nixos`'s copy of
  `test_publish.py`): a patch that only rewords messages can still break them,
  and the release notes should say so;
- a tool can break unnoticed by a rename when no test covers its command
  (`skill_tools.py rank` after the `adopters.py` rename);
- renaming the round keys without legacy forms leaves history unreadable to
  the tool: on 2026-11-30 `last_round.py` found no round in 500 commits,
  because the last one (`2c10c63`) is `docs(ciclo)` with `Esiti:` and
  `Prossimo:`. The first English round of each repository falls back on the
  skill's `--since` rule and reads the old trailers by hand; from that round on
  the tool reads its own. A transient gap, chosen with the shims dropped, to
  state in the release notes of the next key change.

## Italian kept on purpose

The `it` label tables in `o3/view/sources.py` and `o3/view/group.py` serve
adopters writing in Italian. The Italian alternatives in the `skill_tools.py`
and `kb_tools.py` heuristics, and the test fixtures that exercise them or the
Italian labels, stay. Earlier Italian slugs quoted as history in `i2/` and
`o2/` stay too.

## Remaining work

The Italian text embedded in the deck's illustrations
(`presentation/assets/*.png`), in a dedicated session decided by the custodian
on 2026-11-29: redraw or replace each image so that its text is English,
keeping the deck's slide titles and `kb/presentation.md` consistent. No adopter
action; it can ship in a patch version.

## Checks

The test suite, `kb_tools.py audit`, `view/build.py --check`, the commit gate,
and the rendered deck reviewed slide by slide. Do not modify adopter
repositories from here.
