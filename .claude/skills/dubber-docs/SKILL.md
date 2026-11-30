---
name: dubber-docs
description: Checklist for keeping Dubber's project documentation current. Use after finishing any task, fix, decision or session in this repo, and before every commit/push.
---

# Keep the docs true

The repository is the project's memory (layout: ADR-046, the factory kit). Before committing, walk this list:

0. **`docs/process/STATUS.md`** — the start page: keep "what works / not verified / gotchas" true.
1. **`docs/process/PROGRESS.md`** — add/extend today's entry at the top: what was done, what was learned, what's blocked.
2. **`docs/process/PLAN.md`** — tick finished tasks, add newly found work as tasks (with "Done when"), mark 🚧 gates.
   **`docs/process/ROADMAP.md`** — tick milestone items, update "Open questions".
3. **`.claude/BACKLOG.md`** — move items (In progress / Next / Waiting for Adam / Blocked / Done); short lines that
   point to PLAN tasks.
4. **`docs/decisions/NNNN-short-title.md`** — a new ADR (from `0000-template.md`, next free number) whenever a
   tool/approach was chosen or rejected.
5. **`docs/process/HANDOFF.md`** — at the end of a session: what just happened, and "Next" in order.
6. **`docs/SKILLS.md`** — when a skill is added/removed/updated (source, commit, license, notes).
7. **`docs/research/RESEARCH.md`** — new findings about tools, with source links.
8. **User-facing docs** — the Russian and Hebrew guides at the top of `README.md` (quoted labels must match `i18n.js`),
   the developer part of `README.md`, and `docs/README.ru.md` (longer Russian reference) if behaviour,
   install steps or the UI changed.
8b. **The website** (`site/`: English, `ru/`, `he/`) — when install steps, requirements, languages or what the user
   gets change, update all three pages the same way.
9. **`.claude/CLAUDE.md`** (Project facts) — if commands, layout or working rules changed.
10. **Release** — bump `__version__` + `pyproject.toml` and add the version's user-facing changes (RU + EN) to
   `dubber/changelog.json` (the site shows them once after the update; `tests/test_changelog.py` checks it).
11. **`.claude/improve/LOG.md`** — one row per task (the kit's self-improvement loop).

Keep entries short and factual. Never claim something works unless it was run (see `verification-before-completion`).
