# The plan

How to use this file: it is the work order. Whoever builds next works through it top to bottom and ticks tasks off here.
The milestones and their history are in [ROADMAP.md](ROADMAP.md); current state in [STATUS.md](STATUS.md). Each task's GitHub
issue is beside its title (label `waiting:adam` while a 🚧 gate is open).

## How to work this plan

1. **Order.** Take the phases in turn, and inside a phase the tasks in the order listed.
2. **Gates.** A 🚧 gate is a point where only Adam can act. Do everything up to it, write the question where the task
   says, and keep working on the next task that doesn't depend on it.
3. **Definition of done for every task:** its "Done when" list is true; tests cover the new behavior; the full local
   checks pass (`.claude/CLAUDE.md`, Project facts); docs are updated in the same PR; the PR is merged into `dev`; the
   task's box is ticked here.
4. **If a task turns out wrong or impossible,** don't drop it quietly. Write what you found under the task and propose
   the change.
5. **Keep the place.** After every merged PR, tick the task here.

## Phase 1 — Open work (from STATUS "Next steps" and the old `kanban/` cards, 2026-11-30)

### ☐ 1.1 (#24) · Adam checks 0.13.0 on his RTX 5060 Ti (ADR-045, merged in PR #23)
- 🚧 The window should say «Видеокарта NVIDIA готова и для отделения голоса» once (≈2 GB download), then «Отделяю
  голос на видеокарте» in a dub. Ask how long the «Голос диктора» step took before/after.
- Check the `Windows install` CI job's ADR-045 step.
- **Done when:** Adam confirms voice removal runs on the card, or the failure is a task here.

### ☐ 1.2 (#25) · «Оригинал»: weak points and the American accent (ROADMAP M11, ADR-036…044)
Adam (2026-10-30), after 0.11.0: "work on improving the weak points you mentioned, also sometimes the dubbed version,
for example Russian, is said with an American accent — not good."
- 🚧 **First his re-dub report** (the same Men-in-Black scene, «Оригинал», background on): each person one voice? soft
  line edges? interruptions natural? the window's «Голоса: в видео говорят N» right? Useful from him: that line,
  «проверено на слух … неразборчиво осталось N», total time, `timing.json` (lines carry `speaker`) and
  `work/<id>/clips_original_ru/check.json` (text only — fine to share; never the audio/video of third-party films).
  It may change the order below.
- **One-word lines** ("Да.", "Правда?") can come out as babble (OmniVoice is weak on very short text). Clean test lines
  were fine at the current floor (1 seed), so look at the reference audio of his babbled lines (`check.json` + the line
  times). Other ideas: speak the word with the same speaker's neighbouring line and cut it by word timings; a longer
  minimum duration; reuse the speaker's last good clip. Measure on the sandbox CPU first (STATUS gotchas).
- **Foreign speech inside the original:** done in 0.12.0 (ADR-042).
- **True crosstalk** (two people at once): Whisper writes only the louder one. Needs speech separation — big; offer,
  don't build unasked.
- **The American accent:** the copied voice keeps the reference's accent (OmniVoice copies timbre *and* accent). The
  0.12.0 fix (ADR-043: re-speak natively + convert) was taken out in 0.12.1 (ADR-044) — Adam didn't like it, so this is
  open again. Research and measure before proposing: Edge Russian voice + voice conversion (OpenVoice v2 tone-color
  converter, Seed-VC — licence, size, speed, quality); OmniVoice settings that reduce accent transfer; shorter
  references. Whisper's read-back can't hear accent — compare by ear on samples Adam rates, or a language-ID score.
- **Done when:** Adam rates the new samples better than 0.13.0 on his own clips.

### ☐ 1.3 (#26) · Switch the phone version on (ADR-033, built in 0.10.0)
- 🚧 Adam (a) creates a free Cloudflare account, opens "Workers & Pages" once (choose the `workers.dev` name), makes an
  API token from the template "Edit Cloudflare Workers" and adds GitHub secrets `CLOUDFLARE_API_TOKEN` +
  `CLOUDFLARE_ACCOUNT_ID`; (b) sends the address `https://dubber.<name>.workers.dev`.
