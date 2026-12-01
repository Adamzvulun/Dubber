# ADR-051 — A real Windows installer: Inno Setup, a bundled Python, updates from GitHub Releases

- **Status:** Accepted (Adam, 2026-12-01, approved the researched best approach); confirmed by the Windows spike (PLAN 5.1, PR #98)
- **Date:** 2026-12-01

## Context
Adam: no console window, an installation "like a professional well built app that doesn't look like something cheap
and suspicious". Today a ZIP and a `.cmd` open a black PowerShell window that installs Python, ffmpeg, the VC++ runtime
and ≈1 GB of packages (ADR-025, ADR-029), and the app updates itself from `main` (ADR-024). Research:
[windows-installer.md](../research/windows-installer.md).

## Options considered
1. Freeze the app (PyInstaller / Nuitka) + an installer: native-wheel risk (ctranslate2, onnxruntime, sherpa-onnx),
   antivirus reputation, and a frozen app can't install the optional extras (CUDA, «Оригинал»).
2. **Inno Setup + a bundled python-build-standalone runtime + the app as `.py` files**: today's proven layout, without
   the system Python and the console.
3. Velopack: one-click installer and delta updates, but no wizard, 15–30 s hooks (no 1 GB install), extras outside its
   folder, .NET on CI.
4. MSI (WiX) / MSIX: no advantage; MSIX needs a trusted signature.

## Decision
- **`DubberSetup.exe` built with Inno Setup 7** in GitHub Actions (`windows-latest`) for every release: a wizard in
  Russian, English and Hebrew; per-user install without admin (`%LocalAppData%\Programs\Dubber`); a progress page
  that downloads and installs the components hidden (≈1 GB, retry on a bad connection); Start-menu and desktop
  shortcuts carrying AppUserModelID `Dubber.App` (ADR-050); an entry in Settings → Apps with a clean uninstall that
  asks whether to keep the videos.
- **Python:** python-build-standalone in the install folder; no system Python, no winget, no PowerShell.
- **User data** moves out of the program folder: finished videos to `Videos\Dubber`, settings, cache and models to
  `%LocalAppData%\Dubber`. Existing installs are migrated once.
- **Updates:** the app reads the latest **GitHub Release** instead of `main`: it downloads that version's app files
  (checksum), replaces them and runs a hidden pip step only when the pins changed. Same cadence as today (only a
  higher version). A new runtime ships as a new `DubberSetup.exe`, run silently by the app.
- **The website's download** becomes `DubberSetup.exe` (the ZIP stays as a fallback for one release).
- **Licence: MIT** (Adam, 2026-12-01; `LICENSE`). **No code signing** (Adam, 2026-12-01): not SignPath, not paid.
  Revisit if the "Unknown publisher" warning turns people away (SignPath is free for MIT projects; Azure Artifact
  Signing is closed to individuals outside the US and Canada; Certum ≈€69+/year).

### Addendum (PLAN 5.5, 2026-12-01): where the data lives and how it moves
- **Every Windows copy** (installed, or the old `Start Dubber.cmd` one after it updates) uses one layout: videos in
  `<Videos>\Dubber` (the Videos known folder), and `.env`, `glossary.txt`, `cookies.txt`, `work\`, the window's
  `window.json` + `webview\` and `dubber.log` in `%LocalAppData%\Dubber`. Models stay in the Hugging Face cache in
  the user profile; tools (`ffmpeg\`, `cloudflared\`) stay with the program. Linux and macOS keep the project folder.
  `DUBBER_*` variables still win.
- **Migration at start**, from the program folder and from an old folder the installer noted: each file moves only if
  the new place has none; folders merge child by child; nothing is overwritten or deleted that wasn't moved, so it is
  safe to repeat and to interrupt. What can't move stays where it was and is logged.
- **The installer notes the old folder:** before it replaces the old launcher's «Дубляж видео» shortcut, it saves that
  shortcut's working folder in `%LocalAppData%\Dubber\legacy-root.txt`.
- **Uninstall never deletes the videos.** Provisional (Adam away): instead of asking about the videos, an interactive
  uninstall asks whether to also delete the settings and cache (default: keep).

## Consequences
- Supersedes the install part of ADR-025 and ADR-029 (the PowerShell launcher) and the update source of ADR-024 once
  shipped. `Start Dubber.cmd` stays for one release as the migration path, then goes.
- Until signed, Windows still shows "Unknown publisher" and SmartScreen's "More info → Run anyway" for `DubberSetup.exe`
  (only that file; no console, no PowerShell, no scripts).
- New release-time dependency: Inno Setup on CI (free). Lock-in low: the app is still plain Python files.
