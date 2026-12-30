---
description: Review an adopting repository's drift against method commits.
user-invocable: true
---

# method

Run this skill from the root of a repository that adopts `method`. This is
the canonical protocol; the adopter's part lives in its profile,
`o3/skills/method.md`, read first under the contract of the canon's
`kb/skill.md`, «Canonical protocol and local profile». Its sections:

- **canon root**: where the `method` checkout is, when not through the
  `method/` symlink (step 1);
- **version**: how the repository adopts the canon (step 1): `mode: main`,
  dogfooding on `main` through the symlink, or `mode: tag`, adoption at a
  version; for `tag`, who moves the checkout: `self`, or the coordinator that
  moves a shared checkout, named by its repository;
- **surfaces**: what step 4 checks besides the common list;
- **to preserve**: local formatters, tools, sources of truth and checklists
  that an adoption must not overwrite;
- **verification**: the commands to run after applying, beyond the audit.

A profile adds surfaces and checks and declares the version mode; it does
not change the marker protocol.

Two files beside this one hold the cases most reviews do not meet. Read the one
that is due in full, before the step it changes:

- `tag.md`: the version mode is `tag`, declared by the profile or inferred
  (step 1);
- `first-marker.md`: `i3/method-alignment.md` does not exist, or a marker with
  a former name is found (step 2).

The review compares the evolution of the method with the current local state.
It is not a mechanical diff between repositories: methodological nodes normally
arrive through a symlink, while README, CLAUDE, AGENTS, root registers, skills
and tools are local forks that require judgment.

## Boundaries

- Do not modify other adopting repositories.
- Do not replace `/exec plan`: this skill assesses the adopter–method relation;
  future work belongs in the local `o1/plan.md` and `o2/`.
- Do not automatically apply editorial or domain differences.
- Do not certify host configurations outside the repositories.
- Do not use a date as a cursor: the cursor is always a full `method` SHA.

## Versioned marker

The marker lives in the adopter's `i3/method-alignment.md`: machine-readable
cursor and verdict in one file, updated in place with the current state, not a
log. Its frontmatter has `cycle: dev`, `objective: S`, `method_commit` with the
full method SHA, `reviewed_at` and `status`; the body keeps the intentional adaptations and the
limits.

Allowed `status` values:

- `aligned`: every relevant change in the interval **and every open
  prescription in method's `o3/`** is already satisfied, applied, preserved as
  an intentional divergence or tracked in a local task;
- `action-required`: intermediate report; `method_commit` must remain at the
  previous reviewed commit.

