# ADR-046 — The factory kit: docs in the kit's layout, a `dev` branch, an agent team

- **Status:** Accepted
- **Date:** 2026-11-30

## Context
Adam asked to set Dubber up from his project kit, [Adamzvulun/setup](https://github.com/Adamzvulun/setup) (the agent
team, the commands, docs as code, ponytail, the code graph, the self-improving loop). Dubber already kept its own docs:
`docs/STATUS.md`, `PLAN.md`, `PROGRESS.md`, one `DECISIONS.md` with ADR-001…045, and a `kanban/` board; and merged
straight into `main`, which every PC installs on its next start.

## Options considered
1. Keep Dubber's docs and map the kit onto them. Least churn, but two conventions side by side.
2. **Adopt the kit's layout** and add a `dev` staging branch. One convention across Adam's projects.

## Decision
Option 2 (Adam's choice):
- `docs/STATUS.md`, `PROGRESS.md` → `docs/process/`; the old `PLAN.md` (milestones) → `docs/process/ROADMAP.md`; a new
  `docs/process/PLAN.md` holds the open tasks; `docs/RESEARCH.md` → `docs/research/`.
- `DECISIONS.md` split into one file per ADR in `docs/decisions/` (headings keep the `ADR-NNN` names the code cites).
- `kanban/` removed (history in git); the open cards became tasks in `PLAN.md`, and `.claude/BACKLOG.md` points to them.
- `main` stays what the PCs update to; feature PRs go into `dev`, a release PR takes `dev` to `main`.
- The kit's `.claude/CLAUDE.md` carries the working rules; the old root `CLAUDE.md` became its Project facts.
- graphify on.

## Consequences
- Paths in old PRs, ADRs and progress notes (`docs/DECISIONS.md`, `kanban/…`) now point to moved files; git history has them.
- A release needs Adam to merge `dev` into `main`; nothing reaches the PCs before that.
- `/factory:update` can bring later kit changes; `.claude/factory.json` records what was installed.
