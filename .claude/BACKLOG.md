# Backlog

The orchestrator's short work list. **`docs/process/PLAN.md` stays the source of truth** for the tasks; this file points
to them. "status" summarizes this file; "next" takes the top item of Next.

## In progress
- (none — Phase 3 done; release PR #58 waits for Adam)

## Next
- Bug: Google Translate once sent English lines back unchanged (HTTP 200) and Dubber cached and voiced them as the Russian dub (2026-11-30, Tears of Steel test). Treat an all-unchanged batch as unavailable → fall back to NLLB, never cache it (`dubber/translate.py`).
- PLAN 1.2 (#25) «Оригинал»: one-word lines, the American accent (after Adam's re-dub report).

## Waiting for Adam
- Release 0.14.0 (the app in the website look): merge release PR #58 dev → main; confirm the provisional decisions (dark only, static hero art) in HANDOFF.
- PLAN 1.1 (#24): try 0.13.0's voice removal on the RTX 5060 Ti and report the step time.
- PLAN 1.2 (#25): the re-dub report (`timing.json`, `check.json`, the window lines).
- PLAN 1.3 (#26): Cloudflare account + 2 GitHub secrets + the workers.dev address (phone version).
- PLAN 1.4 (#27): real TikTok / Instagram / Facebook links.
- PLAN 1.5 (#28): install on his father's Windows 11 PC.
- PLAN 1.6 (#29): files in `dev-uploads/` for the translation/timing report.

## Blocked
(Each item with the reason it is blocked.)

## Done
- PLAN Phase 3 (epic #44): the app in the website's look — PRs #51–#57 into dev (2026-12-01, /away); release PR #58.
- Website redesign (dark, Raycast reference) in EN/RU/HE, axe 0 violations, live after the release PR.
(Newest first. Trim to the last ~10.)
- The website (ADR-047): `site/` in English, Russian, Hebrew; release + Pages workflows. Live at https://adamzvulun.github.io/Dubber/ (PRs #33–#39).
- Factory kit set up (ADR-046): PR #30 into `dev`, release PR #31 into `main` (no version change).
- 0.13.0: the NVIDIA card for voice removal, the offline translator and video re-encoding (PR #23, ADR-045).
- 0.12.1: QA leftovers; the accent fix taken out (ADR-044).
