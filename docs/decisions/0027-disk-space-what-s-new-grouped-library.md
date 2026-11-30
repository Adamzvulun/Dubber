# ADR-027 — Disk space, "What's new", grouped library

- **Status:** Accepted
- **Date:** 2026-10-18

- **Decision:** `/api/storage` sizes `work/` per video, uploads, `output/`, the HF model cache; clearing a video's
  or all cache is refused while a dub is queued/running (the library doesn't use `work/`). `dubber/changelog.json`
  holds each release's user-facing changes (RU+EN, a test requires the current version); the page shows them once
  after an update (localStorage `dubber.seenVersion`, nothing on a first visit). The library groups dubs per
  `video_id` client-side (tag per language; the card opens the newest dub) with a search box.
