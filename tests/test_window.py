import json
import sys
import threading
import time
import types
from pathlib import Path
from types import SimpleNamespace

import pytest

from dubber import __version__, window


def test_wanted_only_on_windows_without_browser_overrides():
    assert window.wanted({}, "win32")
    assert not window.wanted({}, "linux")
    assert not window.wanted({"DUBBER_BROWSER": "1"}, "win32")
    assert not window.wanted({"DUBBER_NO_BROWSER": "1"}, "win32")


def test_geometry_defaults_valid_and_invalid(tmp_path):
    f = tmp_path / "window.json"
    default = {"width": 1280, "height": 860}
    assert window.load_geometry(f) == default  # missing
    f.write_text("{not json", encoding="utf-8")
    assert window.load_geometry(f) == default  # corrupt
    f.write_text("[1, 2]", encoding="utf-8")
    assert window.load_geometry(f) == default  # wrong shape
    f.write_text(json.dumps({"width": 1000, "height": 700, "x": 99999, "y": -5000}), encoding="utf-8")
    assert window.load_geometry(f) == {"width": 1000, "height": 700}  # the position is never restored
    f.write_text(json.dumps({"width": 300, "height": 200, "x": 1, "y": 1}), encoding="utf-8")
    assert window.load_geometry(f) == default  # too small
    f.write_text(json.dumps({"width": 20000, "height": "700"}), encoding="utf-8")
    assert window.load_geometry(f) == default  # too big / not a number
    f.write_text(json.dumps({"width": True, "height": 700}), encoding="utf-8")
    assert window.load_geometry(f) == default


class FakeWindow:
    width, height, x, y = 1111, 777, 5, 6

    def __init__(self):
        self.loaded = []
        self.answer, self.asked, self.lang, self.js = True, [], "ru", []
        self.events = types.SimpleNamespace(shown=_Event(), closing=_Event())

    def create_confirmation_dialog(self, title, message):
        self.asked.append((title, message))
        return self.answer

    def evaluate_js(self, code):
        self.js.append(code)
        return self.lang

    def load_url(self, url):
        self.loaded.append(url)


class _Event:
    def __init__(self):
        self.handlers = []

    def __iadd__(self, handler):
        self.handlers.append(handler)
        return self

    def fire(self):
        for h in self.handlers:
            h()


def fake_webview(monkeypatch, *, shown=True, create_error=None, versions=()):
    """A fake webview whose start() runs the loader func, then 'shows' and 'closes' the window."""
    mod = types.ModuleType("webview")
    mod.settings = {}
    mod.win = FakeWindow()
    mod.started = {}

    def create_window(title, **kw):
        if create_error:
            raise create_error
        mod.created = (title, kw)
        return mod.win

    def start(func, **kw):
        mod.started = kw
        func()
        if shown:
            mod.win.events.shown.fire()
        before = len(mod.win.js)
        mod.closed = [h() for h in mod.win.events.closing.handlers]
        mod.js_in_closing = mod.win.js[before:]

    mod.create_window, mod.start = create_window, start
    monkeypatch.setitem(sys.modules, "webview", mod)
    seq = iter(versions)
    monkeypatch.setattr("dubber.app.running_version", lambda h, p, timeout=1: next(seq, __version__))
    monkeypatch.setattr(window.time, "sleep", lambda s: None)
    monkeypatch.setattr(window, "_set_app_id", lambda: None)
    monkeypatch.setattr(window, "_set_icon", lambda w: None)
    return mod


def test_window_runs_loads_site_when_version_matches_saves_geometry_and_stops(monkeypatch, tmp_path):
    mod = fake_webview(monkeypatch, versions=[None, "0.0.1"])  # old server first, then ours
    calls = []
    assert window.run("http://x", "h", 1, lambda: calls.append("serve"), lambda: calls.append("stop"), tmp_path)
    assert calls == ["serve", "stop"]
    assert mod.win.loaded == ["http://x"]
    title, kw = mod.created
    assert title == "Дубляж видео" and "#07080A" in kw["html"] and kw["width"] == 1280
    assert mod.settings == {"ALLOW_DOWNLOADS": True, "OPEN_EXTERNAL_LINKS_IN_BROWSER": True}
    assert mod.started["gui"] == "edgechromium" and mod.started["private_mode"] is False
    assert mod.started["storage_path"] == str(tmp_path / "webview")
    assert json.loads((tmp_path / "window.json").read_text()) == {"width": 1111, "height": 777}


def test_icon_failure_is_ignored(monkeypatch, tmp_path):
    fake_webview(monkeypatch)
    monkeypatch.setattr(window, "_set_icon", lambda w: 1 / 0)
    assert window.run("u", "h", 1, lambda: None, lambda: None, tmp_path) is True


