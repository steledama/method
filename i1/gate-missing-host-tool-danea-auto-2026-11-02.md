---
cycle: runtime
---

# Signal: a gate check without its host tool stops every commit

Date: 2026-11-02 · Source: forwarding by the `danea-auto` session on `deck` through
the session channel at the custodian's request; `danea-auto` `9839b98` read on `origin`.

## Signal

`danea-auto` declared a PowerShell check, `o3/tools/verifica_commit.ps1`, in
`o3/commit_gate.toml` without `quando`. PowerShell was unavailable on `deck`,
so `o3/commit_gate.py prima` reported unavailable and FAILED (lines 96–98): the
gate stopped even a documentation-only commit in `i1/`, outside the check's
scope. A missing formatter was skipped instead (lines 82–83). These are the
historical configuration and command spellings.

The custodian chose to restrict the check to surfaces it verifies (`9839b98`):
`*.ahk`, `kb/*` and `o3/*`. Because `quando` accepted one glob, the profile
repeated the same entry three times.

## Questions to evaluate

- Failure for a missing check is intentional: a check must not silently pass.
  Whether always declaring `when` for platform-tool checks is sufficient, or
  the gate should distinguish «absent but not due» from «absent and due».
- A single glob in `when` forces duplicate entries for checks covering multiple
  surfaces.
- The message also says the gate reads `git status`, not the index. In the
  canonical `/commit` skill the gate runs before staging, so this is consistent.
  `danea-auto` instead says its `verifica_commit.ps1` reads the index and must
  run after staging: a local order to check, not a canon defect.

So far this is one case, on a host the repository was not designed for.
