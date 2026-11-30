# Handoff for the next Claude session

How to use this file: at the end of a session, add a numbered item at the top of "State right now" saying what just happened, and keep "Next" in order. Read [STATUS](STATUS.md) first.

- **Latest:** 2026-11-30: the factory kit added to Dubber (ADR-046).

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
