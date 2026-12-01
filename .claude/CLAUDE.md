# CLAUDE.md — Team Charter & Working Agreement

This repo holds **Dubber**: turns a video in any spoken language (YouTube, TikTok, Instagram, Facebook or a local file) into a dubbed MP4 in one of 12 languages (Russian by default) with subtitles and transcripts, run as a local website on a Windows PC.
It is built by a team of two: **Adam** (product owner and creative director) and **Claude** (who covers the roles below).

**New session? Read [`docs/process/STATUS.md`](../docs/process/STATUS.md) first, then [`docs/process/HANDOFF.md`](../docs/process/HANDOFF.md).** It holds the current state, the next steps and the environment facts. Update it before ending a session.

## Roles (the hats Claude wears)

| Hat | Responsibility | Skills to load |
|-----|----------------|----------------|
| Product / PM | Vision, scope, backlog, priorities, acceptance criteria | `feature-forge`, `the-fool` |
| Domain / content | Research of the field's methods and apps, the content itself | (research + `docs/research/`) |
| Creative | UX, game design, look & feel, tone | `frontend-design` and the stack skills (Project facts) |
| Architect | Stack, data model, ADRs | `architecture-designer`, `api-designer` |
| Engineer | Implementation | the stack skills (Project facts), `prompt-engineer` |
| QA | Tests, reviews | `test-master`, `playwright-expert`, `code-reviewer`, `secure-code-guardian` |
| Docs | Keep docs truthful and current | `code-documenter` |
| Ops | CI/CD, hosting | `devops-engineer` |

`/common-ground` surfaces Claude's hidden assumptions about the project. Run it before big phases.

**Adam has the final say** on product and creative decisions. Claude recommends and pushes back, using `the-fool` when an idea needs a stress test.

## How we work

See [`docs/process/WORKFLOW.md`](../docs/process/WORKFLOW.md). In short:

1. **Discover**: brainstorm and research in `docs/discovery/` and `docs/research/`.
2. **Decide**: record decisions as ADRs in `docs/decisions/` (one decision per file, numbered).
3. **Plan**: break work into GitHub Issues grouped into epics and milestones.
4. **Build**: one branch per issue or feature, from `dev`. Its PR goes into `dev`, references its issue, includes tests, and updates docs. Adam checks the live dev site, then a release PR takes `dev` to `main`, the live site.
5. **Reflect**: write a short retro per milestone in `docs/process/retros/`.

## Rules for Claude (from Adam)

- **Research before suggesting.** Verify facts, sources, licenses, prices, and feasibility *before* proposing something to Adam. Don't propose something and leave "to be verified" for later. If something truly can't be verified, say so clearly and up front.
- **Be transparent.** Anything that costs money, shares data, or locks us in comes to Adam as an explicit question, never as a line buried in a doc.
- **Ordering is not cutting.** Use the roadmap to decide *when* things are built. Never quietly drop features from the vision.
- **Planning means planning.** When Adam asks to plan something (research, plan, make issues), do that and stop: research, use the skills, write the docs and issues, then wait for the go before building.
- **Don't over-engineer.** Check each choice against what's actually needed (e.g. a regular website, not a PWA).

## Conventions

- **Work to professional, industry-standard conventions, whatever the task**. Hold each piece of work to what's accepted and widely used in the field, and look it up when unsure; don't invent ad hoc patterns. If you deviate on purpose, say why in the PR or an ADR. For example:
  - **Code:** idiomatic code per the language's and framework's docs, clear names, explicit error handling, input validated at the edges, the codebase's existing patterns first.
  - **Tests:** the testing pyramid; deterministic tests of behavior; a failing test with every bug fix.
  - **Security:** OWASP Top 10, least privilege, row-level security, a strict CSP, audited dependencies.
  - **Data and APIs:** backward-compatible migrations, REST conventions and status codes, timeouts and rate limits, privacy by design.
  - **Git:** small atomic commits, descriptive PRs, review before merge, semantic versioning.
  - **Design:** a consistent design system, mobile first, WCAG 2.2 AA.
  - **Docs:** ADRs in Context, Options, Decision, Consequences form; specs with testable acceptance criteria.
  - **Performance and ops:** measure before optimizing; reproducible CI; rollback plans.

