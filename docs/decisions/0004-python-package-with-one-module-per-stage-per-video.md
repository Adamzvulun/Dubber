# ADR-004 — Python package with one module per stage + per-video cache

- **Status:** Accepted
- **Date:** 2026-10-16

- **Decision:** `dubber/<stage>.py`, each a pure function with file inputs/outputs; `pipeline.py` caches results in
  `work/<video-id>/` so a failed or repeated run resumes instead of starting over.
- **Consequences:** Stages are testable in isolation; swapping a backend (e.g. TTS) touches one file.
