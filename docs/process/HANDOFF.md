# Handoff for the next Claude session

How to use this file: at the end of a session, add a numbered item at the top of "State right now" saying what just happened, and keep "Next" in order. Read [STATUS](STATUS.md) first.

- **Latest:** 2026-11-30: the factory kit added to Dubber (ADR-046).

## /away 2026-12-01 (2): PLAN Phase 5, Dubber as a real desktop app (epic #82)

Session start: graphify 0.9.108, graph fresh, ponytail on, 12 tasks since retro → retro 2 run (proposals #6–#9).
Adam: MIT licence, no code signing, go on Phase 5 (ADR-050 window, ADR-051 installer).

### Decisions while Adam was away
1. **Copyright holder in LICENSE: "Adamzvulun and the Dubber contributors"** (the public handle, no personal name; the
   repo is public). Undo: edit `LICENSE`.
2. **pyproject keeps `license = { text = "MIT" }`** instead of the SPDX string: the string needs setuptools ≥ 77 and the
   self-update reinstalls with each PC's older setuptools (reviewer). Undo: switch once Phase 5's bundled Python ships.
3. **All work on the session branch `claude/practical-cannon-rtnycf`**, one PR at a time (the environment allows pushes
   only there). Undo: n/a.
4. **The spike's Windows CI job is a new workflow (`desktop-spike.yml`)** that runs only on PRs touching `tools/spike/`:
   PLAN 5.1 names it; it changes no existing CI rule. It goes away with the spike. Undo: delete the file.
5. **Retro 2:** small proposals #7–#9 applied; #6 (review wording in CLAUDE.md) waits for Adam — the rule itself is
   already followed from now on.
6. **Installer (5.4): Inno Setup 7.1.1 from the official GitHub release, SHA-256 pinned** (Chocolatey has only 6.x).
   Undo: change `INNO_*` in `installer.yml`.
7. **App name in Settings → Apps "Dubber", shortcut «Дубляж видео»** (provisional: the guides quote the shortcut).
   Undo: `AppName` / `[Icons]` in `installer/dubber.iss`.
8. **ffmpeg, VC++ and WebView2 downloads are not checksum-pinned** (ffmpeg is a rolling build; the same trust as the
   old launcher). Undo: n/a.
9. **The bundled Python's `EXTERNALLY-MANAGED` marker is removed at build time**, so pip, the self-updater and
   `dubber.deps` work unchanged (a private Python; PEP 668 allows it). Undo: put back `--break-system-packages`.
10. **An installed copy no longer runs the old launcher's `-ShortcutOnly`** (it had replaced the installer's shortcut).
11. **Lifecycle (5.3): a second start brings the open window forward and exits, even if that copy is older**
    (ADR-050); the close question takes the UI language once, when the page loads. Undo: `app.main()` / `window.run()`.
12. **Data (5.5): one layout for every Windows copy** (`Videos\Dubber`, `%LocalAppData%\Dubber`), so data moves
    wherever it is; a folder set by `DUBBER_WORK_DIR`/`DUBBER_OUTPUT_DIR` is not moved. Undo: `config.data_dirs`.