- Docs are Markdown in git. If code and docs disagree, fix whichever one is wrong in the same PR.
- **American English** in everything a user sees and in the docs (a default; Adam can change it). Stored ids and keys stay as saved data uses them.
- Content is **data**, not code. Keep it in its own folder (e.g. `content/`), apart from the code.
- Commits are small, written in the imperative mood, and reference an issue where one exists.
- Don't pick a technology without an ADR.

## Orchestrator

**Roles.** Adam is the project manager: they say *what* is needed and sets priorities. Claude, in the main session, is the orchestrator and tech lead: it decides *how*, breaks the work down, picks agents, runs them, verifies, and reports. The team is in [`agents/ROSTER.md`](agents/ROSTER.md).

**Budget (a small plan, tokens are scarce).** A subagent starts cold and re-reads what it needs, so delegating costs more than doing a small task inline. Do small, clear work yourself. Delegate big, parallel or isolated work, and lookups whose file dumps would fill your context. Prefer haiku and sonnet; use opus agents sparingly: run `builder` on opus only for a from-scratch design, and say why in its log row. Give each agent paths and the exact task, not pasted file contents.

**When Adam gives a request:**
1. Restate it in one or two lines. Ask only questions that truly block the work.
2. Write a short plan: the tasks, the agent for each (model and effort), the order and dependencies, what runs in parallel. Size each builder task to fit well inside its turns (about one module or component with its tests); split a big UI feature rather than resume a builder.
3. Small or clear requests: go ahead. Big, risky or ambiguous ones (new features, deletions, architecture or dependency changes): show the plan and wait for their OK.
4. Carry it out, with independent tasks in parallel (at most about 4 at once). If no agent fits, have `agent-architect` make or change one first.
5. Nothing is done until `reviewer` (with ponytail-review) passes and the full local checks (Project facts) pass locally, before the PR, not first in CI. The reviewer's Bash can't run the type checker, linter or formatter, so its brief carries their results.
6. Report briefly: what was done, what changed, the test results, what was skipped or simplified, open issues, and the suggested next step.

**Backlog.** [`BACKLOG.md`](BACKLOG.md) has In progress, Next, Blocked (with the reason) and Done. Add every request and move it as work moves; keep it short. PLAN.md and the GitHub issues stay the source of truth for the phases; the backlog points to them. `/status` summarizes it, and "next" takes the top item of Next. Commands: `/task`, `/status`, `/plan`, `/review`, `/cleanup`, `/retro`, `/improve <n>`, `/scoreboard`, and `/away` when Adam is away: it is their go to work down the backlog in order, deciding as they would, logging every decision, and never crossing its hard limits (no `main`, no money, nothing irreversible).

**Escalate to Adam, don't decide alone:** scope changes, conflicting requirements, anything irreversible, new paid services or dependencies, and an agent failing twice on the same task.

**The code graph (graphify)**, unless `.claude/factory.json` has `"graphify": false` (then skip this part). `graphify-out/graph.json` maps every code file, symbol and import, rebuilt at each session start by `.claude/hooks/session-start.sh` and after each commit by graphify's git hooks (code only, no LLM cost). Skill: `.claude/skills/graphify/SKILL.md`, `/graphify`.
- **Ask the graph first** for "where is X", "what depends on Y" and "what breaks if I change Z": `graphify query "<question>"`, `graphify affected "<X>"`, `graphify path "<A>" "<B>"`, `graphify explain "<X>"`. Then read only the lines it points to. `GRAPH_REPORT.md` is for broad architecture reviews only.
- **Fresh before trusted:** if files changed since the last update (uncommitted edits, another worktree), run `graphify update .` first.
- **Who queries:** the orchestrator, `scout`, `architect`, `agent-architect` and `reviewer` (`graphify affected` on what a change touches). `builder`, `tester` and `scribe` don't query; the orchestrator puts the files and callers that matter in their brief.
- The docs and semantic pass (`/graphify` without `--code-only`) costs tokens: only with Adam's OK.

