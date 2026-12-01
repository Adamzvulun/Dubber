# DubberSetup.exe (Inno Setup)

The Windows installer (PLAN 5.4, [ADR-051](../docs/decisions/0051-windows-installer.md)): a per-user install into
`%LocalAppData%\Programs\Dubber` with no admin rights and no console window. The wizard is in Russian, English and Hebrew.

Layout after install:
- `{app}\python\`: python-build-standalone (the exact version is `PYTHON_VERSION` in the workflow)
- `{app}\app\`: the program files (`git archive`, without the export-ignored paths)
- `{app}\app\ffmpeg\bin\`: ffmpeg and ffprobe, downloaded during setup
- `{app}\install.log`: pip's log

During setup, on a progress page, the installer:
1. downloads ffmpeg. It also downloads the VC++ runtime (14.40+) and WebView2, but only when they're missing;
2. installs `pip install setuptools -e {app}\app` (setuptools for the self-updater's `--no-build-isolation`), trying 3 times, then asks to retry or cancel.

If that fails, setup exits with code **10**. The files and the Apps entry stay (half installed); running setup again
finishes the install.

Downloads are not checksum-pinned: ffmpeg is a rolling build, and the VC++ runtime and WebView2 come from Microsoft's
own links, over HTTPS, as with the old launcher.

Uninstall removes `{app}\python` and the files pip created. The videos in `Videos\Dubber` always stay; an interactive
uninstall asks whether to also delete the settings and cache in `%LocalAppData%\Dubber` (default: keep).

Before it replaces the old launcher's «Дубляж видео» shortcut, setup notes that shortcut's folder in
`%LocalAppData%\Dubber\legacy-root.txt`; Dubber moves the videos and settings from there on its first start
(`dubber/migrate.py`).

## Build locally (Windows)
1. Install [Inno Setup 7](https://jrsoftware.org/isdl.php). Chocolatey only has version 6.
2. Prepare `installer\build\` (git-ignored):
   ```powershell
   pip install uv
   uv python install 3.13.18 --install-dir $env:TEMP\pbs
   Copy-Item $env:TEMP\pbs\cpython-3.13.18-* installer\build\python -Recurse
   Remove-Item installer\build\python\Lib\EXTERNALLY-MANAGED  # a private Python: pip and the updater must work
   git archive --format=zip -o $env:TEMP\app.zip HEAD
   Expand-Archive $env:TEMP\app.zip installer\build\app
   ```
3. Compile, with the version from `dubber/__init__.py`:
   `& "$env:LOCALAPPDATA\Programs\Inno Setup 7\ISCC.exe" /DAppVersion=0.14.1 installer\dubber.iss`. The ISCC path depends on where Inno Setup was installed.
   The output is `installer\Output\DubberSetup.exe`.

## CI
`.github/workflows/installer.yml` runs on PRs that touch `installer/`, `dubber/` or `pyproject.toml`. It can also be
called by another workflow (`workflow_call`). The job:
1. builds the installer and uploads it as the `DubberSetup` artifact;
2. installs it silently into a path with spaces and Cyrillic;
3. checks `dubber.deps`, ffmpeg, both shortcuts, the shortcut's AppUserModelID and the Apps entry;
4. starts the program and waits for `/api/version`;
5. uninstalls it and checks that `{app}\python` is gone.