13. **Provisional: uninstall never deletes the videos, asks only about settings and cache** (ADR-051 had "asks about
    the videos"). Undo: `CurUninstallStepChanged` in `installer/dubber.iss`.
14. **Updates (5.6) read `releases/latest/download/latest.json`** (no GitHub API, no rate limit); the setup for a new
    Python also has a checksum (`setup_sha256`) and restarts Dubber when done (`/LAUNCH=1`). Uninstall removes the
    whole `{app}\app` (program files only since 5.5). Undo: `dubber/update.py`.
    Reviewer change: uninstall removes the program files in `{app}\app` but keeps the user-data names there.

15. **Release (5.8):** `release.yml` builds `DubberSetup.exe` through `installer.yml`, so a release is published only
    after the full Windows install/update/uninstall test passes; `Dubber.zip` stays one more release. The site buttons
    point at `DubberSetup.exe` (on dev.ledubber.com they 404 until 0.15.0 is released). Undo: `release.yml`, `site/`.

16. **Guides (5.9) quote each language's own setup labels** ("Launch Dubber", «הפעל את Dubber») and say a browser tab
    is fine when the window can't open. Undo: `README.md`, `site/`.
17. **QA and release (5.11):** spike deleted; 0.15.0 bumped with RU/EN notes; the release PR into `main` is left open
    for Adam (/away never merges into `main`). No second retro this run (one per /away). Undo: close the release PR.

**Known intermittent (CI):** `windows-install.yml` "phone" step — Cloudflare's free quick tunnel sometimes doesn't
start on the runner ("the tunnel did not start"; twice on 2026-12-01, passed on the next run). An outside service, not
our code; if it keeps happening, retry the tunnel start in that step.

## /away 2026-12-01: PLAN Phase 3, the app in the website's look (epic #44)

Session start: graphify 0.9.108, graph fresh, ponytail on, 8 tasks since retro (no retro due).

### Decisions while Adam was away
1. **Dark only in the app** (confirmed by Adam 2026-12-01): the site is dark only by Adam's call; "look like the website" read as the
   same. Undo: restore the light tokens from `styles.css` before Phase 3 (git history).
2. **Restyle, not rebuild** (ADR-048): same markup, class names and every label, so the README guides stay true.
   Undo: n/a (smallest option).
3. **Fonts self-hosted** in `dubber/web/fonts/` (Inter Tight, JetBrains Mono, OFL) instead of Google Fonts: the
   site's fonts, offline-safe, no request to Google. Undo: put the Google link back.
4. **Ribbon art only behind the home hero, static** (confirmed by Adam 2026-12-01): a tool shouldn't animate while you work. Undo:
   add the site's drift animation.
5. **One PR per task into `dev`; the release PR (version bump, changelog) stays open for Adam** (`/away` rules; since 2026-12-01 Adam lets Claude merge releases).
6. **3.2–3.5 done inline by the orchestrator** (not a builder): after 3.1's tokens, each view needed only a few CSS
   lines; screenshots first, change what still differed. Undo: n/a.
7. **Notices in Settings: hairline panel with an amber edge** instead of an amber fill (the site has no tinted
   boxes). Undo: `.notice` background back to `color-mix(var(--warn) 12%)`.

### Done
- 3.1 [#51](https://github.com/Adamzvulun/Dubber/pull/51), 3.2 [#52](https://github.com/Adamzvulun/Dubber/pull/52),
  3.3 [#53](https://github.com/Adamzvulun/Dubber/pull/53), 3.4 [#54](https://github.com/Adamzvulun/Dubber/pull/54),
  3.5 [#55](https://github.com/Adamzvulun/Dubber/pull/55), 3.6 QA (this PR) — all in `dev`.
- QA: axe 0 on home, library, watch, settings (6 stub states), empty library, RU + EN, 360 + 1280; phone app at 390
  px (RU + EN) axe 0, no sideways scroll. Fixed in QA: the hero art covered the bottom of the phone bar / "What's new"
  card (it started 70 px above its view).
- Release PR [#58](https://github.com/Adamzvulun/Dubber/pull/58) merged into `main` by Claude with Adam's explicit approval (2026-12-01): 0.14.0 is live.
- Retro 1 ran; Adam approved all five proposals (2026-12-01); applied as `improve:` commits 91d2e9e…256da37 (CHANGELOG.md).
- Adam (2026-12-01): parts of the app may be rebuilt, not only restyled, where needed — Phase 4.
- Phase 4 done (epic #61): 4.1 phone header fits in Russian ([#65](https://github.com/Adamzvulun/Dubber/pull/65)),
  4.2 What's new folds earlier versions ([#66](https://github.com/Adamzvulun/Dubber/pull/66)), 4.3 Settings index on
  wide screens ([#67](https://github.com/Adamzvulun/Dubber/pull/67)); released as 0.14.1 (Adam approved merging
  releases, 2026-12-01).
- The "Google echoed English" backlog bug was not a bug (a misread check of the cache's `text` field); removed.

## State right now
1. 2026-11-30: the factory kit ([Adamzvulun/setup](https://github.com/Adamzvulun/setup)) added on
   `claude/practical-cannon-rtnycf`: agent team, commands, kit skills, graphify, `.claude/improve/`. Docs moved to the
   kit's layout: `docs/process/` (STATUS, PLAN = open tasks, ROADMAP = the old PLAN, PROGRESS, HANDOFF, WORKFLOW),
   `docs/decisions/` (DECISIONS.md split, one file per ADR, + ADR-046), `docs/research/RESEARCH.md`; `kanban/` removed
   (open cards → PLAN tasks; history in git); root `CLAUDE.md` → `.claude/CLAUDE.md` Project facts.
- `main` = v0.13.0. `dev` created from `main` and is the default branch. The kit went in via PR #30 (`dev`) and
  #31 (`main`); Adam allowed Claude to merge both (2026-11-30).
- Labels created (`type:*`, `prio:*`, `track:*`, `waiting:adam`); issues #24–#29 = PLAN tasks 1.1–1.6. Stale PR #12 closed.

- The website is live at https://ledubber.com/ (Vercel, ADR-049; it was https://adamzvulun.github.io/Dubber/) (EN, `ru/`, `he/`); release v0.13.0 carries
  `Dubber.zip` (`release.yml`). `pages.yml` deploys via `workflow_run` after CI/Release on `main`, because the
  `github-pages` environment only allows the default branch (`dev`); Actions re-run/dispatch return 403 to Claude.

## Next (in order)
1. `docs/process/PLAN.md` from the top (most tasks wait on Adam first).

## Things the next session should know
- Old PRs, ADRs and PROGRESS entries cite `docs/DECISIONS.md` and `kanban/…`: those files moved or were removed;
  git history has them. Headings in `docs/decisions/` keep the `ADR-NNN` names the code cites.
- The session-start hook now also installs graphify (pinned) and builds `graphify-out/` (git-ignored).
