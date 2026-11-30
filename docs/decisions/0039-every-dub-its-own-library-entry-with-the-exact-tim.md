# ADR-039 — Every dub its own library entry, with the exact time

- **Status:** Accepted
- **Date:** 2026-10-29

- **Context:** Adam: "each time we dub a video, even the same video with the same settings, it should appear
  separately in the library, with the exact hour it was dubbed". Supersedes ADR-022's "the same choices replace".
- **Decision:** `pipeline.dub_id` ends with the dub's time (`…--ru-<hash6>-YYYYMMDD-HHMMSS`, `-2` if two finish in
  the same second); ids may be 96 characters (`app._ID`, phone routes). The grouped library stays (Adam's choice,
  ADR-027): a video's card shows the newest dub's date and time; the language tags' tooltip and «Другие озвучки этого
  видео» list each dub with its date and time; the watch page shows it too (`dateLabel` = date + hh:mm).