- Then: set `phone.MAILBOX_URL` in a small PR (until then «Телефон» says "not switched on yet"); merge →
  `deploy-phone.yml` deploys (check its log: KV namespace made, `wrangler deploy` ok); he pairs his Samsung (QR), dubs
  with the PC on and off; an iPhone if at hand. If quick tunnels prove flaky → named tunnel (ADR-033 "Risks").
- **Done when:** a link pasted on Adam's phone is dubbed on the home PC, both with the PC on and queued while it's off.

### ☐ 1.4 (#27) · Real TikTok / Instagram Reel / Facebook links without a login (ADR-031, ADR-032, built in 0.9.0)
- 🚧 Adam tries real links (unreachable from the sandbox). Ask what the job card said for any failure: login-only →
  «Вход на сайты»; rate limit → wait an hour; Instagram often failing → propose the in-program login window (ADR-032
  "Next") — ask first.
- **Done when:** Adam's real public links dub without a login.

### ☐ 1.5 (#28) · Father's Windows 11 PC
- 🚧 Fresh install (Visual C++ prompt → «Да»), a dub with both subtitle switches (ADR-029, ADR-030). His RTX 3050 has
  4 GB — no «Оригинал» there, but Whisper on the card (0.10.1) applies.
- **Done when:** Adam confirms it installs and both switches work.

### ☐ 1.6 (#29) · Translation / timing felt worse after the language work (ROADMAP M6)
- 🚧 Waiting for Adam's files in `dev-uploads/` (its README lists what). Re-check against today's build first: much has
  changed since (ADR-021, ADR-042).

## Phase 1b — A landing page to download Dubber (Adam, 2026-11-30; [discovery 01](../discovery/01-landing-page.md))

Adam picked (2026-11-30): **A + C**, `adamzvulun.github.io/Dubber/` for now (a domain later), the name **Dubber**,
**English by default** with Russian and Hebrew. Built in one PR (ADR-047):

### ☑ 1b.1 · ADR-047: hosting, download, languages (orchestrator)
- **Done when:** the ADR records the picks and the proposed decisions in discovery 01.

### ☑ 1b.2 · Release workflow: `Dubber.zip` on every version bump (builder, sonnet/medium)
- `.github/workflows/release.yml`: when `__version__` in `main` rises, build a lean `Dubber.zip` (the files the PCs
  run, one top folder) and publish GitHub Release `vX.Y.Z` with it. Self-update (`main`, ADR-024) unchanged.
- **Done when:** a test checks the ZIP's contents; a dry run on a branch builds it; `…/releases/latest/download/Dubber.zip`
  resolves after the first release.

### ☑ 1b.3 · The site: the English page (default) from the chosen design (builder, sonnet/medium)
- `site/ru/index.html` + `site/styles.css` + self-hosted fonts + logo; a real screenshot of Dubber in the hero
  (stub server, a video we may show); the install steps show both Windows dialogs and the Smart App Control help.
- **Done when:** desktop + 390 px screenshots look right; no horizontal scroll; keyboard focus visible; dark mode.

### ☑ 1b.4 · Russian and Hebrew pages (builder, sonnet/medium; parallel with 1b.5)
- `site/en/`, `site/he/` (`dir="rtl"`, logical CSS), `hreflang` links, the root picks by browser language.
- **Done when:** RTL screenshots right; every link works in all three.

### ☑ 1b.5 · Pages workflow (builder, sonnet/low; parallel with 1b.4)
- `.github/workflows/pages.yml`: on merges to `main` and on a published release, write the version into the pages and
  deploy `site/`. It runs on `workflow_run` after CI/Release on `main` (the `github-pages` environment only lets the
  default branch `dev` deploy), then checks out main's commit.
