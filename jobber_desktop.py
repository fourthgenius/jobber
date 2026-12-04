"""Jobber desktop app: the entry point of Jobber.app (Mac) and Jobber.exe (Windows).

Double-click: starts the dashboard on http://127.0.0.1:8765, opens it in Chrome (or your default browser)
and puts a Jobber icon in the menu bar (Mac) / system tray (Windows) with Open, Find jobs now and Quit.
Opening it again while it runs just opens the dashboard.  `--daily` runs the daily search + digest and exits
(this is what the 8:30 schedule calls).  Your data lives in paths.DATA, outside the app.
"""
from __future__ import annotations

import socket
import sys
import threading

import paths

if paths.FROZEN and (sys.stdout is None or sys.stderr is None or "--daily" in sys.argv):
    # Windowed apps have no console: keep a log in the data folder instead.
    _log = open(paths.DATA / ("daily.log" if "--daily" in sys.argv else "jobber.log"), "a", buffering=1,
                encoding="utf-8")
    sys.stdout = sys.stderr = _log


def _already_running(port: int) -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def _daily() -> None:
    import alerts
    import fetch
    fetch.run()
    try:
        print(alerts.send_digest())
    except RuntimeError as e:  # Telegram not set up: the fetch still ran
        print(f"Digest not sent: {e}")


def _icon_image():
    from PIL import Image
    for name in ("tray.png", "icon.png"):
        f = paths.RES / "packaging" / name
        if f.exists():
            return Image.open(f)
    return Image.new("RGBA", (64, 64), (0, 194, 220, 255))


def _tray(app, srv) -> bool:
    """Menu bar / tray icon on the main thread. False if the tray library is missing (then run headless)."""
    try:
        import pystray
    except Exception:
        return False

    def stop(icon, _item=None):
        icon.stop()
        srv.shutdown()

    menu = pystray.Menu(
        pystray.MenuItem("Open Jobber", lambda: app._open(app.URL), default=True),
        pystray.MenuItem("Find new jobs now", lambda: (app.start_refresh(), app._open(app.URL))),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Open my data folder", lambda: paths.open_folder(paths.DATA)),
        pystray.MenuItem("Open Chrome extension folder", lambda: paths.open_folder(paths.EXTENSION)),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Quit Jobber", stop),
    )
    pystray.Icon("Jobber", _icon_image(), "Jobber", menu).run()
    return True


def main() -> None:
    if "--daily" in sys.argv:
        return _daily()
    paths.sync_extension()
    import app
    if _already_running(app.PORT):  # second double-click: just bring the dashboard up
        app._open(app.URL)
        return
    srv = app.serve()
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"Jobber running at {app.URL}  (data: {paths.DATA})")
    threading.Timer(0.8, lambda: app._open(app.URL)).start()
    if "--no-tray" in sys.argv or not _tray(app, srv):
        threading.Event().wait()  # no tray available: keep serving until the process is closed


if __name__ == "__main__":
    main()
