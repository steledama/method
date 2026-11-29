---
summary: "Complete the English-only canon: translate the collections, registers, operational rules and remaining code, including collection item filenames; verify the tools and adopter prescription."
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

README, the KB and its catalog, the deck text and the canonical cycle, commit,
eval, exec, kb and method skills are in English. Italian twin files and the
translation checker were removed. Structural keys and tool entry points were
renamed to English without Italian fallbacks. The prescription was sent to the
`nixos`, `salute`, `economia` and `sdr` sessions; their adoption remains their
own responsibility and must be verified against the prescription's criterion.
The operating rules (`CLAUDE.md`, `AGENTS.md`, `autonomy.md`), `goal.md` and
`world.md` are also in English. The audit report and its gate pattern are in
English; other internal identifiers and code messages still need translation.
The published-canon and adopter-entry runbooks are translated; their filenames
remain to be migrated, with the published-canon adoption marker kept consistent.
The plan, task titles, and the i1, i2, i3 and o2 indexes are in English; item
contents and filenames still need translation. The o3 index and the incoming
channel, group memory and skill streamlining tasks and filenames are also in
English; references to those files have been updated. The canonical skills,
coordinator chat and English translation task filenames are English as well,
and the first two task bodies have been translated. All current i3 threads and
their filenames are in English, with references updated. The remaining i1
captures and filenames are in English; consumed captures were removed with
their history preserved in Git.
All current i2 syntheses and filenames are in English, including the adopter
KB classification and hypothesis-safeguard test; references are updated.
All current o2 task bodies and filenames are in English.

## Remaining work

- Translate the `i1/`–`o3/` collections; rename collection item files in English and
  update their links and consumers together.
- Translate remaining internal code identifiers, messages and comments,
  particularly `kb_tools.py`, `sources.py`, the `build*.py` tools,
  `publish.py`, `skill_tools.py` and chat. Update `fails_if` in
  `o3/commit_gate.toml` along with audit messages, and preserve the behavior
  and language-specific view labels for adopters.
- `kb_tools.py` audit, migration, term and backlink JSON fields now use English;
  local consumers must follow the mapping in the adoption prescription.
- View source-contract, build and publishing diagnostics are in English;
  other internal identifiers and comments in those modules still need work.
- The ACP trial client is `o3/chat/trial_acp.py` with English inputs and log;
  the interactive chat routes and event protocol are English. Internal names
  and comments in the interactive implementation still need translation.
- Translate or replace the Italian text embedded in the deck's illustrations.
- Check the repository's links, generators, tests and commit gate after each
  coherent batch; keep the adoption prescription accurate as interfaces change.

The filenames and links are part of the migration, not a reason to retain
parallel spellings. Do not modify adopter repositories from here; their
`/method` reviews apply the prescription under their own authorization.
