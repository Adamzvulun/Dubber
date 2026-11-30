# ADR-021 — Transcription fixes and a better Claude request

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** Adam: translations "still off sometimes, even with Opus". Measured on real recorded speech (FLEURS).
- **Decision:**
  - Language per region is chosen among the languages of the whole video (`transcribe.video_languages`: ≥ 15 % of
    the speech or one sure ≥ 2 s region) — stray guesses (Hebrew regions called Italian/French) made gibberish.
  - Language runs keep up to 1 s around them, never past the middle of the pause (0.2 s lost first words).
  - Whisper `small` stays the default: `large-v3-turbo` is better on French/Hebrew but skipped an English sentence
    twice, hallucinated short lines and is ~1.5× slower.
  - Claude: the video's title/channel as topic; "text comes from speech recognition — translate what was most likely
    said"; a line may be part of a sentence; meaning before the character budget; effort `low` → `medium`; spelling
    notes (ADR-019). `CLAUDE_PROMPT_VERSION` is part of the Claude cache key.
- **Consequences:** mixed EN+FR word errors 0.199 → 0.153 (English part 0.272 → 0.171); Hebrew regions all Hebrew.
  The Claude changes are unit-tested only — no key in the sandbox; Adam's next dub with a key is the real check.
  Cached Claude translations are redone once (cost of one translation per video).
