"""Pubblica le viste da un commit pulito, conservando l'ultima vista buona.

La vista pubblicata non è `view/` del checkout: vive in una cartella di
pubblicazione dell'host, fuori dal working tree, con una sottocartella per
versione in `releases/` e un puntatore `current` che nomina quella servita.
`serve.py --publish-root` legge il puntatore a ogni richiesta.

- **Fonti stabili**: il commit si esporta con `git archive` in una cartella
  temporanea e la build gira sui builder di quel commit. Né le modifiche
  locali né i file non tracciati entrano nell'output, e un pull o un edit
  durante la build non mescolano le revisioni. Se il commit non porta i
  builder (l'adottante li lancia dal checkout di `method`), si esporta allo
  stesso modo `o3/view/` dal commit `HEAD` di questo checkout: la vista
  servita si identifica con la coppia dei due commit, e un canone avanzato
  la fa ricostruire.
- **Ultima vista buona**: la build scrive in una cartella `.partial`; solo a
  build riuscita la cartella prende il suo nome e il puntatore cambia con
  `os.replace`, atomico anche su Windows. Un errore lascia intatta la
  versione servita e finisce in `status.json`.
- **Richieste concorrenti**: un lock serializza le pubblicazioni. Chi lo trova
  occupato lascia una richiesta pendente e chi lo tiene, finito il giro,
  ripubblica la revisione più recente: l'ultimo commit richiesto arriva
  comunque, anche dopo una build fallita. Il lock porta il PID: un lock
  lasciato da un processo morto (SIGKILL, host spento) si riprende subito, e
  un SIGTERM chiude il giro dal `finally` come un'uscita normale. Si tengono la versione corrente e la precedente, così una
  richiesta HTTP iniziata prima dello scambio finisce sulla sua versione.

Solo libreria standard: gira anche sugli host Windows.
"""

from __future__ import annotations

import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

RELEASES = "releases"
POINTER = "current"
STATUS = "status.json"
LOCK = ".lock"
PENDING = ".pending"
# Oltre questa età un lock non si rispetta neppure se il PID risulta vivo:
# dopo un riavvio il PID può essere stato riassegnato.
STALE_LOCK = 30 * 60
# Giri massimi per inseguire commit arrivati durante la pubblicazione.
MAX_ROUNDS = 5

Builder = Callable[[Path, Path, str, str | None], None]
CANON = Path(__file__).resolve().parents[2]


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    ).stdout.strip()


def resolve(repo: Path, rev: str) -> str:
    return git(repo, "rev-parse", "--verify", f"{rev}^{{commit}}")


def export(repo: Path, commit: str, target: Path, *paths: str) -> None:
    """Le fonti del commit, senza working tree né file non tracciati."""
    archive = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", commit, *paths],
        capture_output=True,
        check=True,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(target, filter="tar")


def carries_builders(repo: Path, commit: str) -> bool:
    """Il commit porta i propri builder, o li prende dal canone."""
    return bool(git(repo, "ls-tree", "--name-only", commit, "o3/view/build.py"))


def canon_commit(repo: Path, commit: str) -> str | None:
    """Il commit di `method` che rende `commit`, se i builder non sono suoi."""
    if carries_builders(repo, commit):
        return None
    try:
        return resolve(CANON, "HEAD")
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise RuntimeError(
            f"{commit[:12]} non porta o3/view/build.py e {CANON} non è un checkout git: "
            "nessun builder con cui costruire"
        ) from None


def run_build(script: Path, cwd: Path, *args: str) -> None:
    result = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=cwd,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError((result.stdout + result.stderr).strip() or "build fallita")


