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
