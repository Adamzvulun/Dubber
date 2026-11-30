# ADR-015 — Cancel = stop at the next progress report, keep the cache

- **Status:** Accepted
- **Date:** 2026-10-16

- **Decision:** `POST /api/jobs/{id}/cancel`. Queued jobs never start; a running job raises from its progress callback
  (called at every stage start and continuously in download, Whisper and TTS). No confirmation dialog: everything done
  so far stays in `work/<id>/`, so "Start again" resumes.
- **Consequences:** a stage without progress calls (model loading, final mux) finishes before the job stops — seconds.
