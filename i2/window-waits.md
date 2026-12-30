---
cycle: runtime
---

# The window-wait marker has never been exercised

Since 2026-08-22 the canon (`kb/plan.md`, since 2026-12-29 `kb/wait.md`) has
distinguished three wait behaviors: flat, costly and **windowed**, which does
not become costlier but can close an option. To make it visible the dependency
marker carries `!` (`w2!`): perishable, not urgent. The thread safeguarding it
closed in the `5ea8204` pruning on 2026-10-02 and the rule remained in the node,
which is mature for its other functions. The expected verification did not
remain: the first real case exercising the marker.

## Measurement

On 2026-10-05, in the `o1/plan.md` history of seven adopters, no commit
introduced a marker of the form `w<n>!` or `p<n>!` (search `git log
-G'[wp][0-9]+!'`). In six weeks the marker never appeared. The same search on
2026-12-30 finds none in `method`, `nixos`, `economia`, `salute` and `sdr`
either; the work adopters were not read again.

## Possible readings

- Current domains have no window waits without a date and without an action on
  the agenda: the rule is correct and simply rare, as the node anticipates.
- Window waits exist, but plan authors do not recognize them: they end up in
  deadlines with an invented date, or without a safeguard.

The count does not distinguish the readings. Rereading adopters' open `w<n>`
dependencies would distinguish them by asking for each whether its closing date
is calculable and what remains if the option closes. `economia` is the natural
candidate: counterparties and expiry belong to its domain.

## What depends on it

The maturity of `kb/wait.md` says nothing about «Window waits», which the node
itself declares a hypothesis. Until a real case appears, the perishable/urgent
distinction is an inscribed hypothesis, not a rule proven under pressure. Review
depended on the `/adottanti` audit, retired on 2026-11-23, or on an i1 signal
from an adopter encountering a window.
