"""Nome transitorio di `prescriptions.py`, rinominato in inglese col primo lotto della
traduzione (prescrizione `english-tool-names`). Lanciato inoltra
comando e argomenti al nuovo nome; importato ne espone il contenuto. Si
rimuove quando gli adottanti hanno recepito la prescrizione."""

import runpy
import sys
from pathlib import Path

_NUOVO = Path(__file__).with_name("prescriptions.py")

if __name__ == "__main__":
    sys.argv[0] = str(_NUOVO)
    runpy.run_path(str(_NUOVO), run_name="__main__")
else:
    sys.path.insert(0, str(_NUOVO.parent))
    from prescriptions import *  # noqa: F403
