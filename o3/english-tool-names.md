---
ciclo: runtime
---

# English tool names

With the first batch of the translation, the tools of the canon take English
file names (`o2/traduzione-inglese.md`, «Nomi dei file»):

- `adottanti.py` → `adopters.py`
- `canone.py` → `canon.py`
- `prescrizioni.py` → `prescriptions.py`
- `scadenze.py` → `deadlines.py`, with the local profile `o3/scadenze.toml` →
  `o3/deadlines.toml`
- `traduzioni.py` → `translations.py`
- `ultimo_giro.py` → `last_round.py`
- `view/radice.py` → `view/repo_root.py`, internal to the builders

The marker takes its English name too: `i3/allineamento-metodo.md` →
`i3/method-alignment.md`.

The old names stay as transitional shims that forward to the new ones, and the
tools still read the old marker and profile names, so nothing breaks before
the adoption. The shims are removed when every adopter has adopted this
prescription.

## Adoption in the adopter

1. Replace the old script names wherever the repository launches them: skills,
   `CLAUDE.md`, `AGENTS.md`, local tools, services and host configuration.
   Search the repository rather than relying on this list.
2. Rename `o3/scadenze.toml` to `o3/deadlines.toml`, if present.
3. Rename the marker `i3/allineamento-metodo.md` to `i3/method-alignment.md`
   and update the references to it, then record the adoption in it according
   to `/method`.

## Adoption criterion

The prescription is adopted when the marker `i3/method-alignment.md` has an
entry that names `english-tool-names` as adopted, with the SHA of the
adoption commit, and the repository no longer launches the old names. The
check is `python3 o3/prescriptions.py verifica english-tool-names`.

This prescription authorizes no act on other people's repositories: each
adopter's `/method` adopts it.
