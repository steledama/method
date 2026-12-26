"""Identity of the project on the surfaces of `view/`.

It is the only builder file every repository keeps as its own: code and
language, accent color, descriptions of the stages on the home, deck source,
exclusions from the perimeter. Style, page structure and contracts stay canon,
the same in every repository (`kb/view.md`, `kb/presentation.md`).
"""

# Code of the repository in the page titles and in the navigation.
CODE = "Method"

# Language of the labels the build writes by itself: "en" or "it".
LANGUAGE = "en"

# Fallback accent color, for the preview: the published view takes the one
# assigned by its publisher with --accent (kb/view-publishing.md, «Accent of
# the group»). For method that is nixos, coordinator of the home group.
ACCENT = "#4338ca"

# Descriptions of the stages on the home, per slot (`o1`…`o3`, `i1`…`i3`): only
# those the repository says differently from the canon. Plain text or inline
# HTML; the missing slots take the canonical description.
DESCRIPTIONS: dict[str, str] = {
    "o3": "Prescriptions and deterministic executors of the method.",
}

# Source of the deck, relative to the root, or None if the repository has no
# deck. Plates are cited as `assets/<name>` and their source lives next to the
# deck, in `presentation/`.
DECK: str | None = "presentation/presentation.md"

# As an alternative to DECK: the name of a domain module in this folder that
# generates the deck, with `render(root, reveal_url, folder) -> str` (the whole
# page). Whoever starts from Markdown uses `sources.reveal_page`.
DECK_BUILDER: str | None = None

# Domain pages of the view linked on the home beside the presentation, and on
# the repository's tile in the group home: pairs (label, page), for example
# `("Dashboard", "dashboard.html")`. The domain builder writes the page; the
# build stops if it is missing. Empty if the repository has none.
HOME_PAGES: list[tuple[str, str]] = []

# Domain CSS of the deck (diagrams, components), in `presentation/`, copied into
# `view/assets/` and loaded after deck.css and theme.css. Empty if the deck uses
# only the canon.
LOCAL_CSS: list[str] = []

# Sources of the perimeter (registers and collections) not to render, as glob
# patterns relative to the root: «i2/journal-*.md». Views can be served on the
# private networks: what the repository does not want to expose stays here.
EXCLUDED: list[str] = []