- **Done when:** the site is live at its address with the current version. ✅ Live 2026-11-30, version 0.13.0.

### ☑ 1b.6 · Tests and review (tester, sonnet/medium → reviewer, sonnet/high)
- Playwright: 3 languages × desktop/phone screenshots, link check, an accessibility check; then the review gate.

### ☐ 1b.7 · README and docs point to the site (scribe, sonnet/low)
- The README download links → the site (keep the direct ZIP as a fallback); RU + HE guides; STATUS, PROGRESS; a
  `dubber-docs` line "the site matches the app".

**Costs, data, lock-in:** free (GitHub Pages + Releases). Paid only if Adam wants a domain (~$10–15/year) or, later, a
signed installer. No visitor data collected; fonts self-hosted so no visitor IPs go to Google. Lock-in low: plain
static files, movable to Cloudflare Pages.

## Phase 3 — The app in the website's look (Adam, 2026-12-01; epic #44, [discovery 02](../discovery/02-app-redesign.md), ADR-048)

Restyle `dubber/web/` to the website's tokens and components; dark only; self-hosted fonts; labels unchanged. One PR
into `dev` per task, built while Adam is away (`/away`); the release PR waits for Adam.

### ☑ 3.1 (#45) · Foundations: tokens, dark only, fonts, buttons and controls (builder, opus/high)
- **Done when:** every view uses the new tokens; the page loads nothing from another site (test); the phone build
  carries the fonts; full local checks pass.
### ☑ 3.2 (#46) · Shell: floating header, footer, What's new, phone bar (builder, sonnet/high; after 3.1)
- **Done when:** 360–1440 px without horizontal scroll; axe 0; labels unchanged.
### ☑ 3.3 (#47) · Home: hero, dub form, job cards, recent videos (builder, sonnet/high; after 3.2)
- **Done when:** every job state from the stub server checked at 360 and 1280; axe 0.
### ☑ 3.4 (#48) · Library and watch pages (orchestrator inline; after 3.3)
- **Done when:** screenshots at 360 and 1280; axe 0; transcript click and delete still work.
### ☑ 3.5 (#49) · Settings, dialogs, empty states (orchestrator inline; after 3.4)
- **Done when:** every settings state the stub can show checked; axe 0.
### ☑ 3.6 (#50) · QA, DESIGN.md, release notes (orchestrator inline → reviewer)
- **Done when:** axe on every view RU + EN at 360 and 1280; phone mode at 390 px; DESIGN.md rewritten; changelog
  drafted; release PR open for Adam.

## Phase 4 — Rebuild what a restyle could not fix (epic #61)

Adam, 2026-12-01: "You CAN rebuild if needed (I think some is necessary)". Audit of 0.14.0 at 320–1280 px.

### ☑ 4.1 (#62) · Phone header fits in Russian (orchestrator inline)
- **Done when:** no header overflow 320–414 px RU + EN; every page's scrollWidth = viewport; axe 0.
### ☑ 4.2 (#63) · What's new: the new version, earlier ones folded (orchestrator inline)
- **Done when:** only the newest unseen version is open; skipped versions behind a disclosure; RU + EN strings; axe 0.
### ☑ 4.3 (#64) · Settings: section index beside the panels (orchestrator inline)
- **Done when:** wide screens show a sticky index of the panel headings that marks the panel in view; phones keep one
  column; no new labels; axe 0 at 360 and 1280.

## Phase 5 — Dubber as a real desktop app (Adam, 2026-12-01; epic #82, ADR-050, ADR-051)

Research: [desktop-app.md](../research/desktop-app.md), [windows-installer.md](../research/windows-installer.md).
Dubber installs from a **`DubberSetup.exe` wizard** (Inno Setup, per-user, no admin, no console window ever), opens in
**its own window** with its own taskbar icon (pywebview + WebView2), keeps its data in normal Windows folders and
updates from GitHub Releases. The browser stays as the window's fallback; the phone is unchanged. Adam approved the
researched approach (2026-12-01): MIT licence, no code signing.

