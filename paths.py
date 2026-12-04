"""Where Jobber reads its files from and writes your data to.

Run from source (start.sh / start.bat): both are the app folder, exactly as before.
Run as the installed app (Jobber.app / Jobber.exe, built with PyInstaller):
  RES   the bundled, read-only app files (pages, examples, question bank, extension)
  DATA  your personal, writable folder, kept outside the app so updates never touch it:
          Mac      ~/Library/Application Support/Jobber
          Windows  %APPDATA%\\Jobber
          Linux    ~/.local/share/Jobber
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

FROZEN = bool(getattr(sys, "frozen", False))
RES = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))


def _data_dir() -> Path:
    if os.environ.get("JOBBER_DATA"):
        return Path(os.environ["JOBBER_DATA"]).expanduser()
    if not FROZEN:
        return Path(__file__).parent
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "Jobber"
    if sys.platform == "win32":
        return Path(os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming") / "Jobber"
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "Jobber"


DATA = _data_dir()
DATA.mkdir(parents=True, exist_ok=True)
EXTENSION = DATA / "chrome-extension"


def seed(name: str) -> Path:
    """A user-editable file in DATA, copied from the bundled default the first time it is needed."""
    target = DATA / name
    if not target.exists() and (RES / name).exists():
        shutil.copy(RES / name, target)
    return target


def sync_extension() -> None:
    """Installed app: copy the Chrome extension to DATA so Chrome can load it from a folder that stays put.
    Code files are refreshed on every start (app updates); the personal snapshot.json is kept."""
    src = RES / "chrome-extension"
    if src == EXTENSION or not src.exists():
        return
    EXTENSION.mkdir(parents=True, exist_ok=True)
    for f in src.iterdir():
        if f.is_file() and f.name != "snapshot.json":
            shutil.copy(f, EXTENSION / f.name)


def open_folder(path: Path) -> None:
    """Show a folder in Finder / Explorer / the file manager."""
    import subprocess
    if sys.platform == "win32":
        os.startfile(str(path))  # noqa: S606 (the user's own machine)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(path)])
    else:
        subprocess.Popen(["xdg-open", str(path)])
