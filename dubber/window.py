"""The desktop window around the website (ADR-050): pywebview + Edge WebView2, Windows only.

A window problem never stops Dubber: `run` returns False and the caller opens the browser instead (like ADR-034).
"""

from __future__ import annotations

import contextlib
import json
import sys
import time
from pathlib import Path

from . import __version__

TITLE = "Дубляж видео"
APP_ID = "Dubber.App"
ICON = Path(__file__).resolve().parent / "assets" / "dubber.ico"
DEFAULT_SIZE = (1280, 860)
LOADING = ('<body style="margin:0;height:100vh;display:flex;align-items:center;justify-content:center;'
           'background:#07080A;color:#E8EAED;font:22px Segoe UI,sans-serif">Дубляж видео…</body>')


def wanted(environ=None, platform: str | None = None) -> bool:
    import os

    environ = os.environ if environ is None else environ
    platform = sys.platform if platform is None else platform
    return platform == "win32" and "DUBBER_BROWSER" not in environ and "DUBBER_NO_BROWSER" not in environ


def load_geometry(path: Path) -> dict:
    """{width, height} from the saved file; anything invalid falls back to the defaults. The position is not kept,
    so a window never opens on a monitor that was unplugged."""
    out = {"width": DEFAULT_SIZE[0], "height": DEFAULT_SIZE[1]}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return out

    def num(key, low, high):
        v = data.get(key) if isinstance(data, dict) else None
        return int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and low <= v <= high else None

    width, height = num("width", 800, 10000), num("height", 600, 10000)
    if width and height:
        out = {"width": width, "height": height}
    return out


def _set_app_id() -> None:
    import ctypes

    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)


def _set_icon(window) -> None:
    import ctypes

    handle = int(window.native.Handle.ToInt64())  # WinForms form
    user32 = ctypes.windll.user32
    for size, kind in ((16, 0), (32, 1)):  # ICON_SMALL (title bar), ICON_BIG (Alt+Tab)
        icon = user32.LoadImageW(None, str(ICON), 1, size, size, 0x10)  # IMAGE_ICON, LR_LOADFROMFILE
        user32.SendMessageW(handle, 0x80, kind, icon)  # WM_SETICON


def close() -> None:
    """Close every open window (the program restarts after an update)."""
    with contextlib.suppress(Exception):
        import webview

        for window in list(webview.windows):
            window.destroy()


def focus_existing() -> bool:
    """Bring the open Dubber window to the front (Windows). False if there is none or anything fails."""
    try:
        import ctypes

        user32 = ctypes.windll.user32
        # shortcut: finds the window by its title only; another window titled "Dubber" would be picked too
        hwnd = user32.FindWindowW(None, TITLE)
        if not hwnd:
            return False
        if user32.IsIconic(hwnd):  # restore only a minimized window; SW_RESTORE would un-maximize a maximized one
            user32.ShowWindow(hwnd, 9)  # SW_RESTORE
        user32.SetForegroundWindow(hwnd)
        return True
    except Exception:
        return False


CLOSE_ASK = {"ru": "Идёт озвучка. Закрыть программу? Озвучка остановится.",
             "en": "A dub is in progress. Close Dubber? The dub will stop."}


def run(url: str, host: str, port: int, serve, stop, data_dir: Path, busy=lambda: False) -> bool:
    """Show Dubber in a window until it is closed, then call `stop`. `serve` starts the server (it must return at
    once). True if the window ran; False if it could not open (the server is still started)."""
    from .app import running_version

    serve()
    shown = False
    lang = "ru"  # shortcut: read once when the page loads; a later language switch is not seen by the close question
    try:
        with contextlib.suppress(Exception):  # only the taskbar grouping is lost
            _set_app_id()
        import webview

        webview.settings["ALLOW_DOWNLOADS"] = True
        webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True
        geometry_file = data_dir / "window.json"
        window = webview.create_window(TITLE, html=LOADING, **load_geometry(geometry_file))

        def on_shown():
            nonlocal shown
            shown = True
            with contextlib.suppress(Exception):  # no icon is not worth a failure
                _set_icon(window)

        def on_closing():  # runs on the window's UI thread: no evaluate_js here, it would wait on that thread
            is_busy = False
            with contextlib.suppress(Exception):  # an error asking the server must not trap the user
                is_busy = busy()
            if is_busy:
                try:
                    if not window.create_confirmation_dialog(TITLE, CLOSE_ASK[lang]):
                        return False  # cancels the close
                except Exception:  # a broken dialog must never trap the user in the window: close
                    pass
            with contextlib.suppress(Exception):
                data = {"width": window.width, "height": window.height}
                geometry_file.write_text(json.dumps(data), encoding="utf-8")

        def open_site():
            nonlocal lang
            for _ in range(120):  # ~60 s; then show whatever the server says
                if running_version(host, port, timeout=0.5) == __version__:
                    break
                time.sleep(0.5)
            else:
                print("Сервер долго не отвечает, открываю страницу как есть.", flush=True)
            window.load_url(url)
            with contextlib.suppress(Exception):  # waits for the page; the close question then speaks its language
                lang = "en" if window.evaluate_js("document.documentElement.lang") == "en" else "ru"

        window.events.shown += on_shown
        window.events.closing += on_closing
        webview.start(open_site, gui="edgechromium", private_mode=False, storage_path=str(data_dir / "webview"))
    except Exception as exc:  # ImportError, WebView2 missing, anything: fall back to the browser
        if not shown:
            print(f"Окно не открылось ({exc}). Открываю браузер.", flush=True)
            return False
        print(f"Окно закрылось с ошибкой ({exc}).", flush=True)
    if not shown:
        return False
    stop()
    return True
