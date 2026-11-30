# ADR-025 — One-click Windows start: "Start Dubber.cmd" + a PowerShell script, Unicode shortcut

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** Adam: the installer still printed question marks and never created the shortcut; the user should
  click one icon that installs what's missing, creates a desktop shortcut with the program's own icon, and starts.
- **Cause (reproduced on Windows in CI):** Russian text inside `.bat` files depends on the console code page, and
  `WScript.Shell` saves shortcuts in the PC's ANSI code page — on non-Russian Windows the name «Дубляж видео» became
  `?????? ?????` and saving failed (the same message Adam saw).
- **Decision:** `Start Dubber.cmd` (ASCII only, one line) runs `scripts/windows/dubber.ps1` (UTF-8 with BOM, so
  Windows PowerShell 5.1 reads the Russian text). Every run: Python/ffmpeg via winget if missing, with PATH re-read so
  it continues in the same window; components once (`.venv/dubber-installed`; an existing working install is
  recognised); yt-dlp refreshed every 3 days; desktop + Start menu shortcut written through `IShellLinkW` (Unicode)
  with `dubber/assets/dubber.ico` (the site's logo, `tools/make_icon.py`); then the program. The old `.bat` files call
  the same script; files from the ZIP are unblocked. ASCII file name on purpose: Windows' ZIP extractor can garble
  non-ASCII names. CI job `windows-install.yml` installs, reads the shortcut back and starts via the `.cmd`.
- **Rejected:** fixing the `.bat` (code pages differ per PC); a compiled installer (.exe/MSI — signing, build step).
- **Follow-up (0.6.1, Adam's screenshot):** the window title was right but every Russian line — Python's too — showed
  `?`: the console used "Raster Fonts", which only has the system language's letters. The script now switches a raster
  font to Consolas (`SetCurrentConsoleFontEx`) before printing; a TrueType font the user chose is kept. CI can't render
  a console, so it only checks the helper compiles and runs in PowerShell 5.1.
