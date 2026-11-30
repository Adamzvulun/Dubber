# ADR-030 — On-screen subtitles: two switches, one browser-drawn text track

- **Status:** Accepted
- **Date:** 2026-10-28

- **Context:** Adam asked for real-time subtitles on the dubbed video. The video had hidden `<track>` files only
  reachable through the player's small CC menu, one language at a time.
- **Decision (Adam's choice):** two switches under the player — the **dub language** and **«Оригинал»** — any of
  one, both or none (dub on by default, choice in localStorage `dubber.ccDub` / `dubber.ccSrc`). Built as **one
  `addTextTrack` track with `VTTCue`s** made from `segments.json`, not an HTML overlay: the browser draws it, so it
  shows in full screen and in iOS's native player (future phone version). The dub line follows the **dub voice**
  (`/api/videos/{id}` → `spoken` from `timing.json`: start + delay … + spoken), the original follows the speaker;
  each line shown ≥ 1.2 s and held over gaps < 0.8 s. With both on, the timeline is cut at every line edge and each
  piece gets **one** cue (dub line on top, original under it in yellow `::cue(.src)`) — two overlapping cues are
  stacked in an order that depends on line wrapping. Each line is wrapped in a bidi first-strong isolate (an English
  line under Hebrew would otherwise be laid out right to left). The player's own CC menu stays in sync with the
  switches. The `<track>` files are no longer attached (they'd duplicate in the CC menu); the `.srt`/`.vtt` files
  and the MP4's soft subtitles are unchanged.
