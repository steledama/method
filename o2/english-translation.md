---
summary: "Complete the English-only canon: settle the adopter-facing interface and cut a minor version for the adopters on v0.7.0, then fix the language-dependent heuristics and translate the remaining internal code, tests and deck illustrations as patches."
cycle: dev
---

# English translation

## Decision and current state

On 2026-11-29 the custodian decided that the canon is English only: no parallel
Italian translations or Italian fallbacks in code, nodes, collections or
skills. Adopters keep their own content language and use English structural
keys. The rule and key mapping are in [language](../kb/language.md); the
adoption procedure is [english-only](../o3/english-only.md). Git preserves the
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

## Before the next minor version

What an adopter on `v0.7.0` would otherwise have to adopt twice:

- Translate the public contribution channel: `.github/ISSUE_TEMPLATE/segnale.md`
  (filename, text and the `segnale` label) and
  `.github/pull_request_template.md`, updating `o2/incoming-channel.md`.
- Decide whether the prescription name `canone-pubblicato-nel-readme`, which
  adopters record in their markers, is renamed now inside `english-only` or
  kept as a frozen identifier; rename the file accordingly.
- Rename `o3/ingresso-adottante.md` (a procedure `method` runs on itself, not
  an adopter interface) with its links.
- Write the release notes in English: `english-only` as the prescription to
  adopt, the range `v0.7.0..<tag>`, and the note that internal translation
  continues as patches. Cutting the tag needs the custodian's authorization
  (`autonomy.md`, «Cases that delimit the criterion»).

## Behavior the translation broke

The translated canon exposes heuristics that read only Italian prose. They
must read both languages, since adopters keep theirs, not switch to English:

- `o3/skill_tools.py` recognizes negations, prohibitions and call verbs only
  in Italian (`ANNUNCIO_PRIMA`, `ANNUNCIO_DOPO`, `CARTELLO`,
  `VERBO_CHIAMATA`): on the English skills its audit reports no prohibitions
  and no calls, a silent false negative. Its report is also still in Italian.
- `o3/kb_tools.py terms` has Italian-only `STOPWORDS`: on the English KB the
  top candidates are words such as `without`.

Both need tests with English and Italian input before the translation of
their identifiers.

## Internal code, as patches

No adopter action. Measured on 2026-11-29 by counting Italian identifiers and
lines per file, largest first:

- `o3/skill_tools.py` (heaviest: names, docstrings, report and CLI help)
- `o3/kb_tools.py`, `o3/view/sources.py`, `o3/view/publish.py`,
  `o3/view/build.py`, `o3/view/build_pages.py`, `o3/view/build_system_image.py`
- `o3/chat/acp.py`, `o3/chat/serve.py`, `o3/chat/chat.html` (identifiers,
  comments and the page title)
- `o3/canon.py`, `o3/kb_domain.py`, `o3/kb_profile.py`, `o3/view/group.py`
- `o3/view/assets/page.css` and `deck.css` comments; `pyproject.toml`
  description and comments (and whether `RUF001` still needs its reason);
  `.gitignore` and `.gitattributes` comments
- `tests/`: module docstrings, test names and fixtures in most files;
  rename `tests/test_uscita_deck.py`. Fixtures that check Italian labels or
  Italian adopter content stay Italian on purpose.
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