### ☑ 5.1 (#83) · Windows spike: window, bundled Python, Inno build (builder, sonnet/medium)
- A throwaway job on `windows-latest` that runs on its own PR (Claude cannot start `workflow_dispatch` runs), Python
  3.10 / 3.13 / 3.14: pywebview window (H.264, storage, file input, downloads, clipboard, AppUserModelID);
  python-build-standalone in a path with spaces and Cyrillic (pip, the native packages import, VC++ DLLs app-local);
  a minimal Inno Setup script installs silently without admin and shows no console.
- **Done when:** a pass/fail table in the research docs; ADR-050/051 confirmed or changed. Gates everything below.
- Delete `tools/spike/` and `desktop-spike.yml` in 5.11 (QA) once the real installer job covers them.
### ☑ 5.2 (#84) · `dubber/window.py`: the window around the server (builder, sonnet/high; after 5.1)
- Server thread + window on the main thread; a "Starting…/Updating…" screen; persistent storage; downloads; outside
  links in the browser; size/position remembered; AppUserModelID + icon; any window error → the browser.
- **Done when:** unit tests with a fake `webview`; full local checks; the Windows CI job opens the window.
### ☑ 5.3 (#85) · Lifecycle: close, update, second start (builder, sonnet/high; after 5.2)
- Closing during a dub asks first (RU/EN); closing stops the server and the phone tunnel; an update restarts into the
  window; a second start brings the open window to the front.
- **Done when:** tests for each path; no python process left after closing (Windows CI).
- Done (tests for each path, fakes for pywebview). "No python left after closing" on real Windows moves to 5.11's QA
  (closing the real window from CI needs a UI driver); the installer CI already proves the uninstall stops it.
### ☑ 5.4 (#86) · Installer: `DubberSetup.exe` with Inno Setup (builder, opus/high — from-scratch design; after 5.1)
- Wizard RU/EN/HE; `%LocalAppData%\Programs\Dubber`; bundled Python; a progress page that downloads ffmpeg and the
  components hidden (retry); VC++ runtime; WebView2 if missing; shortcuts with `Dubber.App`; Apps entry; uninstall
  asks about the videos.
- **Done when:** CI builds it, installs silently (spaces + Cyrillic path), starts Dubber in its window, uninstalls.
- Done in PR #101 (`installer/`, `installer.yml`). "Uninstall asks about the videos" moves to 5.5, when the videos
  leave the program folder.
### ☑ 5.5 (#91) · User data out of the program folder + migrating existing installs (builder, sonnet/high; after 5.2)
- Videos → `Videos\Dubber`; settings, cache, models → `%LocalAppData%\Dubber`; a one-time, repeat-safe migration of
  the `Start Dubber.cmd` layout (never lose a video or a setting).
- **Done when:** tests with fake folders (partial, repeated runs); Windows CI migrates an old-layout install.
- Done in PR #103 (`dubber/migrate.py`, ADR-051 addendum). Uninstall never deletes videos; it asks about settings and
  cache (provisional, Adam away).
### ☑ 5.6 (#92) · Updates from GitHub Releases instead of `main` (builder, sonnet/high; after 5.4, 5.5)
- The latest Release's app files with a SHA-256; hidden pip only when pins change; a new runtime → the new
  `DubberSetup.exe` run silently; extras survive.
- **Done when:** tests with a fake release (newer, same, bad checksum, offline); Windows CI update run.
- Done: `latest.json` {version, app, sha256, runtime, setup, setup_sha256} is the contract 5.8's `release.yml` must
  write; the setup runs only with a matching checksum and restarts Dubber (`/LAUNCH=1`).
