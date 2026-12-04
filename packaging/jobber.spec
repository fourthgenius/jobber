# PyInstaller spec for the Jobber desktop app.   Build:  pyinstaller packaging/jobber.spec
# Mac -> dist/Jobber.app      Windows -> dist/Jobber/Jobber.exe      (CI wraps them in a .dmg / Setup.exe)
import os
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all, collect_submodules

ROOT = Path(SPECPATH).parent
VERSION = os.environ.get("APP_VERSION", "0.0.0").lstrip("v")

# Read-only files the app serves or copies into your data folder on first run. Never personal files.
datas = [(str(ROOT / f), ".") for f in (
    "index.html", "setup.html", "apply.html", "copilot.html", "network.html", "prep.html", "theme.css", "ui.js",
    "config.example.json", "profile.example.json", "cv.example.md", "secrets.example.json",
    "questions.json", "companies.json", "cover_templates.json")]
datas += [(str(p), "chrome-extension") for p in (ROOT / "chrome-extension").iterdir()
          if p.is_file() and p.name != "snapshot.json"]
datas += [(str(ROOT / "packaging" / f), "packaging") for f in ("icon.png", "tray.png")]

binaries, hiddenimports = [], []
hiddenimports += ["app", "alerts", "autofill", "copilot", "linkedin_browser", "network", "prep", "coach",
                  "settings", "store", "fetch", "sources", "filters", "fit", "ats", "llm", "paths"]
for pkg in ("jobspy", "playwright", "anthropic", "pystray"):  # optional extras: bundled when installed
    try:
        d, b, h = collect_all(pkg)
        datas, binaries, hiddenimports = datas + d, binaries + b, hiddenimports + h
    except Exception:
        pass
if sys.platform == "darwin":
    hiddenimports += collect_submodules("pystray._darwin")

a = Analysis([str(ROOT / "jobber_desktop.py")], pathex=[str(ROOT)], binaries=binaries, datas=datas,
             hiddenimports=hiddenimports, excludes=["tkinter", "matplotlib", "IPython", "pytest"], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="Jobber", console=False,
          icon=str(ROOT / "packaging" / "icon.png"), upx=False)
coll = COLLECT(exe, a.binaries, a.datas, name="Jobber", upx=False)

if sys.platform == "darwin":
    app = BUNDLE(coll, name="Jobber.app", icon=str(ROOT / "packaging" / "icon.png"),
                 bundle_identifier="com.jobber.app", version=VERSION,
                 info_plist={"CFBundleShortVersionString": VERSION, "CFBundleVersion": VERSION,
                             "LSUIElement": True,  # menu bar app: no Dock icon, the dashboard opens in the browser
                             "NSHighResolutionCapable": True})
