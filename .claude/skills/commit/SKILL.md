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

**0. Canon up to date** — The gate runs the canon's tools, so a stale canon
judges the commit by rules that no longer hold: a commit to `method` from
another host can land while this session is open. In an adopter whose `/method`
profile declares `main` mode, `git fetch` the `<canon>` checkout first; if it
is behind `origin` and its working tree is clean, `git pull --ff-only` it. A
dirty canon tree means a `method` session is working there: do not pull, run
the gate anyway and say in the report that the canon was behind. In `tag` mode
the checkout moves only after a review: leave it. In the canon itself the
repository's own pull before the commit covers it (its `CLAUDE.md`, «Remote
pull»).

**1. Deterministic checks** — Formatters, KB audit when `kb/` changes
(frontmatter, `Connections:`, links and catalog), view check and tests are run
by the gate at step 3 of the procedure. Resolve within the mandate what it
reports; do not start `kb review` implicitly, the deep semantic review kept
apart from the ordinary gate.

**1b. The profile's checks** — Carry out the checks before the gate that
the profile declares, when their trigger applies.

**2. Thread in i3/** — If the change alters a verdict, update in place the
relevant thread within the current delegation: current state and reason, not a
log. Create a thread only for a live tension against an objective. If it
closes, remove file and index entry after keeping any hypothesis safeguards;
current cursors and contracts stay. Ask the custodian only when the change
goes beyond the limit of the delegation. Plain maintenance requires no ritual
update of the thread.

**3. The two checks of the evaluation cycle (i2/i3)** — Checks to carry out;
any decisions follow the limit of the delegation.

- **i2 — are the views still true?** It is not a question of judgment: the
  gate runs the build check (`python3 <canon>/o3/view/build.py --check`, with `--root .` in an adopter). Contracts
  between the sources and the watertight compartment must pass; an error is
  corrected in the sources before the commit. The output does not enter the
  commit: `view/` is ignored by git and the host rebuilds the published view
  from the commit (cf. `<canon>/kb/view.md`, «Freshness»). Judgment stays only on what
  the build does not cover: a synthesis artifact (`i2/`) whose _meaning_ has
  changed must be rethought, not just re-derived — it is the safeguard of
  cognitive fidelity (an assumption that changes meaning without being
  re-evaluated explodes later).
- **i3 — does the verdict change?** Does what changed alter the verdict on an
  open thread with respect to the objectives, or rest on an assumption worth
  writing down? If so, it is time to update the thread file in `i3/` (point
  2). The typical case: a rename or a refactor that breaks a downstream
  consumer — the question «is it fine?» catches it before the commit. If the
  verdict changes, also check: _does it propagate to `o1/plan.md`/`o2/`
  (priorities, dependencies, new tasks: the outcome signals them as a handoff
  for `/exec plan`, without performing them here), to the pointers to the
  signals of `goal.md` (coverage to keep, without copying the state) or to the
  Goal itself (goal-formation thread, not a verdict on a known goal)?_

Once the pre-checks are resolved (or skipped), proceed with the commit:

1. Read the state: `git status`, `git diff`, `git diff --cached` and
   `git log --oneline -5` for the style of the recent messages.

2. Compare `git status` with the change **before the gate**, which formats
   the changed files: every modified or untracked file must belong to it. A
   foreign file, from another session or a leftover, stops the commit: do not
   include it, do not format it and report it.

3. Run `python3 <canon>/o3/commit_gate.py before --scope <files of the change>`: it
   repeats the comparison before writing (exit 3 if it finds files outside the
   scope, without formatting anything), formats the files and runs the checks
   of the profile, each only when due. A failed check stops the commit until
   it is corrected; a missing formatter is reported and skipped. Without
   `--scope` the gate takes the whole working tree; a scope entry can be a
   file, a glob or a directory. Without `o3/commit_gate.toml` the gate checks
   only scope, fingerprint and trailers: run by hand the checks the
   repository's `CLAUDE.md` asks, such as the KB audit and the view check, and
   report them. Then the profile's checks
   after the formatter, if any; a correction repeats the gate. Right before
   staging run `python3 <canon>/o3/commit_gate.py check`: with 3 a file changed or appeared after
   the gate, and the commit stops. Then stage, also in full (`git add -A`).

4. Write a concise commit message:
   - Use conventional commits: `type(scope): description`
   - Common types: `feat`, `fix`, `refactor`, `docs`, `chore`
   - Scope: area or node, e.g. `docs(kb)`, `docs(tasks)`, `refactor(root)`
   - One line, under 72 characters, in the language the repository's
     `CLAUDE.md` sets for its history, English if it says nothing; type,
     scope and trailers stay in English
   - Focused on the operational why of the change

   Exception: if the commit closes a round of `eval` or `exec`, the subject is
   `docs(cycle): …` and after the line comes the `Outcomes:` trailer with one
   word per invoked stage (`matter` or `empty`). A round without changed files
   is committed anyway, with `--allow-empty` (cf. `<canon>/kb/skill.md`). If the round
   invoked `exec plan`, also add `Next:` with the next task, `(confirmed)` or
   `(changed, was <task>; <cause>)`, or `none (<reason>)`, as `plan` closes
   it.

   Every commit declares who decided it (cf. `<canon>/kb/consent.md`, deferred
   consent):

   - `Autonomy: agreed` if the custodian decided or ratified the concrete
     change, even leaving the way explicitly to the agent; `Autonomy: agent`
     if the agent decided it within a delegation, even with the custodian
     present in chat. Starting the cycle does not ratify its decisions in
     advance. In mixed commits split the decisions when possible; otherwise
     use `agent` and declare the relevant reasons. A commit without the
     trailer, like the historical ones, reads as `agreed`;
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

6. Run `python3 <canon>/o3/commit_gate.py after`: it checks the trailers of the last
   commit, including the co-authorship ones that must not be added. If it
   reports an error, correct with `git commit --amend` as long as the commit
   is not published; after the push the history is not rewritten, the error is
   declared.

7. If `CLAUDE.md` authorizes it, run `git push` of the current branch to
   `origin` and report SHA, outcome and what the profile says the push
   publishes; without the authorization the commit stays local and the report
   says so. If the push is refused do not force it: stop and report.

IMPORTANT:

- do NOT use `--no-verify`
- do NOT amend commits already published without an explicit request: amend
  corrects only the local commit not yet pushed (`git log @{u}..HEAD` lists
  it)
- do NOT `push --force` nor push other branches without an explicit request
- do NOT commit files with secrets (`.env`)
- do NOT automatically add attribution or co-authorship trailers referring to
  models, vendors or harnesses. Add them only at the user's explicit request.
