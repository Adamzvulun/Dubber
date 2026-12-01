# ADR-050 — Dubber opens in its own desktop window (pywebview + WebView2)

- **Status:** Accepted (Adam, 2026-12-01: "if after the research you think it's the best approach then I approve"); confirmed by the Windows spike (PLAN 5.1, PR #98)
- **Date:** 2026-12-01

## Context
Adam (2026-12-01): Dubber should open "as an app like any other app on the computer and not in the browser". Today
the shortcut opens a black PowerShell window that must stay open, and the UI opens as a browser tab at
`http://127.0.0.1:7860`. Research: [desktop-app.md](../research/desktop-app.md).

## Options considered
1. **pywebview** (BSD, ≈1 MB) showing the existing UI in an Edge WebView2 window; the server keeps running in the same
   Python process.
2. **Edge `--app` mode**: no dependency, but weak taskbar identity (may group under Edge) and Dubber can't tell when
   the window closes.
3. **Tauri / Electron / Qt WebEngine**: a separate shell, installer and build step, or 75–110 MB; rewrites the launcher
   and self-update (ADR-024).

## Decision
**pywebview with the WebView2 backend**, Windows only. One process: uvicorn in a thread, the window on the main thread.
The UI files (`dubber/web/`) stay the same and the phone keeps using them. The window has the Dubber icon and its own
taskbar button (AppUserModelID `Dubber.App` on the process and the shortcut). The installer's shortcut starts Dubber without a console, so no black window shows (ADR-051). If the window can't open (no WebView2 and no internet, a pywebview error), Dubber opens the browser as
today — a start never fails because of the window (like ADR-034).

## Consequences
- New dependencies `pywebview` and, through it, `pythonnet` (Windows only); the WebView2 Runtime is installed from
  Microsoft by the launcher on the rare Windows 10 PC without it.
- Settings kept by the browser (seen version, last choices, hidden jobs) start fresh once in the window (server-side
  settings in `.env` are unchanged).
- Closing the window stops Dubber (and the phone link), as closing the old black window did; a running dub asks
  first.
- A second start brings the open window to the front and exits, even when the open copy is an older version
  (a new version waits until that window is closed; updates restart the program themselves).
- `DUBBER_BROWSER` (any value) skips the window and opens the browser as before: the escape hatch if the window ever breaks.
- Reversible: the browser path stays as the fallback; removing the window is removing one module and a dependency.
