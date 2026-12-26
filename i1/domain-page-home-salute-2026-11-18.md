---
cycle: runtime
---

# Signal: a top-level domain page has no place on the canonical home

Date: 2026-11-18 · Source: forwarding by the `salute` session on `deck` through
the session channel at the custodian's request; `salute` `ba52e68` cited in the forwarding.

## Signal

The `salute` domain builder writes `view/cruscotto.html`, the body–mind
dashboard. It reads only the i1 register and since November 18 places
meditation, sleep and HRV on the same timeline. According to the forwarding,
it and the presentation are the most-used view pages.

The canonical home (`o3/view/build_system_image.py`, `render`) links only the
deck as a separate entry (`deck-link` → `presentation.html`). The only local
hook was `DESCRIZIONI` in `project.py`. The dashboard link therefore ended up
in the i2 card description even though the dashboard is not an i2 reading. The
custodian could no longer find the link from the home page. The workaround in
`ba52e68` places it in bold at the start of the i2 card and in the slides.

## Session proposal

An optional field in `project.py`, for example
`PAGINE_HOME: list[tuple[str, str]]`, rendered by home as separate entries beside
«Presentation» with the same `deck-link` class. Existing canonical invariants
apply. The domain builder writes the page in the output directory. `check_closed`
(`o3/view/sources.py`) fails if the target is missing or leaves `view/`. If the
field is absent, other adopters do not change. The field names above describe
the original proposal, not the current structural keys.

## Check across other adopters

Read `origin/main` for `nixos`, `economia`, `salute` (local) and `bi`,
`baserow`, `abbinatore` (on `svezia`). `danea-auto` was not read.

- Only `salute` has a top-level domain page in the view, and only `salute` puts
  a link in `DESCRIZIONI`.
- `economia` writes multiple pages (`o3/view/deck.py`), but they are subdecks
  inside `presentation/` reached from the deck. They concern the forwarding's
  other candidate (nested presentations, then a declared divergence in
  `salute`'s `i3/allineamento-metodo.md`), not this one.
- `nixos`, `bi`, `baserow` and `abbinatore` have no domain builders.

## Questions for evaluation

- Whether the case is general: so far there is one case only.
- The field's name and shape, and whether home should distinguish the account
  (deck) from operational pages.
- Whether a declared `project.py` hook is appropriate, or listing top-level
  pages the domain builder declares it writes is enough.

Follow-up: on 2026-11-29 the custodian chose a shared contract for subdecks
with local navigation; the home link for domain pages awaits a second case. The
contract lives in [presentation](../kb/presentation.md).

Reopened on 2026-12-26 by the `nixos` session at the custodian's request: they
could not find the dashboard again, this time from the group home, whose tile
had no hook for a link. It is the same repository and page, so not a second
case; the custodian decided to stop waiting. The canon now has `HOME_PAGES` in
`project.py`, rendered on the home and on the group tile. `salute` still has to
declare its page and drop the link from `DESCRIPTIONS`.