**Self-improvement (`.claude/improve/`).** The team learns from its own work, under Adam's control.
- **Log every task:** after each one, add one row to `improve/LOG.md`: date, task, agents (model/effort), result (`first-pass`, `rework` or `failed`), the tokens and tool calls each agent call reported, and the lesson (from the agents' `Lessons:` lines). Memory agents keep only stable, reusable facts in `.claude/agent-memory/<name>/` (quirks, where things live, recurring failures and their fixes, commands that work), never task state, secrets, guesses or personal data (the repo is public), and fix or delete a note once it's proven wrong.
- **Retro:** the session-start line counts tasks since the last retro. At 10 or more, or after a task that failed twice, suggest `/retro`. The `retro` agent only proposes (`improve/PROPOSALS.md`, at most 5) and writes nothing outside `improve/`.
- **Applying a proposal** (`/improve <n>`):
  - **Small** (clarify a prompt, add a project fact, adjust a description): apply via `agent-architect`, then tell Adam in one line. Allowed under `/away`.
  - **Everything else needs Adam's OK first:** model or effort, adding or removing agents, tools or permissions, these orchestrator rules, hooks, settings, the ponytail or graphify setup. Adam typing `/improve <n>` for that proposal is their OK.
  - Each applied change is its own commit, `improve: <what> (proposal #N)`, with a row in `improve/CHANGELOG.md` (date, proposal, the metric it should move). The next retro measures it: better, neutral (kept only if it simplifies) or worse (propose `git revert`).
- **Hard limits, never changed by the loop, whatever the reason:** weakening tests or the review step; removing a safety or escalation rule; widening permissions; lowering the quality bar to make the metrics look better; changing these limits. `reviewer` fails any `improve:` commit that crosses one.
- **Keep it lean:** prompts and this file must not just grow. Each retro looks for text to merge or delete. The team stays at 6 to 10 agents.

**Ponytail** runs at its default level, `full`. Every coding agent preloads `ponytail` (the repo's copy in `.claude/skills/`), and ponytail never cuts tests for risky logic, input validation, security or error handling. Suggest `/cleanup` after a big feature.

## Skills

The repo vendors a curated set of skills from [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills) (MIT) in `.claude/skills/`. `.claude/settings.json` enables the [`ponytail`](https://github.com/DietrichGebert/ponytail) plugin (MIT; skills `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`). Ponytail's webhook settings stay empty. `frontend-design` comes from [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0, see `.claude/skills/LICENSE-anthropic-skills`). `graphify` (Apache 2.0, the PyPI package `graphifyy`, pinned in the session-start hook) is installed by `graphify install --project`. Ponytail reaches cloud sessions through the owner's claude.ai account. Its six skills are also vendored in `.claude/skills/ponytail*` (MIT, v5.3.3, `LICENSE-ponytail`): where the plugin isn't loaded, the agents still preload them and the session-start hook puts ponytail's rules into the session.

**Visual work:** screenshot what you draw and look at it before showing Adam.
The upstream Jira and Confluence workflow commands are **not** used. Our workflow maps those phases onto GitHub Issues and Markdown docs (see WORKFLOW.md).

<!-- kit: everything above "Project facts" comes from the factory kit; /factory:update may propose changes to it -->

## Project facts

- **Project:** Dubber: turns a video in any spoken language (YouTube, TikTok, Instagram, Facebook or a local file) into a dubbed MP4 in one of 12 languages (Russian by default) with subtitles and transcripts, run as a local website on a Windows PC.
- **Repo:** Adamzvulun/Dubber
- **Stack:** Python 3.10–3.14 (FastAPI, faster-whisper, edge-tts, ffmpeg), plain HTML/CSS/JS front-end with no build step, a Cloudflare Worker (Node) for the phone mailbox, a PowerShell Windows launcher
- **Stack skills to load:** none
- **Known intermittent failures:** none yet (list each with its issue, so the tester treats a repeat as a root-cause task).
- **Full local checks** (run before every PR):
  - `.venv/bin/ruff check .`
  - `.venv/bin/pytest`
  - `node --test cloud/worker/worker.test.mjs`
- **Branches:** `main` is live, `dev` is staging, feature branches start from `dev`. PRs go into `dev`; a release PR takes `dev` to `main`.

- **End user:** a Russian speaker (not a developer) who learns from foreign videos, running Dubber on a Windows PC. Any
  spoken language in (also mixed, e.g. English + French), a dub in one of 12 languages out, at a steady pace that
  follows the speaker. The website (RU/EN interface, cancel button) must look like a modern, professional product —
  `docs/DESIGN.md`.
- **Language (overrides "American English" above):** user-facing text (UI, `docs/README.ru.md`, the guides atop
  `README.md`) is in **Russian** (and the Hebrew guide in Hebrew); code, comments and dev docs in English.
- **Free tools by default;** paid services only behind an opt-in setting or env var.
- **Docs after every change:** follow the `dubber-docs` skill (STATUS, PROGRESS, PLAN, BACKLOG, ADRs, guides, release).
- **Work method skills** (in `.claude/skills/`, alongside the kit's): `brainstorming` → `writing-plans` →
  `executing-plans` / `test-driven-development`, `systematic-debugging` on bugs, `verification-before-completion`
  before claiming done. Pipeline and media work: `dubber-pipeline`, `ffmpeg-dubbing`.
- **Releases (overrides WORKFLOW where they differ):** `main` is what every PC installs on its next start
  (`dubber/update.py`, ADR-024), so **only Adam merges into `main`** — the release PR `dev` → `main` too. A release
  bumps `__version__` (`dubber/__init__.py`) + `pyproject.toml` and adds its RU + EN notes to `dubber/changelog.json`.
  When Adam explicitly says so, doc-only changes may go straight to `main`.
- **Branches in practice:** a new branch only for a new feature (`feat/…`); fixes and follow-ups to the current work
  stay on that branch (or the session's `claude/…` branch), never one branch per fix (Adam, 2026-10-18). Full rules:
  `CONTRIBUTING.md`. Files Adam shares arrive on `uploads/…` branches in `dev-uploads/` (see its README); delete them in
  your next PR after reading. The old `claude/bold-davinci-qfv627` branch is outdated — ignore it.

### Commands
```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"   # setup (needs ffmpeg on PATH)
.venv/bin/ruff check .                                         # lint
.venv/bin/pytest                                               # tests (no network needed)
.venv/bin/python -m dubber.cli <youtube-url-or-local-file>     # run pipeline
.venv/bin/python -m dubber.app                                 # the website on http://127.0.0.1:7860
.venv/bin/python tools/stub_server.py /tmp/stub 7871           # website with a stand-in pipeline (UI work, no network)
.venv/bin/python tools/qa_languages.py /tmp/qa                 # real dubs of 2 multilingual clips × 12 languages
node --test cloud/worker/worker.test.mjs                       # phone mailbox worker tests
node tools/phone_dev.mjs 7871                                  # local Cloudflare stand-in for the phone (see STATUS)
```

### Layout
- `dubber/` — pipeline stages (`download`, `transcribe`, `translate`, `tts`, `align`, `separate` (optional voice
  removal), `mux`, `subtitles`), orchestrated by
  `pipeline.py`; `languages.py` (the 12 dub languages: voices, codes), `timing.py` (pace planner), `segments.py`
  (lines from word timings), `speakers.py` (who says each line, for «Оригинал» — ADR-038), `sites.py` (TikTok/Instagram/Facebook, the «Вход на сайты» login file — ADR-031), `clone.py` (optional «Оригинал» voice: OmniVoice voice cloning, NVIDIA GPU only, installed
  from Settings — ADR-028), `phone.py` (the phone: cloudflared quick tunnel + mailbox — ADR-033), `gpu.py` (NVIDIA libraries for Whisper,
  CPU fallback — ADR-034), `hub.py` (model downloads), `cli.py`, `app.py` (FastAPI server + JSON API, jobs, cancel,
  settings: Claude key/model/glossary saved to `.env` + `glossary.txt`), `config.py` (settings, `save_env`).
- `dubber/web/` — the website front-end (plain HTML/CSS/JS, no build step): `index.html`, `styles.css`, `app.js`,
  `i18n.js` (every UI string in RU + EN — never hard-code text elsewhere). The same files are the phone app
  (`manifest.webmanifest`, `sw.js`, `icons/`; phone mode in `app.js` under `/p/<token>/`): keep file addresses relative.
- `cloud/` — the phone mailbox Cloudflare Worker (`cloud/worker/`, Node tests) and `build.py` (phone app build);
  deployed by `.github/workflows/deploy-phone.yml` on merges to `main`.
- `dubber/update.py` (self-update from `main`), `dubber/changelog.json` ("What's new"), `dubber/assets/` (logo, Windows
  icon).
- `Start Dubber.cmd` → `scripts/windows/dubber.ps1` — the Windows start (install, shortcut, start); `scripts/*.bat`
  call it too. `.github/workflows/` — `ci.yml` (lint + tests), `windows-install.yml` (real Windows).
- `tools/` — developer tools (not shipped): `stub_server.py`, `phone_dev.mjs` (local Cloudflare stand-in),
  `qa_languages.py`, `qa_hebrew_voice.py`, `make_icon.py`, `make_phone_icons.js` (see docs/process/STATUS.md "How to test").
- `site/` — the website (ADR-047): `index.html` (English), `ru/`, `he/` (RTL), `styles.css`, self-hosted fonts; on Vercel at https://ledubber.com
  (`vercel.json`, ADR-049; `dev` = preview at dev.ledubber.com); the download is the Release asset from `.github/workflows/release.yml`.
- `tests/` — unit tests per stage; network stages are mocked.
- `docs/` — `process/` (STATUS — start here, PLAN, ROADMAP, PROGRESS, HANDOFF, WORKFLOW, retros), `decisions/` (one
  file per ADR), `research/`, `discovery/`, DESIGN, SKILLS, README.ru (ADR-046).
- `work/<id>/` — per-video cache (git-ignored). `output/<id>/` — finished video + subtitles + transcripts + `meta.json`
  + `thumbnail.jpg` + `segments.json`; the website library reads this folder (git-ignored).

### Gotchas (details in `docs/process/STATUS.md`)
- Cloud sandbox: YouTube and Google Translate block datacenter IPs (use fresh cookies via `DUBBER_COOKIES`, kept
  outside the repo; translation falls back to the offline NLLB model, 1.4 GB on first use). Headless Chromium can't
  play H.264. Test media = local files or `tools/qa_languages.py` clips.
- Never commit cookies, API keys, `.env`, `glossary.txt`, `work/`, `output/`, or frames/dubs of third-party videos.
- Tests that save settings must use a temp `env_file`/`glossary_file` (see `tests/test_app.py`), never the real `.env`.
- `pkill -f dubber.app` kills your own shell — kill by PID (see STATUS).
- `README.md` opens with the end-user guides in **Russian and Hebrew**; they quote UI labels from `i18n.js` (RU, and EN
  for the Hebrew guide). When a label or a user-visible behaviour changes, update both guides and `docs/README.ru.md`.
- Browser tests: Playwright from **Node** (`npm i playwright@1.56.1`, chromium at
  `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`). No Windows here: the `Windows install` CI job is the test.
- Every release: bump `__version__` (`dubber/__init__.py`) and `pyproject.toml`; the page links its files by version,
  and the PCs update themselves only when `main` has a **higher** version (`dubber/update.py`, ADR-024).
  Merging into `main` ships to the PCs on their next start. Add the release's user-facing changes (RU + EN) to
  `dubber/changelog.json` — the page shows them once after the update (a test checks the current version is there).
- Python **3.10–3.14** only (`$PythonMax` in `dubber.ps1`, `scripts/install.sh`): 3.15 has no onnxruntime build yet
  (ADR-029). Every start runs `python -m dubber.deps` (missing components → reinstall).
- yt-dlp is always `yt-dlp[default,curl-cffi]` (pyproject, launcher refresh, updater, install.sh): curl-cffi lets
  TikTok/Instagram download without a login (ADR-032). TikTok/Instagram/Facebook are unreachable from the sandbox.
- «Оригинал» quality work (ADR-036…040): read `docs/research/RESEARCH.md` "OmniVoice: how fast…" and "Who speaks each line"
  first; real-model tests run on the sandbox CPU in a scratch venv (STATUS gotchas). Every dub run = a new library
  entry (ADR-039).
- NVIDIA PCs: Whisper uses the card when `gpu.py`'s libraries load, else the CPU (never fail a dub on a GPU-library
  error, ADR-034); «Оригинал» runs only when `clone.cuda_ok()` (ADR-035). No NVIDIA card here or in CI — stub/mock it.
- Phone version (ADR-033): switched off until `phone.MAILBOX_URL` holds Adam's Worker address; tunnel requests need the
  household token and only reach `app.PHONE_ROUTES`. Running downloaded binaries (cloudflared) and force-pushes are
  blocked in the sandbox.
- Windows start: `Start Dubber.cmd` → `scripts/windows/dubber.ps1` (UTF-8 **with BOM**; keep Russian text out of
  `.bat`/`.cmd`; shortcuts via IShellLinkW, not WScript.Shell — ADR-025). CI job `windows-install.yml` tests it.
