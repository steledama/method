---
cycle: runtime
---

# Adopter entry

Permanent procedure for a project adopting the method. The group coordinator
works on the new repo in its own repository and with its own custodian;
`method` records only the territory entry. Entry does not authorize anyone to
govern the new repository's queue (`kb/method-observatory.md`, «Entry of
an adopter»).

## In the group coordinator

- Check local adoption: exact commit, canon read (the `method/` symlink for the
  custodian's repos, a checkout at a tag for those maintained by others),
  `goal.md` and `world.md` registers, canonical README section and
  `i3/method-alignment.md` marker with the adopted version or commit. The
  marker is required even in minimal adoption because it is the interface read
  by the coordinator. Migrate the legacy `i3/allineamento-metodo.md` marker if
  present.
- Read intentional adaptations and verification limits from the marker:
  `aligned` certifies declared documentary alignment, not external runtime.
- Reread the README, CLAUDE, Goal and World quartet against the `readme`,
  `claude`, `goal` and `world` nodes.
- Add the repo to `## Members` in your `world.md`, with checkout and host
  (`kb/view-publishing.md`, «Group site»), and check it can be read:
  `python3 <canon>/o3/adopters.py --root . status <name>`.
- Assign the new member a view accent, unique in your group and not easily
  confused at a glance with the other members' (a nearby shade of the same hue
  is not enough), declare it where you configure publishing and pass it with
  `--accent` (`kb/group-communication.md`, «Accent of the group»).
- Publish the new member's view and check `/<repo>/_status` on the group site.
- If the group compares its members, establish a baseline with provenance in
  your `i2/`: count only what the surface allows measuring and say how; lack of
  access to hosts, schedulers or services stays explicit and does not become a
  negative certification.
- Do not correct the local queue: tasks, pacing and priorities remain the
  adopter's jurisdiction.

## In `method`

- Record name, profile, checkout and host and view in `world.md` as a
  territory entry: `method` does not read members of groups it does not
  coordinate.
- Search the repository for current adopter enumerations and counts, such as
  «eight adopters» in README and `world.md`: `rg` suggests candidates, it does
  not decide.
- Classify each occurrence as a current inventory to update or a historical
  snapshot to preserve; do not rewrite a true snapshot because territory grew.
- Regenerate views with `python3 o3/view/build.py` and finish with
  `o3/kb_tools.py audit` and `git diff --check`.
