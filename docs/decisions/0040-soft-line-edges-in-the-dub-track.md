# ADR-040 — Soft line edges in the dub track

- **Status:** Accepted
- **Date:** 2026-10-29

- **Context:** Adam: "very rough chops between sentences, harsh on the ear (the transitions between talking and
  silence)". Lines were cut at 1% of their peak with 30 ms kept, no fades; the background dropped in 20 ms.
- **Decision:** every line fades in (15 ms) and out (80 ms, raised cosine) and keeps 120 ms of its quiet tail, which
  may run under the next line (placement still uses the speech's end). The voice-free background ducks with 80 ms
  attack / 800 ms release, ratio 4.
- **Not verified:** by ear on Adam's PC.
