# Improvement changelog

## Scoreboard

`retro` updates this at each retro, from LOG.md.

| As of | Tasks logged | First-time review pass | Avg rework | Tokens per task (trend) | Prompt lines (agents + CLAUDE.md) |
|-------|--------------|------------------------|------------|-------------------------|-----------------------------------|
| 2026-12-01 (retro 1) | 14 (2 unreviewed) | 7/8 logged (88%); 5/8 by git (62%), as 322ff1b and 9d09526 are review fixes behind `first-pass` rows | 0.29 logged (4/14); 0.43 by git (6/14) | ~120k subagent tokens/task over the 8 rows that report them; Phase 3 went 150k (3.1, opus builder) → 64k (3.3, sonnet builder) → inline 3.2/3.4–3.6 (reviewer tokens not logged) | 460 (agents 253 + CLAUDE.md 207) |

## Applied changes

One entry per applied proposal, newest first. Each is its own commit `improve: <what> (proposal #N)`; undo with `git revert <sha>`. Verdicts come from the next retro.

| Date | Proposal | Change | Commit | Metric expected to move | Verdict |
|------|----------|--------|--------|-------------------------|---------|
| 2026-12-01 | #5 | builder on opus only for a from-scratch design, with the reason logged | 256da37 | tokens per task down; first-time pass not lower; every builder-on-opus row gives a reason | pending |
| 2026-12-01 | #4 | saved-data rule instead of the template's database/migration lines (architect rule reworded, not deleted) | 05238cf | prompt lines 0 net; no rework from an old library entry or setting failing to load | pending |
| 2026-12-01 | #3 | builder screenshots at 390 and 1280 px with banners and bars showing | 244710b | no later fix of a layout bug the builder's screenshots should have shown | pending |
| 2026-12-01 | #2 | drop the dead `npx vitest run` from reviewer, cleanup, ROSTER | aa3cf2b | prompt lines; no reviewer Lessons line about a blocked test command | pending |
| 2026-12-01 | #1 | LOG result and cost columns defined to match git | 91d2e9e | logged first-time pass agrees with git; reviewer tokens on every reviewed row | pending |
