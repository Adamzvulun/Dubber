# ADR-026 — Upload a file; several links and playlists

- **Status:** Accepted
- **Date:** 2026-10-18

- **Decision:** `POST /api/upload?name=` streams the raw body (no new dependency — FastAPI forms need
  python-multipart) to `work/uploads/<sha1-12>/<name>` with a fixed mtime, so the same file again gets the same
  `local_video_id` and reuses the cache; a job gets `{file}` (validated token, never a raw path); the upload is
  removed after a finished dub. The link field is a textarea: one job per link. Playlists via yt-dlp flat extraction
  (`download.playlist_entries`, max 200): a playlist page queues all; a video inside a playlist asks every time
  (Adam's choice); YouTube mixes (`list=RD…`) count as single videos.
