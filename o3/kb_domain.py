"""`method`'s domain checks for `kb_tools.py audit`.

`method`'s domain is the method itself: its tools are canon that adopters
launch from this checkout, so the `o3/prescriptions.md` index must name all of
them. A tool that is present but not registered is invisible to whoever reads
the index, and the core audit does not see it.
"""

from __future__ import annotations

import re
from pathlib import Path

INDEX = "o3/prescriptions.md"
# Modules that are not tools: this file is the audit's domain profile.
EXCLUDED = {"kb_domain.py"}


def tools(root: Path) -> list[str]:
    """The scripts and folders of `o3/`, with their path relative to `o3/`."""
    base = root / "o3"
    found = [
        path.relative_to(base).as_posix()
        for path in sorted(base.rglob("*.py"))
        if "__pycache__" not in path.parts and path.name not in EXCLUDED
    ]
    folders = [
        f"{path.name}/"
        for path in sorted(base.iterdir())
        if path.is_dir() and path.name != "__pycache__"
    ]
    return [*found, *folders]


def unregistered(root: Path) -> list[str]:
    index = (root / INDEX).read_text(encoding="utf-8")
    # Under a folder the index names files by name alone (`build.py`), and a
    # tool may appear with its subcommand (`kb_tools.py audit`).
    return [
        name
        for name in tools(root)
        if not re.search(rf"`{re.escape(name.rsplit('/', 1)[-1] or name)}[` ]", index)
    ]


def audit(root: Path, core) -> dict[str, list[str]]:
    return {f"o3/ tools not registered in {INDEX}": unregistered(root)}
