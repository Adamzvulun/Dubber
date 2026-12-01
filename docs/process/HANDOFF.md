# Handoff for the next Claude session

How to use this file: at the end of a session, add a numbered item at the top of "State right now" saying what just happened, and keep "Next" in order. Read [STATUS](STATUS.md) first.

- **Latest:** 2026-11-30: the factory kit added to Dubber (ADR-046).

## /away 2026-12-01: PLAN Phase 3, the app in the website's look (epic #44)

Session start: graphify 0.9.108, graph fresh, ponytail on, 8 tasks since retro (no retro due).

### Decisions while Adam was away
1. **Dark only in the app** (provisional): the site is dark only by Adam's call; "look like the website" read as the
   same. Undo: restore the light tokens from `styles.css` before Phase 3 (git history).
2. **Restyle, not rebuild** (ADR-048): same markup, class names and every label, so the README guides stay true.
   Undo: n/a (smallest option).
3. **Fonts self-hosted** in `dubber/web/fonts/` (Inter Tight, JetBrains Mono, OFL) instead of Google Fonts: the
   site's fonts, offline-safe, no request to Google. Undo: put the Google link back.
4. **Ribbon art only behind the home hero, static** (provisional): a tool shouldn't animate while you work. Undo:
   add the site's drift animation.
5. **One PR per task into `dev`; the release PR (version bump, changelog) stays open for Adam** (`/away` rules).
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
- Waiting for Adam: release PR [#58](https://github.com/Adamzvulun/Dubber/pull/58) `dev` → `main` (0.14.0) — only Adam merges into `main`.
- Retro 1 ran (`.claude/improve/PROPOSALS.md`): #1–#4 are small and not applied yet (next session, `/improve <n>`; reviewer notes on #4: keep the architect's saved-data compatibility rule); #5 (builder on sonnet by default) needs Adam.

## State right now
1. 2026-11-30: the factory kit ([Adamzvulun/setup](https://github.com/Adamzvulun/setup)) added on
   `claude/practical-cannon-rtnycf`: agent team, commands, kit skills, graphify, `.claude/improve/`. Docs moved to the
   kit's layout: `docs/process/` (STATUS, PLAN = open tasks, ROADMAP = the old PLAN, PROGRESS, HANDOFF, WORKFLOW),
   `docs/decisions/` (DECISIONS.md split, one file per ADR, + ADR-046), `docs/research/RESEARCH.md`; `kanban/` removed
   (open cards → PLAN tasks; history in git); root `CLAUDE.md` → `.claude/CLAUDE.md` Project facts.
- `main` = v0.13.0. `dev` created from `main` and is the default branch. The kit went in via PR #30 (`dev`) and
  #31 (`main`); Adam allowed Claude to merge both (2026-11-30).
- Labels created (`type:*`, `prio:*`, `track:*`, `waiting:adam`); issues #24–#29 = PLAN tasks 1.1–1.6. Stale PR #12 closed.

- The website is live at https://adamzvulun.github.io/Dubber/ (EN, `ru/`, `he/`); release v0.13.0 carries
  `Dubber.zip` (`release.yml`). `pages.yml` deploys via `workflow_run` after CI/Release on `main`, because the
  `github-pages` environment only allows the default branch (`dev`); Actions re-run/dispatch return 403 to Claude.

## Next (in order)
1. `docs/process/PLAN.md` from the top (most tasks wait on Adam first).

## Things the next session should know
- Old PRs, ADRs and PROGRESS entries cite `docs/DECISIONS.md` and `kanban/…`: those files moved or were removed;
  git history has them. Headings in `docs/decisions/` keep the `ADR-NNN` names the code cites.
- The session-start hook now also installs graphify (pinned) and builds `graphify-out/` (git-ignored).
