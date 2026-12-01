# Task log

The orchestrator adds one row after every task (`.claude/CLAUDE.md`, Self-improvement). `retro` reads it, rolls the oldest rows into a summary past ~150, and adds a `**— retro N —**` row after each retro; the session-start line counts the task rows since the last one.

**Result:** `first-pass` (reviewer passed first time) · `rework` (needed fixes after review or verification) · `failed` (abandoned or escalated) · `unreviewed` (no reviewer ran: CLAUDE.md step 5 was skipped, and the retro lists each one). **Cost:** subagent tokens / tool calls, as the Agent tool reports them; `inline` when the orchestrator did it alone.

| Date | Task | Agents (model/effort) | Result | Cost | Lesson |
|------|------|-----------------------|--------|------|--------|
| 2026-11-30 | Set up the factory kit (ADR-046), PRs #30–#32 | orchestrator | unreviewed | inline | Repo settings (default branch, Pages) are closed to Claude via the proxy; git push and PR/merge/label/issue APIs work. |
| 2026-11-30 | Landing page: research + 3 design mockups + plan (discovery 01) | researcher (sonnet/medium) ×2, orchestrator | first-pass | 27k/7 + 37k/12; mockups inline | Researcher skipped Q4/Q6 on the first pass: give lookup-heavy questions their own brief, and name static pages (JS sites fetch empty). |
| 2026-11-30 | The website (ADR-047): site/ EN/RU/HE, release + Pages workflows | orchestrator, reviewer (sonnet/high) | rework | reviewer 91k/45 | Measure what a page claims (the ZIP was 3.1 MB, not "under 1 MB"); brief the reviewer with measured numbers and a base sha. |
| 2026-11-30 | Website deploy fix: pages.yml on workflow_run (PRs #38/#39), site live | orchestrator | rework | inline | GitHub environment rules allow only the default branch; a workflow_run job runs as the default branch and can deploy main's commit. Check the deploy job, not just CI, after a release merge. |
| 2026-11-30 | Landing redesign research (docs/research/landing-design.md) | researcher (sonnet), orchestrator | rework | 34k/15 | Researcher can't write files: ask it for a report and save it yourself; WebFetch shows no CSS, so judge looks from screenshots. |
| 2026-11-30 | Website redesign previews A/B/C (real dub + real screenshots), artifact | builder (opus) ×3, orchestrator | first-pass | 51k/17, 61k/18, 73k/31 | Parallel builders share the scratchpad: give each its own script names/ports. Test video swaps with WebM copies (headless Chromium has no H.264) on a server that serves byte ranges. |
| 2026-11-30 | Website preview round 2: Raycast-style dark page (no demo) | builder (opus), orchestrator | rework | 66k/16 | Ask Adam for a reference site before designing: three guessed directions were all rejected; one named reference (Raycast) gave a clear brief. |
| 2026-11-30 | Website redesign built (EN/RU/HE, dark, Raycast reference) | builder opus (EN) + sonnet ×2 (RU, HE), reviewer (sonnet) | first-pass | 108k/48, 49k/13, 50k/10, review 103k/28 | Build EN first, then mirror RU/HE from it in parallel: same structure, tests pass at once. Brief the reviewer with the docs touched (it flagged BACKLOG/LOG gaps). |
| 2026-12-01 | PLAN 3.1 (#45) app foundations: dark tokens, self-hosted fonts, pill buttons | builder (opus), reviewer (sonnet) | first-pass | 97k/31, review 53k/25 | Grep the docs for words of the old behaviour ("dark mode", "Google Fonts") on a design-token change. |
