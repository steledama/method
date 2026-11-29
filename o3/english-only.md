---
cycle: runtime
---

# English only

The canon is written in English only, with no Italian fallback in its tools
(`kb/language.md`). Every structural key the tools parse is English in every
adopting repository, while the labels of the views follow the language the
repository declares. The old spellings are no longer read: an adopter that
has not adopted this prescription fails the canon's checks until it does.

## Adoption in the adopter

1. Rename the keys listed in `kb/language.md`, «Structural keys»: node
   frontmatter and footer, collection frontmatter, plan sections and columns,
   recurrence columns and values, `by` for terms imposed by the World,
   register sections, `project.py` fields, the `commit_gate.toml` and
   `deadlines.toml` profiles, ISO dates in `## Deadlines`.
2. Add `## Direction` to the plan if missing: it is now mandatory.
3. Replace the old tool names and command lines wherever the repository
   launches them: skills, `CLAUDE.md`, `AGENTS.md`, local tools, services
   and host configuration (`serve.py --group/--instance`, `/_status`,
   `commit_gate.py before|check|after`, `prescriptions.py check|close`,
   `adopters.py status`, `canon.py log|distance --from`, was
   `canon.py log|distanza --da`). Search the repository rather than relying
   on this list.
4. Use the English commit trailers from the next commit on: `Autonomy`,
   `Impact`, `Impact-reason`, `Outcomes`, `Next`, with their English values,
   and `docs(cycle)` for the round commit.
5. Rename the marker `i3/allineamento-metodo.md` to `i3/method-alignment.md`
   if not done yet, and record the adoption in it according to `/method`.
   In the marker, rename the entry `canone-pubblicato-nel-readme` to
   `published-canon-in-readme`, keeping its adoption SHA: the prescription
   is now `o3/published-canon-in-readme.md`.
6. Check with the canon's tools: `kb_tools.py --root . audit`,
   `view/build.py --root . --check`, `deadlines.py`, `commit_gate.py after`.
7. If local scripts consume `kb_tools.py` JSON, update the renamed fields:
   audit `connessioni_count` → `connections_count`, migration `connessioni` →
   `connections`, term candidates `termine`/`file`/`occorrenze` →
   `term`/`files`/`occurrences`, and node/backlink entries `nodo`/`backlink` →
   `node`/`backlinks` (the `backlinks` command changes `nodo` to `node`).
8. If using the ACP trial client, replace `o3/chat/prova_acp.py` with
   `o3/chat/trial_acp.py`, environment variable `ADATTATORE` with `ADAPTER`,
   and prompt fields `testo`/`rifiuta`/`modo` with `text`/`reject`/`mode`.
   JSON Lines log fields and event names are English as well.
9. If integrating with the interactive chat, migrate its routes from
   `/sessioni` to `/sessions` and the suffixes `eventi`, `permesso`, `modo`,
   `annulla`, `chiudi` to `events`, `permission`, `mode`, `cancel`, `close`;
   event cursor `da` becomes `from`. Request and event fields use `text`,
   `mode`, `modes`, `kind`, `error`, `instance`, `closed` and `reason`;
   event names use `opened`, `user`, `permission`, `permission-closed`,
   `turn-finished`, `closed`. Adapter overrides use `ADAPTER_<HARNESS>`.

## Adoption criterion

The prescription is adopted when the marker `i3/method-alignment.md` has an
entry that names `english-only` as adopted, with the SHA of the adoption
commit, and the canon's checks pass on the repository. The check is
`python3 o3/prescriptions.py check english-only`.

This prescription authorizes no act on other people's repositories: each
adopter's `/method` adopts it.
