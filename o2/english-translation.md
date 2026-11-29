---
summary: "English-only canon: code, view API and prescriptions done with v0.9.0; the Italian text embedded in the deck illustrations remains."
cycle: dev
---

# English translation

## Decision and current state

On 2026-11-29 the custodian decided that the canon is English only: no parallel
Italian translations or Italian fallbacks in code, nodes, collections or
skills. Adopters keep their own content language and use English structural
keys. The rule and key mapping are in [language](../kb/language.md); the
adoption procedure was the `english-only` prescription. Git preserves the
earlier Italian canon and the previous bilingual approach.

Review of 2026-11-29 at `7b23aa8` (47 commits after `v0.7.0`; 177 tests and
the KB audit pass):

- **Done.** README, the KB and its catalog, the deck text, the canonical
  skills, the operating rules (`CLAUDE.md`, `AGENTS.md`, `autonomy.md`),
  `goal.md`, `world.md`, the plan and every collection index and item, with
  their filenames, except the three below. Structural keys, tool entry points,
  commit trailers, `kb_tools.py` JSON fields, view diagnostics, the ACP trial
  client and the interactive chat routes and events are English, and the
  prescription lists each rename. `nixos`, `salute`, `economia` and `sdr` have
  adopted `english-only` (`prescriptions.py check english-only`).
- **Adopters on a tag.** `nixos-lavoro`, `bi`, `danea-auto`, `baserow` and
  `abbinatore` are off this host and declare their version: the English canon
  reaches them only with a new tag, which is a minor version because it
  carries a prescription and interface changes (`kb/method-development.md`,
  «Versions»).
- **Legitimate Italian.** The `it` label tables in `o3/view/sources.py` and
  `o3/view/group.py` serve adopters writing in Italian and stay; so do
  earlier Italian slugs quoted as history in `i2/` and `o2/`.

## Version 0.8.0

Settled before tagging, so that adopters on `v0.7.0` adopt once. Done on
2026-11-29, decided by the custodian: the contribution channel is
English (`.github/ISSUE_TEMPLATE/signal.md`, the PR template, labels `signal`
and `proposal`); the prescription `canone-pubblicato-nel-readme` is now
`published-canon-in-readme`, and `english-only` asks adopters to rename its
marker entry; the procedure is `o3/adopter-entry.md`. The four home adopters
renamed it the same evening (`prescriptions.py check` passes for both
prescriptions, with clean audits and view checks). The work group retested its
candidates on `v0.8.1` and has yet to move its shared checkout from `v0.7.0`;
both prescriptions stay in the index until it does.

`v0.8.0` was tagged on `cb39aac` the same day, with the custodian's
authorization and English release notes: `english-only` is the prescription
to adopt from `v0.7.0`.

## Behavior the translation broke

Fixed on 2026-11-29 for `v0.8.1`: `o3/skill_tools.py` recognizes negations,
prohibitions and call verbs in English as well as Italian, and
`o3/kb_tools.py terms` skips English function words and `-s` plurals of
existing nodes. Both have tests in both languages; adopters keep their
language. `skill_tools.py` was then translated whole (names, docstrings,
report, CLI help) with the same findings on method and the four home
adopters; this also fixed `rank`, broken since the `adopters.py` rename. `kb_tools.py` and its tests followed, with
identical output on the same repositories; only the profile errors and the
facet violations (`missing`, `outside the domain`) read differently. The
work coordinator confirmed that no adopter has a `metodo/` folder or declares
it, so `DOC_DIRS` defaults to `kb` alone and `publish.py` no longer reads the
old `i3/allineamento-metodo.md` marker.

The `view/` modules, their CSS comments and their tests followed, with
`tests/test_uscita_deck.py` renamed `tests/test_deck_exit.py`. The chat followed: `acp.py`,
`serve.py`, `chat.html` (identifiers, element ids, classes, title) and its
tests, with the same routes, events and JSON. Then `canon.py`,
`kb_domain.py`, `kb_profile.py` and their tests: `canon.py` still had an Italian
command line (`distanza --da`), missed by `english-only`, which now lists
`canon.py log|distance --from`; `kb_profile.py`'s JSON values are English.

## Interface batch for the next minor version

Done on 2026-11-29 on `main`, decided by the custodian: the `sources.py` fields
`ciclo`, `obiettivo`, `sintesi`, `decidere` and the plan checks
`_check_direzione`, `_check_obiettivi`, `_check_legenda`, `_check_ricorrenze`
are English, with the prescription `english-view-api`,
which also carries the `canon.py` command line. Known consumers: `salute`'s
`build_presentazioni.py` (`row.obiettivo`) and the plan contract tests of
`salute` and `nixos`, which read `main` and were told at once. The work group
receives it with `v0.9.0`, a minor version; its coordinator is asked first
which of its repositories import these names. It answered the same day: only
`nixos-lavoro`'s plan tests use the checks (`_check_direzione`,
`_check_legenda`, `_check_ricorrenze`); `bi`, `baserow`, `abbinatore` and
`danea-auto` import nothing, and no script launches `canon.py` (`danea-auto`
only allows `python ~/method/o3/canon.py *`, which still matches).

With `danea-auto` on `v0.8.1` too, all nine adopters had adopted `english-only`
and `published-canon-in-readme`, and both were closed on 2026-11-29.

`v0.9.0` was tagged on `7bf8cbc` the same evening, with the custodian's
authorization, once the four home adopters had adopted `english-view-api`;
the work group adopted it from the tag the same night, `danea-auto` included,
and `english-view-api` was closed: no prescription of the translation remains
open.

## Internal code, as patches

No adopter action. Measured on 2026-11-29 by counting Italian identifiers and
lines per file, largest first:

- The Italian text embedded in the deck's illustrations
  (`presentation/assets/*.png`).

Translate one module with its tests per commit; preserve behavior and the
language-specific view labels for adopters. Update `fails_if` in
`o3/commit_gate.toml` with any audit message it matches.

## Checks

After each coherent batch: the test suite, `kb_tools.py audit`,
`view/build.py --check`, the commit gate, and the rescan for Italian lines and
identifiers. Keep the adoption prescription accurate as interfaces change.
Do not modify adopter repositories from here; their `/method` reviews apply
the prescription under their own authorization.
