# Release checklist

A walk on Adam's PC running `dev` (Dubber has no hosted site), before the release PR goes into `main` — merging it ships to every PC on its next start. Copy this file to `releases/vX.Y.Z-checklist.md` for each release (or tick it in the release PR). Tick each line, or write what went wrong under it. Claude fixes what you find, with tests, before the release.

Do the walk on a phone first. Then repeat the lines marked 🖥 on a desktop browser.

## 1. Before the walk
- [ ] The full local checks pass (Dubber's list is in `.claude/CLAUDE.md`, Project facts).
- [ ] CI is green on the release PR, and the job logs show no skipped checks.
- [ ] `__version__` (`dubber/__init__.py`) and `pyproject.toml` bumped above `main`'s; the release's RU + EN notes in `dubber/changelog.json`.

## 2. A new user (15 minutes)
- [ ] 🖥 **Start Dubber from the desktop icon.** Good: the site opens, «Что нового» shows this release once.
- [ ] **Dub one short video.** Good: you always know what to do next, and the dub plays with subtitles.
- [ ] **On the phone** (once the phone version is on). Good: nothing is cut off, and every control can be tapped.

## 3. What this release changed
- [ ] One line per change in the release notes, each with a "Good:" result.

## 4. Last line
- [ ] **Anything that annoyed you, and any moment you didn't know what to do.** Write them here, however small:

&nbsp;

## After the release (Claude's lines, for Adam to run)
- [ ] Tag `main` with the version.
- [ ] On a PC: restart Dubber, check it updated to the new version, dub one short video.
