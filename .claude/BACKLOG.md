# Backlog

The orchestrator's short work list. **`docs/process/PLAN.md` stays the source of truth** for the tasks; this file points
to them. "status" summarizes this file; "next" takes the top item of Next.

## In progress

## Next
- PLAN Phase 5 (epic #82) Dubber as a real desktop app (ADR-050, ADR-051). Done: 5.1–5.10 (#101, #103–#106), 5.11's Claude part.
- PLAN 1.2 (#25) «Оригинал»: one-word lines, the American accent (after Adam's re-dub report).

## Waiting for Adam
- **Release 0.15.0** (PLAN 5.11): merge the release PR `dev` → `main`, then check the release assets and test on the
  PC (STATUS "Not verified yet").
- Retro proposal #6 (review wording in CLAUDE.md).
- Phase 5 provisional: AppName "Dubber" with the shortcut «Дубляж видео».
- Phase 5 provisional: uninstall keeps the videos and asks only about settings/cache (ADR-051 addendum).
- Vercel: add dev.ledubber.com as a branch domain for `dev` (ADR-049).
- PLAN 1.1 (#24): try 0.13.0's voice removal on the RTX 5060 Ti and report the step time.
- PLAN 1.2 (#25): the re-dub report (`timing.json`, `check.json`, the window lines).
- PLAN 1.3 (#26): Cloudflare account + 2 GitHub secrets + the workers.dev address (phone version).
- PLAN 1.4 (#27): real TikTok / Instagram / Facebook links.
- PLAN 1.5 (#28): install on his father's Windows 11 PC.
- PLAN 1.6 (#29): files in `dev-uploads/` for the translation/timing report.

## Blocked
(Each item with the reason it is blocked.)

## Done
- Website on Vercel at https://ledubber.com (ADR-049): vercel.json, domain URLs, old Pages address redirects (2026-12-01).
- PLAN Phase 4 (epic #61): phone header, What's new fold, Settings index — PRs #65–#67 (2026-12-01).
- Not a bug: the "Google echoed English" report (2026-11-30) was a misread check — it printed the cached lines' `text` (original) instead of `ru` (translation); the quality gate would have stopped a real echo.
- PLAN Phase 3 (epic #44): the app in the website's look — PRs #51–#57 into dev (2026-12-01, /away); released as 0.14.0 (#58).
- Website redesign (dark, Raycast reference) in EN/RU/HE, axe 0 violations, live after the release PR.
(Newest first. Trim to the last ~10.)
- The website (ADR-047): `site/` in English, Russian, Hebrew; release + Pages workflows. Live at https://adamzvulun.github.io/Dubber/ (PRs #33–#39).
- Factory kit set up (ADR-046): PR #30 into `dev`, release PR #31 into `main` (no version change).
- 0.13.0: the NVIDIA card for voice removal, the offline translator and video re-encoding (PR #23, ADR-045).
- 0.12.1: QA leftovers; the accent fix taken out (ADR-044).
