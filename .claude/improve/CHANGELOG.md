# Improvement changelog

## Scoreboard

`retro` updates this at each retro, from LOG.md.

| As of | Tasks logged | First-time review pass | Avg rework | Tokens per task (trend) | Prompt lines (agents + CLAUDE.md) |
|-------|--------------|------------------------|------------|-------------------------|-----------------------------------|
| 2026-12-01 (retro 2) | 26 (12 since retro 1; 7 of them unreviewed: 5 changed site/config/workflow/tests, 2 plans, all logged `first-pass`, see proposal #6) | 5/5 reviewed (100%), logged and by git | 0 (0/12; every task is one commit before its merge) | ~33k known subagent tokens/task (393k over 12: reviewers 31–41k, researchers 83k and 96k, web-fetch 62k; row "Site: remove closing block"'s reviewer and every inline share not logged), down from ~120k because work moved inline and no builder ran | 460 (agents 253 + CLAUDE.md 207), unchanged |
| 2026-12-01 (retro 1) | 14 (2 unreviewed) | 7/8 logged (88%); 5/8 by git (62%), as 322ff1b and 9d09526 are review fixes behind `first-pass` rows | 0.29 logged (4/14); 0.43 by git (6/14) | ~120k subagent tokens/task over the 8 rows that report them; Phase 3 went 150k (3.1, opus builder) → 64k (3.3, sonnet builder) → inline 3.2/3.4–3.6 (reviewer tokens not logged) | 460 (agents 253 + CLAUDE.md 207) |

## Applied changes

One entry per applied proposal, newest first. Each is its own commit `improve: <what> (proposal #N)`; undo with `git revert <sha>`. Verdicts come from the next retro.

| Date | Proposal | Change | Commit | Metric expected to move | Verdict |
|------|----------|--------|--------|-------------------------|---------|
| 2026-12-01 | #9 | CLAUDE.md release rules merged into one Releases bullet (Gotchas "Every release" removed, no fact lost) | not committed | prompt lines 460 → 457; no release row that missed a version bump or a changelog entry | pending: measure at retro 3 |
| 2026-12-01 | #8 | builder and reviewer security lines name Dubber's real guards (paid step behind the cache key, phone route allow-list) instead of database lines | not committed | prompt lines 0 net; no rework row about a phone route or a repeated paid translation | pending: measure at retro 3 |
| 2026-12-01 | #7 | researcher description and return format: returns a full research doc body when the brief asks for one, and says it writes no docs | not committed | no `Lessons:` line about the researcher writing files; researcher tool calls per call (36, 48) not rising | pending: measure at retro 3 |
| 2026-12-01 | #5 | builder on opus only for a from-scratch design, with the reason logged | 256da37 | tokens per task down; first-time pass not lower; every builder-on-opus row gives a reason | retro 2: not measurable yet, since no builder ran in 12 tasks (0 opus builder rows); keep, re-measure at retro 3 |
| 2026-12-01 | #4 | saved-data rule instead of the template's database/migration lines (architect rule reworded, not deleted) | 05238cf | prompt lines 0 net; no rework from an old library entry or setting failing to load | retro 2: neutral, no saved-data change and no such rework; keep (0 net lines, names the data that exists; #8 finishes the job) |
| 2026-12-01 | #3 | builder screenshots at 390 and 1280 px with banners and bars showing | 244710b | no later fix of a layout bug the builder's screenshots should have shown | retro 2: not measurable yet (no builder ran; UI work was inline, and no later layout-fix commit); keep, re-measure at retro 3 |
| 2026-12-01 | #2 | drop the dead `npx vitest run` from reviewer, cleanup, ROSTER | aa3cf2b | prompt lines; no reviewer Lessons line about a blocked test command | retro 2: better, with 10–19 tool calls per review (was 25–45) and no blocked-command lesson; keep |
| 2026-12-01 | #1 | LOG result and cost columns defined to match git | 91d2e9e | logged first-time pass agrees with git; reviewer tokens on every reviewed row | retro 2: better, partly. Results agree with git and reviewer tokens are on 4/5 reviewed rows, but 5 code rows with no reviewer were logged `first-pass`, not `unreviewed`; keep, gap in #6 |