### ☑ 5.7 (#87) · The UI inside the window (builder, sonnet/medium; after 5.2, parallel with 5.3–5.6)
- «Скачать» saves files; outside links open in the browser; «Вставить» works; no "keep the black window open" texts.
- **Done when:** stub-server browser checks still pass; i18n RU+EN; axe 0.
### ☑ 5.8 (#93) · Release pipeline + website download (builder, sonnet/medium; after 5.4, 5.6)
- `release.yml` on `windows-latest` builds `DubberSetup.exe` and `app-X.Y.Z.zip` per version; the site's buttons
  point at `DubberSetup.exe`; `Dubber.zip` stays one release as a fallback.
- **Done when:** a test-tag run produces both files; `test_site.py` checks the address.
- Done: `release.yml` reuses `installer.yml` (build + full Windows test), then publishes `DubberSetup.exe`,
  `app-X.Y.Z.zip`, `latest.json` and `Dubber.zip`. Not run end to end yet: a manual run is refused in the Claude
  sandbox (403), so the first real run is the 0.15.0 release — check its assets before announcing it (5.11).
  The site's button goes live with the merge, the release ~20 min later (Windows test): the button 404s in between.
### ☑ 5.9 (#88) · Guides and website text (scribe, sonnet/low; after 5.3–5.8)
- README RU + HE guides, `docs/README.ru.md`, troubleshooting, the site's install steps (EN/RU/HE): run the installer,
  Dubber opens in its window; STATUS, DESIGN.
### ☑ 5.10 (#94) · Licence (orchestrator inline)
- Adam: **MIT**, **no signing** (2026-12-01). `LICENSE` added; signing can be revisited (ADR-051).
### ◐ 5.11 (#89) · QA and release 0.15.0 (tester, sonnet/medium → reviewer, sonnet/high; Adam tests on his PC)
- Windows CI end to end; Adam: install from the site, the window, pin to taskbar, a real dub, play, download, the
  phone connects, an update, uninstall. Changelog RU + EN, version bump, release.
- Done (Claude): Windows CI green end to end on every Phase 5 PR (installer, install, clean-pc); `tools/spike/` and
  `desktop-spike.yml` deleted; 0.15.0 bump + RU/EN changelog; release PR `dev` → `main` open. Left for Adam: merge
  the release PR, check the release's assets, the on-PC checklist (STATUS "Not verified yet").

**Order:** 5.1 → (5.2 ∥ 5.4) → (5.3 ∥ 5.5 ∥ 5.7) → 5.6 → 5.8 → 5.9 → 5.11.
**Costs, data, lock-in:** free (pywebview BSD, Inno Setup free, python-build-standalone, WebView2 from Microsoft).
No code signing (Adam); revisit per ADR-051. Data: the installer downloads components from PyPI, ffmpeg's site and
Microsoft, as today. Lock-in low: plain Python files and web UI; Inno scripts are plain text.

## Phase 2 — Ideas not yet chosen (offer, don't build unasked)

### ☐ 2.1 · Voice speed control in the UI (ROADMAP M3)
### ☐ 2.2 · 16 generation steps for «Оригинал» (≈2× faster, quality risk)
### ☐ 2.3 · Hebrew spelling fix on the free path (ROADMAP M7)
### ☐ 2.4 · Offline TTS fallback (Silero), Telegram bot, ElevenLabs (paid) (ROADMAP M4)
### ☐ 2.5 · Slight video slow-down (from the old `voicestudio-omnivoice` card, in git history)
### ☐ 2.6 · Hosting on Hugging Face Spaces (ADR-023: researched, not adopted)
### ☐ 2.7 · Desktop app: keep running in the tray after the window closes (the phone keeps working; after Phase 5)
A Docker Space would run the app as-is, but YouTube blocks HF servers, PRO ($9/month) + a private Storage Bucket are
needed, 2 vCPU is slow, and the Claude key needs a login in front. Revisit only if Adam asks.

## Known limits (not tasks)
Hebrew homographs and grammatical gender (לך) can't be read right from plain text by any voice; speaker gender unknown
to the translator; offline-backup slips (Hebrew "flour" → "acid/vinegar").
