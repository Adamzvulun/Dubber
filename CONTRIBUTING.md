# How we work (git)

The full workflow (discovery → ADRs → issues → PRs → retros) is in `docs/process/WORKFLOW.md`; Dubber's own rules:

- **`main` is the stable line.** It always passes CI and is what the PCs run: since 0.5.0 they **update themselves
  from `main`** at start (and with the site's «Обновить» button, ADR-024). Merging into `main` is shipping — a merged
  change reaches the users' PCs on their next start. Nobody commits to `main` directly, and **only Adam merges into
  `main`**. Every release bumps the version and adds its changes to `dubber/changelog.json` (shown to the user once
  after the update).
- **`dev` is the staging line** (ADR-046). Work branches start from the latest `dev`, and their PRs go into `dev`. A
  release is a PR from `dev` into `main` (`Release vX.Y.Z`), walked with `docs/process/release-checklist.md`.
  Hotfix: branch from `main`, PR into `main`, then merge `main` back into `dev`.
- **A new branch only for a new feature** (Adam, 2026-10-18): `feat/<short-name>`. Fixes, follow-ups and docs for the
  work in progress go on **that same branch** (or the Claude session's `claude/...` branch) — not a new branch per
  fix. When its PR is merged and more fixes come, continue on the same branch name, restarted from the latest `dev`.
- **Small commits with clear messages**: an imperative summary line (≤ 72 chars), then why — not just what.
  Run the full local checks before every commit: `.venv/bin/ruff check . && .venv/bin/pytest && node --test
  cloud/worker/worker.test.mjs`.
- **Pull requests**: fill in the template (summary, how it was verified, docs updated). CI must be green. Merge with
  "Create a merge commit"; then the branch is deleted.
- **Docs travel with the code**: the same PR updates `docs/` and `.claude/BACKLOG.md` (see `.claude/skills/dubber-docs`).
- **Never commit** cookies, API keys, `.env`, `work/`, `output/`, or videos/frames of third-party videos.
- **Sharing files with Claude**: put them in `dev-uploads/` (see its README); they are deleted once read.
