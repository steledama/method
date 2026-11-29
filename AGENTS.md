# AGENTS.md

Agent-agnostic wrapper for this repository.

The root exposes the `i1/`–`i3/` and `o1/`–`o3/` collections, each with its
own index, `kb/` with its catalog `kb/kb.md`, `presentation/` (the deck),
`view/` (generated views, not versioned), and the `goal.md` and `world.md`
registers. The dashboard is `o1/plan.md` with the relevant threads in `i3/`.

Reading order at the start of a session:

1. `README.md` — the compass
2. `CLAUDE.md`
3. the relevant node in `kb/`

The operating rules live in `CLAUDE.md`; this file does not duplicate them.
