# Desktop app window for Dubber (research, 2026-12-01)

Goal (Adam, 2026-12-01): Dubber opens like any other Windows program — its own window and taskbar icon, no browser
tabs or address bar — instead of a page in the browser. Today the shortcut opens a black PowerShell window that runs
the server (`dubber/app.py` `main()`), and `webbrowser.open()` shows `http://127.0.0.1:7860`.

[V] = verified in the cited source; [I] = inference or general knowledge, to test on Windows.

## 1. pywebview (recommended)
- Latest **6.2.1 (2026-04-15)**; **BSD 3-Clause**; pure-Python wheel ≈525 KB. [V] https://pypi.org/project/pywebview/
- Windows backend: **Edge WebView2** through `pythonnet`. Engine order "edgechromium", then "mshtml" (IE11, deprecated):
  force `gui="edgechromium"` and fall back to the browser if it fails. Needs .NET Framework 4.6.2+ (part of Windows
  10/11) and the WebView2 Runtime. [V] https://pywebview.flowrl.com/guide/web_engine
- Python versions:
  - pywebview declares `>=3.8`, classifiers up to 3.13. [V] https://pypi.org/pypi/pywebview/json
  - **pythonnet 3.1.0 (2026-05-23) added 3.14**; 3.2.1 (2026-10-08) wheel covers cp311–cp315, needs ≥3.11. On 3.10 pip
    picks pythonnet 3.0.5 (3.13 support added 2024-12). [V] https://github.com/pythonnet/pythonnet/releases
  - Not run on Windows yet → the first task is a Windows CI spike on 3.10, 3.13 and 3.14.
- Features [V] https://pywebview.flowrl.com/api/ :
  - `ALLOW_DOWNLOADS` (off by default) — needed for the «Скачать» buttons.
  - `OPEN_EXTERNAL_LINKS_IN_BROWSER` (on by default) — `target=_blank` links open in the default browser.
  - `private_mode=True` by default (nothing persists). Use `private_mode=False` + `storage_path=<data dir>` so
    localStorage (seen version, choices, hidden jobs) survives restarts.
  - `closing` event: returning False cancels the close (→ "a dub is running, close anyway?"); `closed` event.
  - `webview.start(func)` runs `func` in a thread and blocks until the last window closes: the server thread + GUI on
    the main thread is the documented pattern. [V] https://pywebview.flowrl.com/guide/usage.html
  - `window.load_url()`, `window.evaluate_js()`, `create_file_dialog()`.
