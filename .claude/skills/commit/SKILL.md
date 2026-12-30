---
description: Creates, verifies and publishes a git commit of the repository following its conventions, its gate and its local profile
user-invocable: true
---

Creates a git commit following the conventions of the repository. This is
the canonical protocol, shared by every repository that adopts the method:
what is the repository's own lives in its **profile**, `o3/skills/commit.md`,
read before acting. It is a base (`<canon>/kb/skill-composition.md`): from the
working tree to a verified and published commit. The deterministic part is
the canon's tool `commit_gate.py`, with the repository's profile
`o3/commit_gate.toml` (formatters and checks); the judgment stays here.

## Profile

Read `o3/skills/commit.md` when it exists, under the contract of
`<canon>/kb/skill.md`, «Canonical protocol and local profile» (canon root,
precedence, adds without removing). Its sections:

- **canon root**: written `<canon>` below;
- **checks before the gate**: the repository's judgments and regenerations
  that come before step 1 of the procedure, each with its trigger;
- **after the formatter**: semantic checks on what the formatters changed;
- **publication**: what the push publishes besides the branch, for the
  report;
- **domain constraints**: what this repository never commits or always
  declares.

## Pre-commit: checks and limits of the delegation

Read `autonomy.md`, the current request and the operational authorizations.
The necessary checks and the relevant updates already delegated are carried
out without a new confirmation. Ask only for changes of purposes, territory or
delegation, unauthorized acts or decisive uncertainties the sources cannot
resolve. A suspended point does not block independent and verifiable changes.

**0. Canon up to date** — The gate is a tool of the canon, and a stale canon
judges by rules that no longer hold. In an adopter whose `/method` profile
declares `main` mode, `git fetch` the `<canon>` checkout first; if it is behind
`origin` and its working tree is clean, `git pull --ff-only` it. A dirty canon
tree means a `method` session is working there: do not pull, run the gate anyway
and say in the report that the canon was behind. In `tag` mode leave the
checkout where it is.

**1. Deterministic checks** — The gate runs them at step 3 of the procedure.
Resolve within the mandate what it reports; do not start `kb review` implicitly.

**1b. The profile's checks** — Carry out the checks before the gate that
the profile declares, when their trigger applies.

**2. Thread in i3/** — If the change alters a verdict, update in place the
relevant thread within the current delegation (`<canon>/kb/verdict.md`). Create a
thread only for a live tension against an objective. If one closes, remove file
and index entry after keeping any hypothesis safeguards; a file with a current
cursor or contract stays. Plain maintenance requires no ritual update.

**3. The two checks of the evaluation cycle (i2/i3)** — Checks to carry out;
any decisions follow the limit of the delegation.

- **i2 — are the views still true?** The gate checks the contracts between the
  sources: an error is corrected in the sources, and `view/` never enters the
  commit. Judgment stays on what the build does not cover: a synthesis (`i2/`)
  whose _meaning_ has changed must be rethought, not just re-derived.
- **i3 — does the verdict change?** Does what changed alter the verdict on an
  open thread, or rest on an assumption worth writing down? Think of a rename or
  a refactor that breaks a downstream consumer. If the verdict changes, does it
  propagate to `o1/plan.md`/`o2/` (signal it as a handoff for `/exec plan`,
  without performing it here), to the pointers to the signals of `goal.md`, or
  to the Goal itself (a goal-formation thread)?

Once the pre-checks are resolved (or skipped), proceed with the commit:

1. Read the state: `git status`, `git diff`, `git diff --cached` and
   `git log --oneline -5` for the style of the recent messages.

2. Compare `git status` with the change **before the gate**, which formats
   the changed files. A modified or untracked file that does not belong to it,
   from another session or a leftover, stops the commit: do not include it, do
   not format it and report it.

3. Run `python3 <canon>/o3/commit_gate.py before --scope <files of the change>`
   (files, globs or directories; without `--scope` it takes the whole working
   tree): it formats the files and runs the checks of the profile, each only
   when due. Exit 3 means files outside the scope, and nothing was formatted. A
   failed check stops the commit until it is corrected; a missing formatter is
   reported and skipped. Without `o3/commit_gate.toml` the gate checks only
   scope, fingerprint and trailers: run by hand the checks the repository's
   `CLAUDE.md` asks, such as the KB audit and the view check, and report them.
   Then the profile's checks after the formatter, if any; a correction repeats
   the gate. Right before staging run `python3 <canon>/o3/commit_gate.py check`:
   with 3 a file changed or appeared after the gate, and the commit stops. Then
   stage, also in full (`git add -A`).

4. Write a concise commit message:
   - Use conventional commits: `type(scope): description`
   - Common types: `feat`, `fix`, `refactor`, `docs`, `chore`
   - Scope: area or node, e.g. `docs(kb)`, `docs(tasks)`, `refactor(root)`
   - One line, under 72 characters, in the language the repository's
     `CLAUDE.md` sets for its history, English if it says nothing; type,
     scope and trailers stay in English
   - Focused on the operational why of the change

   Exception: a commit that closes a round of `eval` or `exec` has the subject
   `docs(cycle): …` and carries the `Outcomes:` trailer and, if `exec plan` ran,
   `Next:`, in the form those skills give. A round without changed files is
   committed anyway, with `--allow-empty` (`<canon>/kb/skill.md`).

   Every commit declares who decided it (cf. `<canon>/kb/consent.md`, deferred
   consent):

   - `Autonomy: agreed` if the custodian decided or ratified the concrete
     change, even leaving the way explicitly to the agent; `Autonomy: agent`
     if the agent decided it within a delegation, even with the custodian
     present in chat. Starting the cycle does not ratify its decisions in
     advance. In mixed commits split the decisions when possible; otherwise
     use `agent` and declare the relevant reasons;
   - only with `Autonomy: agent`, `Impact: low|medium|high` and at least one
     `Impact-reason:` saying what determined the level: the criterion of the
     register and the file or section that triggered it, or `judgment:`
     followed by the reason when the agent raised the level. Judgment raises,
     it does not lower. With several reasons the trailer is repeated and the
     highest level counts. A `high` commit carries the proposal, not the act:
     the message names the file where it lives.

   All the trailers stay in the **last paragraph** of the message, together:
   an empty line between them hides them from `%(trailers)`.

5. Create the commit with the prepared message:

   ```
   git commit -m "description of the commit" -m "Autonomy: agreed"
   git commit -m "docs(cycle): description of the round" -m "Outcomes: perceive=empty interpret=matter compare=matter
   Autonomy: agent
   Impact: medium
   Impact-reason: delegated-cycle (autonomy.md, verdict corrected on a verified source)"
   ```

6. Run `python3 <canon>/o3/commit_gate.py after`: it checks the trailers of the
   last commit. An error is corrected with `git commit --amend` before the push;
   after it, it is declared.

7. If `CLAUDE.md` authorizes it, run `git push` of the current branch to
   `origin` and report SHA, outcome and what the profile says the push
   publishes; without the authorization the commit stays local and the report
   says so. If the push is refused, stop and report.

IMPORTANT:

- do NOT use `--no-verify`
- do NOT amend commits already published without an explicit request: amend
  corrects only the local commit not yet pushed (`git log @{u}..HEAD` lists
  it)
- do NOT `push --force` nor push other branches without an explicit request
- do NOT commit files with secrets (`.env`)
- do NOT automatically add attribution or co-authorship trailers referring to
  models, vendors or harnesses. Add them only at the user's explicit request.
