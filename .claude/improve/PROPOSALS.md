# Proposals

`retro` writes at most 5 proposals here at each retro, numbered from #1 and continuing across retros. Each has a class (**small** or **needs Adam**), the evidence, the exact change as a diff, the expected effect and how to measure it. Apply one with `/improve <n>`.

**Retro 2 — 2026-12-01.** 12 task rows since retro 1 (LOG.md rows "PLAN 4.1 (#62)" through "Plan: professional installer"): Phase 4 (4.1–4.3, release 0.14.1), six website/Vercel tasks and two planning tasks (Phase 5). Every task is one commit before its merge, so no rework by git. No builder ran, so #3–#5 can't be measured yet (CHANGELOG.md). The data is thin and has no failures. That's why there are 4 proposals: one needs Adam, three are small.

**What worked (keep, no proposal):** Phase 4 was done inline with a sonnet reviewer on every item (rows 4.1–4.3, the 0.14.1 release). It used 31k–41k reviewer tokens and 10–19 tool calls per review, and every task passed first time. The previous reviews used 25–45 calls (see #2's verdict).

**Unreviewed rows (CLAUDE.md step 5 skipped):** "Site: FAQ and Requirements headings…" (80d8f0f), "Site: real logos…" (a0e9ea4), "Vercel setup…" (155b710), "Website moved to ledubber.com…" (870b531), "Website: canonical URLs…" (7546090). All five changed code, tests, a workflow or config and are logged `first-pass`. The two planning rows (c7d7cb9, 0e4ed07: ADR-050/051, PLAN, research docs) had no reviewer either. See #6.

**Noticed, not proposed (for Adam to settle; a retro can't widen permissions):** CLAUDE.md Project facts says "**only Adam merges into `main`**". HANDOFF records that Adam let Claude merge releases (#58, 0.14.1). If that grant stands, Adam should write it into CLAUDE.md himself. Also, "How we work" step 4 ("one branch per issue or feature") contradicts "Branches in practice" ("never one branch per fix"). Git follows the second (all work on the session's `claude/…` branch). Row "Vercel setup" names a `web-fetch` agent that isn't in ROSTER.md. Outside lookups belong to `researcher`.

## #6 Review every change, inline and `site/` work included, and log a skipped review as `unreviewed`

**Class: needs Adam** (it changes the orchestrator's step 5 wording in CLAUDE.md. The LOG.md half alone would be small).

**Problem and evidence.** CLAUDE.md step 5 says "Nothing is done until `reviewer` … passes". Five of the 12 tasks since retro 1 changed code or config and went into `dev` with no reviewer:
- 80d8f0f and a0e9ea4: `site/*.html` and `site/styles.css` ×3 languages.
- 155b710: `vercel.json`, `.gitattributes`, ADR-049.
- 870b531: `.github/workflows/pages.yml`, `tests/test_site.py`, `site/sitemap.xml`, `.claude/CLAUDE.md`.
- 7546090: `pages.yml`, `tests/test_site.py`, `site/*`.

All five are logged `first-pass` in LOG.md, although LOG.md (proposal #1) defines `first-pass` as "the reviewer passed it" and `unreviewed` as "code or a workflow changed and no reviewer ran". The skipped reviews started in the inline website rows, right after the reviewed Phase 4 rows. So the rule is being read as covering the app, not `site/`, config or inline work. The pass rate (100%) looks better than the work behind it.

**Change.**
`.claude/CLAUDE.md` (Orchestrator, "When Adam gives a request"):
```diff
-5. Nothing is done until `reviewer` (with ponytail-review) passes and the full local checks (Project facts) pass locally, before the PR, not first in CI. The reviewer's Bash can't run the type checker, linter or formatter, so its brief carries their results.
+5. Nothing is done until `reviewer` (with ponytail-review) passes and the full local checks (Project facts) pass locally, before the PR, not first in CI. That holds for every change, inline work and `site/`, workflow, config and docs changes included. The reviewer's Bash can't run the type checker, linter or formatter, so its brief carries their results.
```
`.claude/improve/LOG.md` (header):
```diff
-**Result:** `first-pass` (the reviewer passed it and no fix followed) · …
+**Result:** `first-pass` (the reviewer passed it, its tokens are in Cost, and no fix followed) · …
```
(Only the `first-pass` definition changes. A row with no reviewer tokens is then `unreviewed` by definition.)

**Expected effect.** Unreviewed rows fall from 7/12 to 0. This adds about 31k–41k reviewer tokens per small task, the Phase 4 reviewer cost. That is the price of the existing rule, not a new one.

**Measure.** Scoreboard: the unreviewed count in "Tasks logged" (target 0) and the first-time review pass rate over a larger reviewed base. Tokens per task will rise, and that is expected.

## #7 Let the researcher return a full research doc, since it can't write one

**Class: small** (it clarifies a prompt and adjusts a description).

**Problem and evidence.** The same lesson came up twice. Row "Landing redesign research" (2026-11-30) says "Researcher can't write files: ask it for a report and save it yourself". Row "Plan: Dubber as a desktop app" (2026-12-01) says "The researcher cannot write to docs/research/ (hook): have it return the doc body and save it yourself, or say so in its brief." `researcher.md` line 10 already says it writes no files, but its return format (line 17) caps the reply at "≤ 20 lines". The docs the orchestrator then saved were longer: `docs/research/desktop-app.md` (83 lines, c7d7cb9) and `docs/research/windows-installer.md` (65 lines, 0e4ed07). So a brief that asks for a doc conflicts with the prompt. The two research calls were also the most expensive of this window (83k/36 and 96k/48).

**Change** (`.claude/agents/researcher.md`):
```diff
-description: Web and docs research. Licenses, prices, API limits, library choices, evidence for a method. Use before proposing anything to Adam that depends on outside facts.
+description: Web and docs research. Licenses, prices, API limits, library choices, evidence for a method. Use before proposing anything to Adam that depends on outside facts. It returns text and writes no docs, so save its report yourself.
```
```diff
-Return a short summary (≤ 20 lines): the answer, the evidence with URLs, the confidence, and the cost, data and lock-in flags. End with one line: what you could not verify. Then `Lessons:` …
+Return a short summary (≤ 20 lines): the answer, the evidence with URLs, the confidence, and the cost, data and lock-in flags. If the brief asks for a `docs/research/` doc, return its full Markdown body instead, with those flags in it. End with one line: what you could not verify. Then `Lessons:` …
```

**Expected effect.** No more briefs that ask the researcher to write a file, and no turns spent on a write the hook blocks.

**Measure.** Next retro: no `Lessons:` line about the researcher writing files. Researcher tool calls per call (36 and 48 now) should not rise. Scoreboard: tokens per task.

## #8 Point the builder's and reviewer's security lines at Dubber, not at a database

**Class: small** (it clarifies two prompt lines with project facts. The guard stays; it now names what exists).

**Problem and evidence.** Retro 1's #4 removed the template's migration lines, because Dubber has no database. Two template leftovers remain:
- `builder.md` line 20: "guard each paid step once per thing in the database".
- `reviewer.md` line 19: "access rules on new tables".

Dubber's actual guards: the paid Claude translation runs once per video through its cache key (`dubber/pipeline.py` line 275 hashes model, glossary and `CLAUDE_PROMPT_VERSION`). A phone reaches only `app.PHONE_ROUTES` (`dubber/app.py` lines 35 and 80, "never settings, logins, updates or disk space"). As written, both lines are checks no agent can carry out, on every spawn.

**Change.**
`.claude/agents/builder.md`:
```diff
-- Paid or outside APIs: trust nothing the client sends (ids, durations, attempt counts, calls made out of order), and guard each paid step once per thing in the database, not only in the handler. Test them where the test runner reaches.
+- Paid or outside APIs (Claude translation, the phone mailbox): trust nothing the client sends (ids, durations, attempt counts, calls made out of order), and run each paid step once per video through its cache key (`pipeline.py`), not only in the handler. Test them where the test runner reaches.
```
`.claude/agents/reviewer.md`:
```diff
-- **Security:** OWASP Top 10, access rules on new tables, input validated at the edges, no secrets, a strict CSP kept.
+- **Security:** OWASP Top 10, a new route in `app.PHONE_ROUTES` only if a phone needs it (never settings, logins, updates or disk space), input validated at the edges, no secrets, a strict CSP kept.
```

**Expected effect.** The reviewer checks the phone's route allow-list, the one real access rule. The builder keeps the paid step behind the existing cache.

**Measure.** Prompt lines 0 net. Next retro: no rework row about a phone route or a repeated paid translation. A reviewer finding on either counts as the line working.

## #9 Merge CLAUDE.md's duplicate release rules into one bullet

**Class: small** (it merges two Project facts. No orchestrator rule, permission or limit changes, and every fact is kept).

**Problem and evidence.** Two bullets in CLAUDE.md say the same thing. Project facts "Releases" (lines 130–133) covers bumping `__version__` and `pyproject.toml`, the RU + EN notes in `dubber/changelog.json`, and the fact that `main` reaches every PC. Gotchas "Every release" (lines 190–193) repeats all three and adds only "a **higher** version", "the page links its files by version" and "a test checks the current version is there". Both are loaded in every session and every spawn that reads CLAUDE.md. Retro steps say each retro looks for text to merge.

**Change** (`.claude/CLAUDE.md`):
```diff
 - **Releases (overrides WORKFLOW where they differ):** `main` is what every PC installs on its next start
   (`dubber/update.py`, ADR-024), so **only Adam merges into `main`** — the release PR `dev` → `main` too. A release
-  bumps `__version__` (`dubber/__init__.py`) + `pyproject.toml` and adds its RU + EN notes to `dubber/changelog.json`.
-  When Adam explicitly says so, doc-only changes may go straight to `main`.
+  bumps `__version__` (`dubber/__init__.py`) + `pyproject.toml` (PCs update only to a **higher** version; the page
+  links its files by version) and adds its RU + EN notes to `dubber/changelog.json` (shown once after the update; a
+  test checks the current version is there). When Adam explicitly says so, doc-only changes may go straight to `main`.
```
```diff
-- Every release: bump `__version__` (`dubber/__init__.py`) and `pyproject.toml`; the page links its files by version,
-  and the PCs update themselves only when `main` has a **higher** version (`dubber/update.py`, ADR-024).
-  Merging into `main` ships to the PCs on their next start. Add the release's user-facing changes (RU + EN) to
-  `dubber/changelog.json` — the page shows them once after the update (a test checks the current version is there).
```

**Expected effect.** CLAUDE.md is 3 lines shorter with no fact lost, and there is one place to update when the release process changes (Phase 5 moves updates to Releases, ADR-051).

**Measure.** Scoreboard prompt lines: 460 → 457. Next retro: no release row that missed a version bump or a changelog entry.
