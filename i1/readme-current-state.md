---
cycle: runtime
---

# Signal: current state also lives in the README

Date: 2026-10-09 · Source: bootstrap reading on `origin` of `crm` (`cc0500b`)
and `baserow` (`305de15`), `revisione-bootstrap-adottante` review.

## Signal

The `crm` README has a «Status» section: Twenty pilot outcome, runtime tested
on `svezia`, RPO, the next increment and what remains downstream. `baserow`
has one with current version, update date, nightly backup start and task closing
condition. In both, the facts already have a home: plan, `i3/` threads, `i1/`
captures or `world.md`.

`goal-senza-fotografia` removed current state from Goal; the README contract in
`kb/readme.md` asks it to point to sources without duplicating them, but does
not name work state. At the time both sections agreed with sources: the `crm`
next increment was the first plan row. No build check compares them to sources.

## Context

Two of seven cases, both in the group whose READMEs share a structure (`crm` and
`baserow` share repository map and Method sections). The other five point to
state without repeating it. Whether the section serves a distinct reader, such
as someone opening GitHub without the home, was not checked.

## Question for the method

Whether current README state is a snapshot to treat like Goal's, or legitimate
orientation for a reader who does not open the plan.
