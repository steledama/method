---
cycle: dev
objective: S
---

# Presentation builders assume a toolchain they do not declare

## Verdict

The signal comes from `danea-auto` (2026-10-01), the first adopter to run
`presentation/` builders on Windows. It had to change two canon points to make
them work. Both were verified in `method` code and came from the same unstated
assumption: the toolchain was that of the authors' Linux hosts.

**Encoding.** `build_lists.py` (now absorbed into `o3/view/`) called pandoc
with `text=True` and no `encoding`: Python uses the platform default, cp1252 on
Windows, and the build fails. The `danea-auto` fix, `encoding="utf-8"` in both
calls, enters the canon unchanged. It changes nothing on Linux hosts, where the
default is already UTF-8.

**reveal.js coupled to pandoc.** The build wrapper pinned `reveal.js@5.1.0`,
but pandoc writes plugin paths according to its own version. Pandoc 3.12 writes
reveal 6 paths (`dist/plugin/notes.js`); those files do not exist in 5.1.0 and
the slides stay blank. `deck` and `svezia` then had pandoc 3.7.0.2, which still
writes 5.x paths: Linux hosts did not see the problem. Updating pandoc on the
hosts alone could blank every fork's slides without changing a repo file.

Moving the pin to 6.0.2, as `danea-auto` did, would have moved the failure to
hosts with older pandoc. The remedy is `kb/view.md` («Derived implies
verified»): the build **fails instead of degrading**. Pandoc's changelog
verifies the threshold: 3.12 (2026-09-27) fixes template paths for reveal 6
(#11907), while 3.11 still writes 5 paths. The build (now `o3/view/build.py`)
reads the pandoc version and chooses `reveal.js@6.0.2` from 3.12 onward,
`reveal.js@5.1.0` below; if it cannot read the version it stops with an error.
A blank slide is a misleading view nobody notices.

Both fixes have been in the canon since 2026-10-01. With pandoc 3.7.0.2 output
is identical; the 3.12 and unreadable-version branches are tested with a mock
pandoc. Propagation closed 2026-10-02: all six adopted both fixes by copying
`build.py`, and the prescription was pruned. The first real Windows test
(`danea-auto`, pandoc 3.12) confirmed reveal.js 6.0.2 and found two further Linux
host assumptions, corrected in the canon that day: `file:` and `C:\…` links
passed the boundary as external, and views remained LF only thanks to Prettier
(now `newline="\n"` and `.gitattributes`).

The freshness gate assumed the same toolchain: different host pandoc versions
rendered different HTML from the same source, and a commit from the «wrong»
host introduced noise presented as freshness. In `method` the tension dissolved
when `view/` left Git (`9b9597f`): the gate checks without comparing output, and
the published view declares the toolchain that rendered it. Migration of
`view/` out of Git has been closed for all seven adopters since 2026-10-08
(`audit-adottanti` thread); that wait is no longer open. The risk remains for
the next template change.

## Open tensions

- The rule holds until pandoc's template changes paths again. The check stops
  only for an unreadable version: a future change would again produce blank
  slides without errors until someone updates the threshold in `build.py`.
  Checking that plugin paths actually exist would close the gap, but requires
  network access during build; do not do it until the case recurs.
- The threshold is now one release away on the home host: `deck` ran pandoc
  3.11 on 2026-11-30 (measured, after the `nixos` update of 2026-11-29), and
  `luna`, the home server that publishes the views since the move from `neve`,
  runs 3.11 too (measured 2026-12-21); `svezia` still 3.7.0.2. The next pandoc
  minor on `luna` moves its builds to the
  reveal 6 branch, so far exercised on Linux only by the mock test; the first
  real build after that update is the check to read.
