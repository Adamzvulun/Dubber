# Windows installer, packaging, updates and signing (research, 2026-12-01)

Adam (2026-12-01): "remove the cmd window … make the installation like a professional well built app that doesn't look
like something cheap and suspicious … choose the right frameworks". Today: `Dubber.zip` → `Start Dubber.cmd` → a black
PowerShell window installs Python, ffmpeg, the VC++ runtime and ≈1 GB of pip packages (10–15 min), makes shortcuts
and starts the server; the self-update downloads `main` (ADR-024).

[V] read at the source · [S] search snippet only · [K] general knowledge, to test on Windows CI.

## 1. Packaging Python (no system Python)
| Option | Verdict |
|---|---|
| PyInstaller onedir (6.22.3, GPLv2+ with exception) [V] | Freezing faster-whisper/ctranslate2/onnxruntime/sherpa-onnx together has no clean recipe; forum reports of stale MSVCP140.dll, ctranslate2 DLL lookup, missing cuBLAS [S]. A frozen app can't pip install the optional extras (CUDA, «Оригинал»). Onefile is the usual antivirus trigger [S]. |
| Nuitka standalone (AGPLv3 + runtime exception) [V] | Same native-wheel risk, slow CI compile. |
| Briefcase | MSI on the python.org embeddable package [V]; silent on runtime pip and native wheels. |
| python.org embeddable ZIP | No pip: "Using pip … is not supported with this distribution" [V]. |
| **python-build-standalone** (uv's managed Python; release 20261124) [V] | A full CPython with pip, unpacked into a folder. Relocatability not documented → test. **Chosen.** |

Best fit: a real interpreter inside the install folder with the pinned dependencies installed into it — today's
layout minus the system Python and the console. App code stays plain `.py` files. Optional extras (CUDA, torch) keep
installing at runtime, hidden (`CREATE_NO_WINDOW`).

## 2. Installer builder
- **Inno Setup 7.1.1 (2026-10-28)** [V]. Free "for any purpose, including commercial applications" (licence.txt) [V].
  7.0 adds a new built-in wizard style [V]. Used by Ollama for Windows (`app/ollama.iss`) [V].
  - Per-user without admin (`PrivilegesRequired=lowest`, `%LocalAppData%\Programs`), an entry in Settings → Apps,
    Start-menu/desktop shortcuts (with `AppUserModelID`), wizard translations incl. Russian and Hebrew [K].
  - Downloads during setup with a progress page (download support, 6.1+/6.5) and hidden `Exec` steps [V/K].
- **Velopack** (MIT; Python SDK `velopack` 1.2.161, 2026-09-29) [V]: a one-click installer (no wizard), delta
  updates. Hooks time out after 15–30 s — can't host a 1 GB pip install; extras must live outside its `current`
  folder; a GitHub update source in the Python SDK is not documented; needs the .NET SDK on CI [V]. Not chosen; revisit
  for delta updates.
- NSIS, WiX/MSI: possible, no advantage here. MSIX needs a trusted signature [K].

## 3. Updates
Keep the in-app update of the app code, but read it from the versioned **GitHub Release** (`release.yml` already
publishes one per version) instead of the `main` ZIP: an `app-X.Y.Z.zip` with a SHA-256, extracted into the install
folder; a hidden pip run only when the pins changed. The cadence is the same as today (PCs update only to a higher
version). A new `Setup.exe` is needed only when the Python runtime changes; the app runs it with
`/VERYSILENT /SUPPRESSMSGBOXES /CLOSEAPPLICATIONS` [K].

## 4. Code signing ("Unknown publisher", SmartScreen, Smart App Control)
- **Azure Artifact Signing** (ex Trusted Signing), from $9.99/month [V]: organizations in Israel are eligible, but
  "Individual developers must be located in the United States or Canada" [V, MS Learn 2026-11-20]. Not open to Adam
  as an individual.
- **SignPath Foundation**: free for open source [V]: an OSI-approved licence, no proprietary parts, maintained,
  built verifiably in CI. The publisher shown is "SignPath Foundation". Dubber had no LICENSE file (MIT added 2026-12-01).
- **Certum Open Source Code Signing**: ≈€69/year (software) to €359 (with card) [S, conflicting prices].
- "EV certificates no longer bypass SmartScreen"; any new certificate shows a warning until reputation builds,
  "several weeks and hundreds of clean installs" [V, MS Learn]. Smart App Control lets signed apps run; unsigned ones
  are blocked unless they have reputation [V].
- Only `Setup.exe` needs signing in this design (the shortcut starts the bundled `pythonw.exe`, signed by the PSF [K]).

## 5. Downloads and ffmpeg
- `Setup.exe` small (runtime + app code); the ≈1 GB of dependencies download during setup with a progress bar,
  from a pinned requirements file with hashes; retry on a flaky connection. Models stay first-use, as today.
- ffmpeg: downloading it at install time (as today) rather than bundling [opinion, not legal advice]. gyan.dev builds
  are GPLv3 static; BtbN has LGPL variants [V]. Keep the licence text and a source link in the About/licences.

## 6. Must be tested on windows-latest
Silent install/uninstall without admin in a path with spaces and Cyrillic; no visible console at any step;
python-build-standalone relocated; faster-whisper, ctranslate2, onnxruntime, sherpa-onnx import; the VC++ runtime
(app-local DLLs vs the redistributable, which asks for admin); the pywebview window; an update replacing app files
while extras survive; shortcuts with the AppUserModelID; the Apps entry; what uninstall keeps (models, videos).

## Spike result (PLAN 5.1, PR #98)
Inno Setup (Chocolatey) compiled a script with RU/EN/HE wizard languages; `/VERYSILENT /CURRENTUSER` installed to
`%LocalAppData%\Programs\…` without admin, ran a `runhidden` step, registered the HKCU uninstall entry (its
DisplayName is "<AppName> version <x>") and the uninstall removed the installed files (files a `[Run]` step creates are not tracked; poll for the folder
instead of sleeping in the real installer's test). ADR-051 confirmed.