- Gaps:
  - The window `icon=` option works only on GTK/Qt (pywebview example, snippet only). On Windows the title-bar icon is
    the host exe's (python): set it with `WM_SETICON` via ctypes [I]; the taskbar icon comes from the AppUserModelID
    + shortcut (§4).
  - No built-in window size/position memory: save x/y/width/height on `closing`, pass them next start [I].
  - `<input type=file>` and `navigator.clipboard.readText()` in WebView2: expected to work [I]; test.
  - H.264: the WebView2 Runtime "contains modified Microsoft Edge binaries" and Edge plays H.264/AAC MP4 [V]; no
    WebView2-specific statement found → test `canPlayType` in the spike.
  - Old closed issues around 3.14/no-GIL (#1739), `Loader.Initialize` (#1638), a cross-thread file-dialog deadlock (#1823).
- Size: ≈1 MB added to the venv; WebView2 is shared system software.

## 2. WebView2 Runtime
- "Preinstalled onto all Windows 11 devices"; installed on "all eligible Windows 10 devices", but "a small number of
  Windows 10 devices don't have" it. [V]
  https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/evergreen-vs-fixed-version ·
  https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution
- Detect: registry `pv` under `…\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}` (HKLM WOW6432Node or
  HKCU); missing or `0.0.0.0` = not installed. [V]
- Install when missing: the Evergreen Bootstrapper (≈2 MB, from Microsoft) `MicrosoftEdgeWebview2Setup.exe /silent
  /install`, per-user without admin. [V] The Runtime licence text itself was not read.

## 3. Edge/Chrome `--app=URL` (fallback, not chosen) [I]
- Own window without tabs or address bar, zero dependencies. But a pinned shortcut may group under the Edge icon
  (MS Q&A snippet), and with the default profile `msedge.exe` hands off to the running browser and exits at once, so
  Dubber can't tell when the window closes. Needs its own `--user-data-dir`. Weaker identity and lifecycle control than
  pywebview.

## 4. Taskbar identity (AppUserModelID) [V] https://learn.microsoft.com/en-us/windows/win32/shell/appids
- "An application must call SetCurrentProcessExplicitAppUserModelID … before the application presents any UI", and
  the same ID must be on "all running windows or processes, shortcuts". Format `Company.Product`, no spaces, no version.
- So: `SetCurrentProcessExplicitAppUserModelID("Dubber.App")` before the window, and the `.lnk` from `dubber.ps1`
  (IShellLinkW, ADR-025) gets `System.AppUserModel.ID = Dubber.App` via IPropertyStore. Then the window groups under
  the Dubber icon and pins correctly (not as Python). No pywebview-specific source found → test.

## 5. Alternatives
| Option | Size / effort | Why not |
|---|---|---|
| pywebview | +1 MB, days | — (same WebView2 as Tauri, stays in Python) |
| Tauri 2 + Python sidecar | Rust toolchain, installer, CI | Rewrites the launcher and self-update (ADR-024). Overkill. |
| Electron | ≈85–110 MB (blog figures) | Bundles Chromium, adds a Node build step. |
| PySide6 + QtWebEngine | ≈75 MB+ | Heavy; LGPL; codecs depend on the build. |
| NiceGUI `native=True` | wraps pywebview | Would mean a UI framework change for nothing. |

## 6. Single instance [I]
Dubber already refuses a second server on port 7860 (`running_version`). With a window: a second start finds the
running Dubber on the port and brings its window to the front (FindWindow/SetForegroundWindow via ctypes) instead of
printing "already running".

## 7. SmartScreen / antivirus
No pywebview-specific false-positive reports found (weak evidence). False positives come mostly from PyInstaller
one-file EXEs; Dubber ships no new EXE (venv `pythonw.exe` via a `.lnk`), so nothing changes there [I]. Code signing
stays a separate, paid question.

## Open items for the Windows spike
pywebview 6.2.1 on 3.10 / 3.13 / 3.14 · H.264 `canPlayType` · file input · downloads · clipboard · localStorage
persisting · AppUserModelID + pinning · title-bar icon via WM_SETICON.

## Windows spike results (PLAN 5.1, #83 — PR #98, 2026-12-01)
`windows-latest` (Windows Server 2025), bundled python-build-standalone moved to
`%LocalAppData%\Programs\Дубляж тест\python`:

| Check | 3.10.22 | 3.13.18 | 3.14.10 |
|---|---|---|---|
| pip install Dubber + pywebview 6.2.1 (pythonnet 3.1.0 on 3.10, 3.2.1 on 3.13+) | ✅ | ✅ | ✅ |
| faster-whisper, ctranslate2 4.9.1, onnxruntime, sherpa-onnx import; `dubber.deps` | ✅ | ✅ | ✅ |
| Window on `edgechromium` (Edge 157) | ✅ | ✅ | ✅ |
| H.264 `canPlayType` → "probably" | ✅ | ✅ | ✅ |
| localStorage kept across two starts (`private_mode=False`, `storage_path`, **same port**) | ✅ | ✅ | ✅ |
| `navigator.clipboard.readText`, `<input type=file>`: API present (not exercised) | ✅ | ✅ | ✅ |
| AppUserModelID `Dubber.App` set | ✅ | ✅ | ✅ |

Notes: localStorage is per origin, so the port must stay fixed (Dubber's 7860). The runtime ships `vcruntime140.dll`
and `vcruntime140_1.dll`; `msvcp140.dll` comes only inside `numpy.libs`. The runner has the VC++ redistributable
installed, so whether the native packages load **without** it can't be shown here → the installer keeps the VC++
check (PLAN 5.4). Python output must be UTF-8 (`PYTHONUTF8=1`) or printing a Cyrillic path fails on a cp1252 console.
Not tested on CI: downloads (`ALLOW_DOWNLOADS`), a real clipboard read and file picker, the title-bar icon
(WM_SETICON), taskbar pinning, DPI scaling — Adam's PC test (5.11). The engine version comes from the user agent.