def build_with_commit_builders(source: Path, out: Path, commit: str, canon: str | None) -> None:
    """Costruisce da fonti pulite: provenienza intera.

    Coi builder del commit stesso, se li porta. Altrimenti con quelli del
    commit `canon` di `method`, esportati come le fonti: né gli uni né gli
    altri vengono da un working tree.
    """
    if canon is None:
        run_build(
            source / "o3" / "view" / "build.py", source, "--out", str(out), "--commit", commit
        )
        return
    with tempfile.TemporaryDirectory(prefix="view-canon-") as tmp:
        export(CANON, canon, Path(tmp), "o3/view")
        run_build(
            Path(tmp) / "o3" / "view" / "build.py",
            source,
            "--root",
            str(source),
            "--out",
            str(out),
            "--commit",
            commit,
            "--canon",
            canon,
        )


def current(dest: Path) -> str | None:
    """Il nome della versione servita, se il puntatore nomina una cartella che esiste."""
    try:
        name = (dest / POINTER).read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return None
    return name if name and (dest / RELEASES / name).is_dir() else None


def served_provenance(dest: Path) -> dict:
    name = current(dest)
    if name is None:
        return {}
    try:
        data = json.loads((dest / RELEASES / name / "provenance.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def served_commit(dest: Path) -> str | None:
    return served_provenance(dest).get("commit")


def served_identity(dest: Path) -> tuple[str | None, str | None]:
    """Commit reso e commit del canone che l'ha reso: insieme dicono la versione."""
    data = served_provenance(dest)
    return data.get("commit"), data.get("canon")


# Il marker dell'adottante: l'ultimo commit (o tag) del canone recepito. Il
# nome inglese prevale; quello italiano resta letto finché gli adottanti migrano.
MARKERS = (Path("i3") / "method-alignment.md", Path("i3") / "allineamento-metodo.md")
_MARKER_FIELD = re.compile(r"^(method_version|method_commit):[ \t]*(\S+)[ \t]*$", re.MULTILINE)


def marker(source: Path) -> dict[str, str]:
    """`method_version` e `method_commit` dal frontmatter del marker, se ci sono."""
    for name in MARKERS:
        try:
            text = (source / name).read_text(encoding="utf-8")
            break
        except (FileNotFoundError, NotADirectoryError):
            continue
    else:
        return {}
    if not text.startswith("---"):
        return {}
    head = text[3:].split("\n---", 1)[0]
    return dict(_MARKER_FIELD.findall(head))


def stamp(out: Path, repo: Path, commit: str, source: Path) -> None:
    """Aggiunge alla provenienza data del commit e marker: la home di gruppo li mostra."""
    path = out / "provenance.json"
    if not path.is_file():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    data["commit_date"] = git(repo, "show", "-s", "--format=%cI", commit)
    found = marker(source)
    if found:
        data["marker"] = found
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def write_atomic(path: Path, text: str) -> None:
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_bytes(text.encode("utf-8"))
    os.replace(tmp, path)


def write_status(dest: Path, **fields: object) -> None:
    served = served_provenance(dest)
    status = {"served": current(dest), "served_commit": served.get("commit")}
    if served.get("commit_date"):
        status["served_date"] = served["commit_date"]
    if served.get("marker"):
        status["served_marker"] = served["marker"]
    status |= fields
    status["time"] = datetime.now(UTC).isoformat(timespec="seconds")
    write_atomic(dest / STATUS, json.dumps(status, indent=2, ensure_ascii=False) + "\n")


def alive(pid: int) -> bool:
    if os.name == "nt":
        # Su Windows os.kill(pid, 0) termina il processo: si chiede al kernel.
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.OpenProcess(0x1000, False, pid)  # QUERY_LIMITED_INFORMATION
        if not handle:
            return False
        code = ctypes.c_ulong()
        kernel32.GetExitCodeProcess(handle, ctypes.byref(code))
        kernel32.CloseHandle(handle)
        return code.value == 259  # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def stale(lock: Path) -> bool:
    try:
        if time.time() - lock.stat().st_mtime > STALE_LOCK:
            return True
        pid = int(lock.read_text(encoding="utf-8").strip() or 0)
    except FileNotFoundError:
        return False
    except ValueError:
        # Lock appena creato e non ancora scritto: lo rispettiamo.
        return False
    return pid > 0 and not alive(pid)


def acquire(dest: Path) -> bool:
    lock = dest / LOCK
    if stale(lock):
        lock.unlink(missing_ok=True)
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return True


def prune(dest: Path, keep: set[str]) -> None:
    """Rimuove le versioni non più servite e i resti di build interrotte.

    Su Windows una cartella con file aperti non si cancella: resta al giro dopo.
    """
    for path in (dest / RELEASES).iterdir():
        if path.name not in keep:
            shutil.rmtree(path, ignore_errors=True)


def publish_once(repo: Path, dest: Path, commit: str, canon: str | None, builder: Builder) -> str:
    name = f"{datetime.now(UTC):%Y%m%dT%H%M%S}-{commit[:12]}"
    if canon:
        # Lo stesso commit reso da un canone nuovo è un'altra versione.
        name += f"-m{canon[:12]}"
    partial = dest / RELEASES / f"{name}.partial"
    with tempfile.TemporaryDirectory(prefix="view-src-") as tmp:
        source = Path(tmp)
        export(repo, commit, source)
        try:
            builder(source, partial, commit, canon)
            stamp(partial, repo, commit, source)
        except BaseException:
            shutil.rmtree(partial, ignore_errors=True)
            raise
    os.replace(partial, dest / RELEASES / name)
    previous = current(dest)
    write_atomic(dest / POINTER, name + "\n")
    prune(dest, {name, previous} - {None})
    return name


def publish(repo: Path, dest: Path, rev: str = "HEAD", builder: Builder | None = None) -> int:
    """Pubblica `rev` in `dest`; 0 se la versione servita è quella richiesta."""
    builder = builder or build_with_commit_builders
    (dest / RELEASES).mkdir(parents=True, exist_ok=True)
    if not acquire(dest):
        (dest / PENDING).touch()
        print(f"publish: pubblicazione già in corso in {dest}, richiesta accodata")
        return 0
    # systemd ferma la unit con SIGTERM: diventa un'uscita che passa dal finally.
    previous_handler = signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try:
        result = 0
        for _ in range(MAX_ROUNDS):
            (dest / PENDING).unlink(missing_ok=True)
            commit = resolve(repo, rev)
            try:
                canon = canon_commit(repo, commit)
            except RuntimeError as error:
                write_status(dest, ok=False, requested=commit, error=str(error))
                print(f"publish: {error}", file=sys.stderr)
                return 1
            if served_identity(dest) == (commit, canon):
                write_status(dest, ok=True, requested=commit)
                print(f"publish: {commit[:12]} già servito")
                result = 0
            else:
                try:
                    name = publish_once(repo, dest, commit, canon, builder)
                except Exception as error:  # noqa: BLE001 — l'errore va nello stato, non perso
                    write_status(dest, ok=False, requested=commit, error=str(error))
                    print(
                        f"publish: build di {commit[:12]} fallita, resta servita "
                        f"{current(dest) or 'nessuna versione'}\n{error}",
                        file=sys.stderr,
                    )
                    result = 1
                except BaseException:
                    # SIGTERM o Ctrl-C: la versione servita resta, ma lo stato
                    # dice che la richiesta non è arrivata.
                    write_status(dest, ok=False, requested=commit, error="pubblicazione interrotta")
                    raise
                else:
                    write_status(dest, ok=True, requested=commit)
                    print(f"publish: pubblicata {name}")
                    result = 0
            # Un commit arrivato durante la build si pubblica ora, anche se
            # la build appena chiusa è fallita.
            if not (dest / PENDING).exists() and resolve(repo, rev) == commit:
                return result
        return result
    finally:
        (dest / LOCK).unlink(missing_ok=True)
        signal.signal(signal.SIGTERM, previous_handler)
