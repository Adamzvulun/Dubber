# ADR-022 — One library entry per dub, not per video

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** Adam dubbed one video twice (another language and voice): both cards opened the newest dub, because
  every dub of a video was written into the same `output/<video-id>/` folder.
- **Decision:** each dub gets its own folder `output/<video-id>--<lang>-<hash6>/` (`pipeline.dub_id`; the hash covers
  language, voice, background and voice-removal). Redoing a dub with the **same** choices replaces it (Adam's choice:
  no duplicates, e.g. after adding a Claude key). `meta.json` keeps `id` (= folder) and `video_id`; the watch page
  lists the video's other dubs (`siblings` in `/api/videos/<id>`); library cards show language · voice. The
  `work/<video-id>/` cache is shared, so another language reuses download and transcription. Folders from before
  0.4.1 keep working as they are (`video_id` defaults to the folder name); no migration.
- **Rejected:** one card per video with a language picker inside (more UI, and deleting one dub gets fiddly); a new
  entry on every run (duplicates to clean up by hand).
