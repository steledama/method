# `/method` without a current marker

Support of [method](SKILL.md), read at step 2 when `i3/method-alignment.md` does
not exist or a marker with a former name is found.

**A former marker.** Read `i3/allineamento-metodo.md`, or a root
`method-review.md` or `method.md`, as the marker, and move it to
`i3/method-alignment.md` as part of closing the review, not as a separate item.

**No marker.** Do not silently invent a baseline. Reconstruct the last
verifiable alignment from local and method history, propose the initial SHA to
the user and create the marker only after confirmation. A local commit with the
same subject or timestamp is a clue, not sufficient evidence by itself.

**Form.** The marker lives in `i3/`, not in the root, where a name similar to the
`method` symlink would mislead. It has `cycle: dev` because the relation to
`method` concerns the adopter's artifact, not the runtime World it manages, and
`objective: S` because it is measured against the development Goal:

```markdown
---
cycle: dev
method_commit: <full method SHA>
reviewed_at: YYYY-MM-DD
status: aligned
objective: S
---

# Alignment with method

The frontmatter marker is the last method commit adopted. The body keeps the
durable contract (divergences and adaptations the next review must not flag
again) and the alignment verdict, updated in place; review history lives in Git.

## Intentional adaptations

- None.

## Limits

- Host configurations outside the repositories have not been verified.
```