def test_no_webview_falls_back_to_the_browser_and_keeps_the_server(monkeypatch, tmp_path, capsys):
    monkeypatch.setitem(sys.modules, "webview", None)  # ImportError
    monkeypatch.setattr(window, "_set_app_id", lambda: None)
    calls = []
    assert window.run("u", "h", 1, lambda: calls.append("serve"), lambda: calls.append("stop"), tmp_path) is False
    assert calls == ["serve"]  # server started, not stopped
    assert "Открываю браузер" in capsys.readouterr().out


def test_create_window_error_falls_back(monkeypatch, tmp_path):
    fake_webview(monkeypatch, create_error=RuntimeError("no WebView2"))
    calls = []
    assert window.run("u", "h", 1, lambda: None, lambda: calls.append("stop"), tmp_path) is False
    assert calls == []


def test_start_that_never_shows_is_a_fallback(monkeypatch, tmp_path):
    fake_webview(monkeypatch, shown=False)
    assert window.run("u", "h", 1, lambda: None, lambda: pytest.fail("stopped"), tmp_path) is False


def test_close_without_webview_is_harmless(monkeypatch):
    monkeypatch.setitem(sys.modules, "webview", None)
    window.close()


def test_start_raising_after_shown_still_stops_the_server(monkeypatch, tmp_path):
    mod = fake_webview(monkeypatch)
    mod.start = lambda func, **kw: (mod.win.events.shown.fire(), 1 / 0)
    calls = []
    assert window.run("u", "h", 1, lambda: None, lambda: calls.append("stop"), tmp_path) is True
    assert calls == ["stop"]


def test_close_destroys_every_window(monkeypatch):
    destroyed = []
    mod = types.ModuleType("webview")
    mod.windows = [types.SimpleNamespace(destroy=lambda i=i: destroyed.append(i)) for i in range(2)]
    monkeypatch.setitem(sys.modules, "webview", mod)
    window.close()
    assert destroyed == [0, 1]


def test_a_version_that_never_matches_still_loads_the_page(monkeypatch, tmp_path, capsys):
    mod = fake_webview(monkeypatch, versions=[None] * 500)
    assert window.run("http://x", "h", 1, lambda: None, lambda: None, tmp_path)
    assert mod.win.loaded == ["http://x"]
    assert "долго не отвечает" in capsys.readouterr().out


def _main_with_window(monkeypatch, tmp_path, run_result, restart=False, setup_started=False):
    """Run app.main() with a fake server and window; returns what happened."""
    from dubber import app
    from dubber.config import Settings

    seen = {"opened": 0, "started": [], "run_args": None}
    settings = Settings(work_dir=tmp_path / "work", env_file=tmp_path / ".env", glossary_file=tmp_path / "g.txt")

    class FakeServer:  # serves until told to stop, like uvicorn (a server that returns at once hides lifecycle bugs)
        def __init__(self, config):
            self.config, self.should_exit = config, False
            seen["server"] = self

        def run(self):
            if restart:
                self.config.app.state.restart()
            for _ in range(500):  # at most ~5 s
                if self.should_exit:
                    seen["stopped_by"] = self.should_exit
                    return
                time.sleep(0.01)

    monkeypatch.setattr("uvicorn.Server", FakeServer)
    monkeypatch.setattr(app, "load_settings", lambda: settings)
    monkeypatch.setattr(app, "running_version", lambda *a, **k: None)
    monkeypatch.setattr(app, "update_at_start", lambda u: False)
    # a release that needed a new Python: its setup was started and will start Dubber itself (update.py)
    monkeypatch.setattr(app.update, "Updater", lambda: SimpleNamespace(setup_started=setup_started))
    monkeypatch.setattr(app, "shortcut_command", lambda: None)
    monkeypatch.setattr(app, "migrate_old_data", lambda s: s)  # on Windows it would read the real %LocalAppData%
    monkeypatch.setattr(app.gpu, "wanted", lambda: False)
    monkeypatch.setattr(app.phone, "enabled", lambda: False)
    monkeypatch.setattr(app.window, "wanted", lambda *a, **k: True)
    monkeypatch.setattr(app.window, "close", lambda: None)
    def open_browser(*_):
        seen["opened"] += 1
        threading.Timer(0.05, lambda: setattr(seen["server"], "should_exit", "user")).start()  # the user quits later

    monkeypatch.setattr(app, "_open_browser_when_ready", open_browser)
    monkeypatch.setattr(app, "_start_new_version", lambda open_browser: seen["started"].append(open_browser) or 0)

    def fake_run(url, host, port, serve, stop, data_dir, busy=None):
        seen["run_args"] = data_dir
        serve()
        return run_result

    monkeypatch.setattr(app.window, "run", fake_run)
    monkeypatch.setattr(app, "create_app", lambda s, **kw: SimpleNamespace(
        state=SimpleNamespace(phone=None, restart=kw["restart"])))
    assert app.main() == 0
    return seen, settings


