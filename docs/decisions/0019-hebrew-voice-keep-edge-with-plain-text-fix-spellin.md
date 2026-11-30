# ADR-019 — Hebrew voice: keep Edge with plain text; fix spelling in the translation

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** Adam: the Hebrew dub mispronounces "almost every second word" — wrong stress and syllables, e.g. "the
  rest" read "iter" instead of "yeter". Free tools only.
- **Measured** (`tools/qa_hebrew_voice.py`, RESEARCH "Session 3"): 50 benchmark sentences with gold IPA + stress,
  scored by a Hebrew-IPA Whisper. Word errors incl. stress: Edge Avri plain **0.231**, Phonikud Piper voice 0.233,
  Edge Hila 0.256, Edge + niqqud on ambiguous words 0.251, Edge + full niqqud (Phonikud) 0.313.
  Edge says יתר correctly in every context; it says the spelling **ייתר** "yiter" — the dub read a misspelling.
- **Decision:** keep Edge with plain text (male voice is the default and scores best). Claude gets a spelling note
  per dub language (`translate.SPEECH_NOTES`): Hebrew — standard ktiv male, no extra yod/vav, with the ייתר example;
  Russian — write "ё". Part of the Claude prompt version (ADR-021), so cached Claude translations are redone.
- **Rejected:** niqqud before Edge (Edge misreads vowelled text — worse in both variants); Phonikud's offline voice
  (ties on accuracy, less natural, non-commercial licence, one more 60 MB model); paid voices (Adam: free only).
- **Consequences:** the free Google/offline path gets no spelling rule (can't be prompted). Homographs and
  grammatical gender (לך) stay a limit of any text-to-speech from plain text.
