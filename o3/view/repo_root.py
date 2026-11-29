"""The root of the repository to render: the builders' own, or another with `--root`.

The builders are canon and live in the `method` checkout. An adopter launches
them from there on its own repository, like `commit_gate.py`:

    python3 method/../o3/view/build.py --root .

and keeps in `o3/view/` only what is its own: `project.py`, the domain modules
(`DECK_BUILDER`) and the tests. The local folder goes at the head of
`sys.path`, so that `import project` finds the identity of the rendered
repository and not the canon's. Without `--root` the builders render the
repository that contains them.

The root is explicit and not deduced from the current folder: a service
launched from another folder would render the wrong repository without saying
so.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_active: Path | None = None


def _argument(argv: list[str]) -> str | None:
    for index, arg in enumerate(argv):
        if arg == "--root":
            if index + 1 == len(argv):
                raise SystemExit("--root requires a folder")
            return argv[index + 1]
        if arg.startswith("--root="):
            return arg.split("=", 1)[1]
    return None


def activate(argv: list[str] | None = None) -> Path:
    """Resolves the root and puts its `o3/view/` in front of the builders.

    It must be called before importing `project` or the modules that import it.
    Later calls return the same root.
    """
    global _active
    if _active is None:
        _active = _resolve(argv)
    return _active


def _resolve(argv: list[str] | None) -> Path:
    value = _argument(sys.argv[1:] if argv is None else argv)
    if value is None:
        return HERE.parents[1]
    root = Path(value).resolve()
    local = root / "o3" / "view"
    if local == HERE:
        return root
    if not (local / "project.py").is_file():
        raise SystemExit(
            f"--root {root}: o3/view/project.py missing, the identity of the repository"
        )
    # A copy of the builders left next to `project.py` would cover the canon with
    # a frozen version: the rendering would mix two revisions.
    canonical = {path.name for path in HERE.glob("*.py")} - {"project.py"}
    shadows = sorted(path.name for path in local.glob("*.py") if path.name in canonical)
    if shadows:
        raise SystemExit(
            f"--root {root}: o3/view/ contains copies of the canonical builders "
            f"({', '.join(shadows)}); remove them or launch the local builders"
        )
    sys.path.insert(0, str(local))
    return root
