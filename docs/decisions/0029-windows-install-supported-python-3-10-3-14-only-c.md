# ADR-029 — Windows install: supported Python 3.10–3.14 only, C++ runtime, no-winget fallback, self-repair

- **Status:** Accepted
- **Date:** 2026-10-28

- **Context:** Adam: "some package was missing" installing a few days ago. The Windows CI reproduced it: pip "No
  matching distribution found for onnxruntime>=1.17 (from versions: none)". **Cause:** Python 3.15 came out in
  October 2026; the launcher took any Python ≥ 3.10 and `py -3` picks the newest, and onnxruntime has no 3.15 build
  yet (same message with `pip --platform win_amd64 --python-version 3.15`; a plain venv on 3.12 on the same runner
  downloads it fine). The audit also found: onnxruntime and ctranslate2 import `MSVCP140.dll`/`MSVCP140_1.dll`
  (Python doesn't ship them; the CI image has them, so CI couldn't notice); a fresh Windows 11 may have no winget yet.
- **Decision:** `dubber.ps1` uses only 64-bit Python **3.10–3.14** (`$PythonMax`; `py -3.12` first), installs 3.12
  when none fits, and rebuilds a `.venv` made from an unsupported or missing Python. Raise `$PythonMax` (and
  `scripts/install.sh`) only after checking every component has a win_amd64 wheel for the new version. The Microsoft
  Visual C++ runtime (≥ 14.40) is checked every start and installed (winget, else `aka.ms/vs/17/release/vc_redist`,
  UAC prompt). Without winget Python (python.org 3.12.10, per user) and ffmpeg (gyan.dev, else BtbN, into
  `ffmpeg/` in the program folder — `config.use_local_ffmpeg` puts it on PATH; kept by the updater) are downloaded.
  Every start runs `python -m dubber.deps` (exit 1: components missing → `pip install -e .`; exit 2: a native module
  doesn't load → C++ runtime). A first install in a folder deeper than 90 characters without long paths enabled
  stops with a plain message. CI: new `clean-pc` job (`DUBBER_SETUP_TEST=1`: no winget, everything downloaded, folder
  and model cache with Russian names, a too-new venv rebuilt, a removed component repaired).