def test_main_opens_the_browser_when_the_window_cannot_open(monkeypatch, tmp_path):
    seen, settings = _main_with_window(monkeypatch, tmp_path, run_result=False)
    assert seen["opened"] == 1
    assert seen["stopped_by"] == "user"  # the browser keeps a running server until the user quits
    assert seen["run_args"] == tmp_path  # next to .env
    assert settings.work_dir not in seen["run_args"].parents and seen["run_args"] != settings.work_dir


def test_main_does_not_open_the_browser_when_the_window_ran(monkeypatch, tmp_path):
    seen, _ = _main_with_window(monkeypatch, tmp_path, run_result=True)
    assert seen["opened"] == 0


def test_a_restart_in_window_mode_opens_a_new_window(monkeypatch, tmp_path):
    seen, _ = _main_with_window(monkeypatch, tmp_path, run_result=True, restart=True)
    assert seen["started"] == [True]


def test_after_starting_the_setup_the_program_just_exits(monkeypatch, tmp_path):
    seen, _ = _main_with_window(monkeypatch, tmp_path, run_result=True, restart=True, setup_started=True)
    assert seen["started"] == []  # the setup starts Dubber again (/LAUNCH=1), not this program


def _closing(monkeypatch, tmp_path, busy, answer=True, lang="ru"):
    mod = fake_webview(monkeypatch)
    mod.win.answer, mod.win.lang = answer, lang
    calls = []
    window.run("u", "h", 1, lambda: None, lambda: calls.append("stop"), tmp_path, busy=busy)
    assert mod.js_in_closing == []  # evaluate_js on the UI thread while closing would hang the window
    return mod, calls


def test_closing_during_a_dub_and_saying_no_cancels_the_close(monkeypatch, tmp_path):
    mod, calls = _closing(monkeypatch, tmp_path, lambda: True, answer=False)
    assert mod.closed == [False] and mod.win.asked == [("Дубляж видео", window.CLOSE_ASK["ru"])]
    assert not (tmp_path / "window.json").exists()  # the size is saved only when the close proceeds


def test_closing_during_a_dub_and_saying_yes_closes_and_stops(monkeypatch, tmp_path):
    mod, calls = _closing(monkeypatch, tmp_path, lambda: True, lang="en")
    assert mod.closed == [None] and mod.win.asked[0][1] == window.CLOSE_ASK["en"]
    assert calls == ["stop"] and (tmp_path / "window.json").exists()


def test_a_busy_check_that_fails_closes_without_asking(monkeypatch, tmp_path):
    mod, calls = _closing(monkeypatch, tmp_path, lambda: 1 / 0)
    assert mod.win.asked == [] and mod.closed == [None] and calls == ["stop"]


def test_a_broken_dialog_never_traps_the_user(monkeypatch, tmp_path):
    mod = fake_webview(monkeypatch)

    def broken(*_):
        raise RuntimeError("dialog failed")

    mod.win.create_confirmation_dialog = broken
    calls = []
    window.run("u", "h", 1, lambda: None, lambda: calls.append("stop"), tmp_path, busy=lambda: True)
    assert mod.closed == [None] and calls == ["stop"]


def test_closing_when_idle_asks_nothing(monkeypatch, tmp_path):
    mod, _ = _closing(monkeypatch, tmp_path, lambda: False)
    assert mod.win.asked == [] and mod.closed == [None]


def test_focus_existing_is_false_without_windows_api():
    assert window.focus_existing() is False  # no ctypes.windll on Linux


def _second_start(monkeypatch, focused, wanted=True):
    from dubber import app

    opened = []
    monkeypatch.setattr(app, "load_settings", lambda: SimpleNamespace(env_file=Path("/x/.env")))
    monkeypatch.setattr(app, "running_version", lambda *a, **k: __version__)
    monkeypatch.setattr(app.window, "wanted", lambda *a, **k: wanted)
    monkeypatch.setattr(app.window, "focus_existing", lambda: focused)
    monkeypatch.setattr(app.webbrowser, "open", opened.append)
    return app, opened


def test_second_start_focuses_the_open_window(monkeypatch):
    app, opened = _second_start(monkeypatch, True)
    assert app.main() == 0 and opened == []


def test_second_start_without_a_window_opens_the_browser(monkeypatch):
    app, opened = _second_start(monkeypatch, False)
    assert app.main() == 0 and opened == ["http://127.0.0.1:7860"]