Keep the marker even when it is `aligned` and no tensions remain: the cursor
and contract are needed for the next review. Closing ordinary threads does not
authorize its removal (the canon's `kb/verdict.md`). Intentional adaptations
identify the surface, the reason and, where useful, the method commit behind the
decision. The per-commit table is session output (step 6), never a section of
the marker. Remove a divergence from the ledger when it is absorbed: review
history lives in Git.

## Procedure

### 1. Locate the method repository

Resolve the checkout through the local `method/` symlink, which normally points
to the repository's `kb/` directory:

```bash
method_kb="$(readlink -f method)"
method_repo="$(git -C "$method_kb" rev-parse --show-toplevel)"
git -C "$method_repo" status --short
git -C "$method_repo" log -1 --format='%H %ad %s' --date=short
```

Then fix the **target**, the canon commit the review goes up to, by the
profile's version mode (`kb/method-development.md`, «Versions»). Without the
profile's version, infer it and say so in the report: a detached `HEAD` exactly
on a `v*` tag is `tag` moved by `self`, the branch `main` is `main`.

- **`main`**: if clean, `git -C "$method_repo" pull --ff-only`; the target is
  `HEAD`. If the checkout is dirty or diverges from `origin`, review `HEAD` and
  state the limitation, including uncommitted changes outside the interval.
- **`tag`**: read `tag.md`, which sets the target.

Fetching and pulling bring the canon and its prescriptions but apply nothing:
adoption remains subject to this skill's confirmation gate. Never merge, rebase
or force the checkout.

### 2. Determine the interval

Read `method_commit` from `i3/method-alignment.md` and verify:

```bash
git -C "$method_repo" cat-file -e "<SHA>^{commit}"
git -C "$method_repo" merge-base --is-ancestor "<SHA>" "<target>"
git -C "$method_repo" log --reverse --format='%H%x09%ad%x09%s' \
  --date=short "<SHA>..<target>"
```

For each relevant commit, use `git show --stat --oneline <SHA>` and
`git show --format=fuller <SHA> -- <path>` only for the paths needed. Read the
canon's files as they are at the target, `git show "<target>:<path>"`.

If the marker does not exist, or only one with a former name does, do not invent
a baseline: read `first-marker.md`.

### 3. Reread open prescriptions

A prescription opened before the cursor and still open falls outside the
interval. Every round, read `## Contents` in method's `o3/prescriptions.md` and
open each listed prescription:

```bash
git -C "$method_repo" show "<target>:o3/prescriptions.md" | sed -n '/^## Contents/,$p'
```

Open each prescription at the target too, `git show "<target>:o3/<name>.md"`.

For each, check **the adopter's files**, not the marker or previous review
history, for relevance and adoption. The prescription says what to look for
and where; a targeted `rg` on those surfaces usually suffices. Do not flag
again a prescription recorded in the ledger as an intentional divergence.
Include prescriptions in the step 6 table, replacing the `Commit` column with
the file name (`o3/<name>.md`), and classify them using the same outcomes as
step 5.

### 4. Check the surfaces

Compare commits in the interval with the current local state:

- `README.md`, `CLAUDE.md`, `AGENTS.md`;
- dashboard and entry points (`o1/plan.md`, `i3/` threads, `kb/kb.md`,
  `goal.md` and `world.md` registers, `i1/`–`o3/` collections,
  `presentation/`, `view/`);
- local references to shared methodological nodes;
- `.claude/skills/` and `.codex/skills/`: a wrapper names a protocol that
  still exists and keeps its canonical description; a profile in
  `o3/skills/` uses only the sections its protocol names and adds without
  removing. A skill still forked needs judgment, as before the canon;
- forked tools in `o3/`;
- applicable structural conventions;
- intentional adaptations already recorded.

Use targeted searches (`rg`) and individual file diffs. Do not blindly copy
canonical text into a fork: preserve what the profile lists, and local
formatters, commands, sources of truth and domain checklists.

### 5. Classify each change

Assign every change and open prescription one outcome:

- `already-satisfied`: the local state already implements the change;
- `direct`: apply without domain reinterpretation;
- `adaptation`: the principle is relevant, the local form needs a decision;
- `not-relevant`: the change concerns only `method` or another domain;
- `intentional-divergence`: preserve and record the local difference;
- `local-task`: relevant, but not to be completed in this session.

A commit can yield multiple rows when surfaces have different outcomes. Nodes
shared through the symlink are `already-satisfied` unless local references are
stale.

### 6. Present and apply

Before making changes, present a concise table in the conversation with commit
or prescription, change, outcome and local action. Keep it in the final session
summary, **not in `i3/method-alignment.md`**.

Apply direct changes only after explicit confirmation. For adaptations, propose
the local form and wait for confirmation. If an item remains future work,
create or update a task in the adopter and hand it off to `/exec plan` for
inclusion in the plan.

### 7. Close the review

The marker may advance to the target commit only when every relevant item, whether
a commit in the interval or an open prescription, is:

- applied;
- already satisfied;
- recorded as an intentional divergence; or
- assigned to an existing local task linked in the session summary.

Update `i3/method-alignment.md` in place, keeping only the current state:
`method_commit` is the target's full SHA (`git rev-parse "<target>^{commit}"`).
If a relevant item lacks one of these resolutions, set
`status: action-required` and leave `method_commit` unchanged. In `tag` mode,
close as `tag.md` says.

Run the verification the profile declares before reporting. Report the version
mode and whether it was inferred, the interval reviewed, open prescriptions and
their outcomes, counts by outcome, changed files, local tasks created or
updated, the new marker or why it stayed put, and the explicit limit on
unverified host configurations.
