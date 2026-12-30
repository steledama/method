# `/method` in `tag` mode

Support of [method](SKILL.md), read when the adopter follows the canon at a
version. It adds to steps 1, 2 and 7; everything else stays as written there.

**Step 1, the target.** If the checkout is dirty or not exactly on a tag, stop
and report the state. Otherwise it depends on who moves the checkout:

- **`self`**: `git -C "$method_repo" fetch --tags`; the target is the latest
  published version, never `main`:

  ```bash
  git -C "$method_repo" tag --list 'v*' --sort=-v:refname | head -1
  ```

  The checkout stays on the reviewed tag until step 7.

- **the coordinator**: no fetch and no move, which belong to the coordinator's
  session; the target is the tag the checkout is on:

  ```bash
  git -C "$method_repo" describe --tags --exact-match HEAD
  ```

  The symlink already shows the target's nodes while the marker is behind: the
  report says so.

**Steps 2 and 3, reading at the target.** Moved by `self`, the checkout is still
on the previous version: the canon's files are read only with
`git show "<target>:<path>"`.

**Step 7, closing.** The frontmatter of the marker also carries
`method_version: <tag>` after `method_commit`: the version adopted, which group
tools show in place of the SHA. In `main` mode it is absent. With
`action-required` it stays unchanged, like `method_commit`.

Moved by `self`, only an `aligned` marker moves the checkout to the reviewed
version, after the confirmation gate:
`git -C "$method_repo" checkout --detach "<tag>"`. With `action-required` the
checkout stays where it was. Moved by the coordinator, the checkout is not
touched.
