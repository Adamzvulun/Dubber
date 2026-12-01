# Proposals

`retro` writes at most 5 proposals here at each retro, numbered from #1 and continuing across retros. Each has a class (**small** or **needs Adam**), the evidence, the exact change as a diff, the expected effect and how to measure it. Apply one with `/improve <n>`.

**Retro 1 — 2026-12-01.** 14 task rows (2026-11-30 → 2026-12-01: the factory kit, the website and its redesign, PLAN Phase 3 items 3.1–3.6). No change had been applied before this retro, so there is nothing to measure yet. The data is thin (14 rows, 8 of them reviewed), so this retro proposes small, evidence-backed edits and only one that needs Adam.

**What worked (keep, no proposal):** 3.2 and 3.4–3.6 were done inline after 3.1's tokens landed, each with a sonnet reviewer pass, and no fix commit followed any of them (2fe7700, 56b2777, 1d078c8, cedf121 each go straight to their merge). That is the CLAUDE.md Budget rule ("Do small, clear work yourself") working. Building EN first and then mirroring RU/HE on sonnet in parallel also passed the first time (row 2026-11-30, "Website redesign built").

**Unreviewed rows:** "Set up the factory kit" (PRs #30–#32, logged `unreviewed`) and "Website deploy fix" (PRs #38/#39, a workflow change with no reviewer, logged `rework`, see #1).

## #1 Make the log's result and cost columns match what git shows

**Class: small** (it clarifies the log's own definitions; no rule, agent or permission changes).

**Problem and evidence.** The scoreboard rests on the Result and Cost columns, and both drift from git:
- Two rows logged `first-pass` had a review-fix commit before the merge: "Website redesign built" → 322ff1b "site: … review fixes; docs"; "PLAN 3.1 (#45)" → 9d09526 "app: review fixes for #45 (stale docs, old shadow, faint separator)". Both rows were added in that same fix commit. PLAN 3.3 also had two styling commits after its row (3a17cfc, 6f0fa0b) before the merge (12fd190). So "passed first time" is being read as "the verdict was PASS", even when findings were then fixed.
- "Website deploy fix" (a `.github/workflows/pages.yml` change into `main`) had no reviewer and is logged `rework`, not `unreviewed`.
- 3.2 and 3.4–3.6 list a "reviewer (sonnet)" pass but log the cost as `inline`. 3.3 lists 64k/24 for the builder only. The reviewer's tokens are missing from 5 rows, so inline work and builder work can't be compared on cost. CLAUDE.md asks for "the tokens and tool calls each agent call reported".
- 4cce9cc and 755f407 ("improve: log the … task") use the `improve:` prefix that CLAUDE.md reserves for applied proposals, which the reviewer checks against the hard limits.

**Change** (`.claude/improve/LOG.md`):
```diff
-**Result:** `first-pass` (reviewer passed first time) · `rework` (needed fixes after review or verification) · `failed` (abandoned or escalated) · `unreviewed` (no reviewer ran: CLAUDE.md step 5 was skipped, and the retro lists each one). **Cost:** subagent tokens / tool calls, as the Agent tool reports them; `inline` when the orchestrator did it alone.
+**Result:** `first-pass` (the reviewer passed it and no fix followed) · `rework` (any fix after review, a PASS with findings you then fixed included, or after verification) · `failed` (abandoned or escalated) · `unreviewed` (code or a workflow changed and no reviewer ran: CLAUDE.md step 5 was skipped, and the retro lists each one). **Cost:** tokens / tool calls of every subagent call, the reviewer's included, as the Agent tool reports them; `inline` only for the orchestrator's own share. A log row goes in its task's commit; the `improve:` prefix is only for applied proposals.
```

**Expected effect.** The first-time pass rate stops overstating quality (it is 7/8 as logged, 5/8 by git). Inline and builder tasks become comparable on cost.

**Measure.** Next retro: every row's Result agrees with its commits (no "review fixes" commit behind a `first-pass` row), and every reviewed row has the reviewer's tokens. Scoreboard: first-time review pass and tokens per task, with no "unknown" left.

## #2 Drop the dead `npx vitest run` from the reviewer and cleanup prompts

**Class: small** (it clarifies a prompt by deleting text. Permissions don't change: the hook stays as it is).

**Problem and evidence.** `reviewer.md` (line 13) and `cleanup.md` (line 13) offer `npx vitest run <paths>` as their one test command, and `ROSTER.md` (line 31) promises "a single test run on named paths". The repo has no JavaScript test runner (no `package.json`; the tests are `.venv/bin/pytest` and `node --test cloud/worker/worker.test.mjs`, CLAUDE.md Project facts). `.claude/hooks/write-only-under.sh` lines 46–51 allow only `npx vitest run`, so these agents can't run any Dubber test. The prompt sends them to a command that can't work, and the brief has to carry the test results anyway. That is how it already works for ruff.

**Change.**
`.claude/agents/reviewer.md`:
```diff
-You are the reviewer for Dubber. You review; you never edit files (except your memory folder), commit or push. Use Bash only for read-only commands (`git diff`, `git log`, `git show`, `npx vitest run <paths>`; a hook enforces this). Review `git diff <sha>` from the base sha in your brief (`git diff HEAD` if it names none): it still holds the work if a commit lands mid-review, and an empty diff is CHANGES NEEDED, never a PASS. One plain command per call, with absolute paths: no `&&`, `;`, `$`, `{`, `git -C`, quotes in git, or flags after `npx vitest run`, and a `|` splits the command even inside quotes, so use the Grep tool for searches. Don't try the type checker, linter or formatter: their results come from the brief, and if they're missing, say so in what you did not check. Load `code-reviewer` or `secure-code-guardian` with the Skill tool when the change is large or touches auth, access rules, an API or user input.
+You are the reviewer for Dubber. You review; you never edit files (except your memory folder), commit or push. Use Bash only for read-only commands (`git diff`, `git log`, `git show`, `graphify affected`; a hook enforces this). Review `git diff <sha>` from the base sha in your brief (`git diff HEAD` if it names none): it still holds the work if a commit lands mid-review, and an empty diff is CHANGES NEEDED, never a PASS. One plain command per call, with absolute paths: no `&&`, `;`, `$`, `{`, `git -C` or quotes in git, and a `|` splits the command even inside quotes, so use the Grep tool for searches. Don't run the full local checks (ruff, pytest, `node --test`; your Bash can't): their results come from the brief, and if they're missing, say so in what you did not check. Load `code-reviewer` or `secure-code-guardian` with the Skill tool when the change is large or touches auth, access rules, an API or user input.
```
`.claude/agents/cleanup.md`:
```diff
-You audit Dubber for bugs, bloat, dead code and debt, and report. You never edit files (except your memory folder), commit or push. Use Bash only for read-only commands (`git`, `grep`, `wc`, `npx vitest run <paths>`; a hook enforces this).
+You audit Dubber for bugs, bloat, dead code and debt, and report. You never edit files (except your memory folder), commit or push. Use Bash only for read-only commands (`git` reads, `grep`, `wc`, `ls`; a hook enforces this).
```
`.claude/agents/ROSTER.md`:
```diff
-… `scout`, `reviewer` and `cleanup` also get read-only Bash (`--bash-read-only`: git reads, graphify queries, a single test run on named paths, ls/cat/grep/head/tail/wc), …
+… `scout`, `reviewer` and `cleanup` also get read-only Bash (`--bash-read-only`: git reads, graphify queries, ls/cat/grep/head/tail/wc), …
```
(Only that parenthesis changes on line 31.) Not part of this proposal: the hook's `npx` branch is now dead code. Removing it is a hook change, so it needs Adam. It would narrow permissions, never widen them.

**Expected effect.** Reviewer and cleanup turns are no longer spent on a command that is blocked, and the prompts get shorter.

**Measure.** Scoreboard prompt lines (no growth). Next retro: no reviewer `Lessons:` line about a blocked test command, and reviewer tool calls per review (53k/25 and 103k/28 so far) don't rise.

## #3 Builder screenshots at phone and desktop width, with the bars above showing

**Class: small** (it clarifies a prompt by rewording one line).

**Problem and evidence.** 054048e (PLAN 3.3, builder sonnet + reviewer sonnet, logged `first-pass`) added `#view-home::before { top: -70px; … }`. That art covered the bottom of the phone bar and the "What's new" card. Neither the builder's screenshot nor the review caught it. Only the 3.6 QA phone screenshot did, and cedf121 fixed it (HANDOFF "Fixed in QA"; LOG row 3.6: "check the phone bar and banners, not only the header"). The builder's rule today is only "Visual work: screenshot it and look at it."

**Change** (`.claude/agents/builder.md`):
```diff
-- Visual work: screenshot it and look at it.
+- Visual work: screenshot it at 390 and 1280 px, with the banners and bars that can sit above it shown (What's new, update, phone bar), and look at it.
```

**Expected effect.** Layout bugs that only show on a phone, or when a banner is up, get caught in the task that causes them, not in a later QA pass.

**Measure.** Next retro: no defect fixed in a later task that the task's own screenshots should have shown (count commits that fix an earlier task's layout). Scoreboard: average rework.

## #4 Replace the template's database lines with Dubber's saved-data rule

**Class: small** (it deletes text and adds a project fact. The data-safety rule stays, in CLAUDE.md Conventions and in the builder's new line).

**Problem and evidence.** `builder.md` line 19 ("Migrations are forward-only … A new table or function goes in the tests that list them") and `architect.md` line 19 ("Data migrations are forward-only and backward compatible during a deploy") come from the kit's database template. Dubber has no database: Grep for `sqlite|migration|CREATE TABLE` in `dubber/` finds nothing. Its saved data is `output/<id>/` (`meta.json`, `segments.json`, read by the library) and the `.env` settings. Those must stay readable across versions, because PCs self-update from `main` (ADR-024) and every dub run adds a library entry (ADR-039). The lines cost tokens on every spawn and point at the wrong thing. CLAUDE.md Conventions already requires "backward-compatible migrations".

**Change.**
`.claude/agents/builder.md`:
```diff
-- Migrations are forward-only, each with its own version prefix, per the existing pattern. A new table or function goes in the tests that list them.
+- Saved data stays readable: older `output/<id>/` entries (`meta.json`, `segments.json`) and `.env` keys still load after your change.
```
`.claude/agents/architect.md`:
```diff
-- Data migrations are forward-only and backward compatible during a deploy.
```

**Expected effect.** One line less, and the remaining one names the data that actually exists, so a change to the library format gets its compatibility check.

**Measure.** Scoreboard prompt lines (−1). Next retro: no rework row caused by an old library entry or setting failing to load.

## #5 Keep the builder on its own sonnet unless the task is a from-scratch design

**Class: needs Adam** (model routing and an orchestrator rule in CLAUDE.md).

**Problem and evidence.** `builder.md` is sonnet/medium, but the orchestrator ran it on opus in 6 of 9 builder calls: the previews A/B/C (51k, 61k, 73k), preview round 2 (66k), the EN redesign (108k) and PLAN 3.1 (97k). That is 456k opus tokens. The sonnet builder calls did as well or better on similar work. The RU and HE pages (49k, 50k) passed with no fix. PLAN 3.3 (64k) passed review, though see #3. The opus PLAN 3.1 needed a review-fix commit (9d09526). CLAUDE.md Budget already says "use opus agents sparingly", so the rule exists but gives no line to hold.

**Change** (`.claude/CLAUDE.md`, Orchestrator → Budget):
```diff
-Delegate big, parallel or isolated work, and lookups whose file dumps would fill your context. Prefer haiku and sonnet; use opus agents sparingly. Give each agent paths and the exact task, not pasted file contents.
+Delegate big, parallel or isolated work, and lookups whose file dumps would fill your context. Prefer haiku and sonnet; use opus agents sparingly: run `builder` on opus only for a from-scratch design, and say why in its log row. Give each agent paths and the exact task, not pasted file contents.
```

**Expected effect.** Builder work that follows an existing design (mirroring pages, restyling, tokens) runs on sonnet. So far sonnet builder calls used 49k–64k tokens and opus calls 51k–108k (not like-for-like tasks), with no drop in first-pass rate.

**Measure.** Scoreboard: tokens per task (down) and first-time review pass (not down). Next retro: count builder-on-opus rows and check that each one gives a reason.
