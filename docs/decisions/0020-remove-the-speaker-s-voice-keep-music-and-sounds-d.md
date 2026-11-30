# ADR-020 — Remove the speaker's voice, keep music and sounds (Demucs v4, ONNX on CPU)

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** the original soundtrack plays quietly (15 %) under the dub, voice included, or not at all. Adam liked
  the Demucs idea; off by default, a switch.
- **Decision:** `dubber/separate.py` runs Demucs v4 `htdemucs` as ONNX (`StemSplitio/htdemucs-onnx`, fp16 weights,
  166 MB, MIT, downloaded on first use from Hugging Face) with onnxruntime — already a dependency; background = drums
  + bass + other. 7.8-s windows, quarter overlap with complementary cross-fades; audio read from and written to
  memory-mapped files (an hour-long video never sits in memory). Cached as `work/<id>/background_htdemucs.wav` (any
  dub language reuses it). A new stage "Убираю оригинальный голос" (`pipeline.stages()`, job card shows it only when
  on; eta learns it only from jobs that ran it). Mix: background at 0.7, ducked by `sidechaincompress` while the dub
  speaks; track 2 stays the untouched original. Website: switch «Убрать голос диктора» under the background switch
  (disabled when the background is off); API/CLI/env: `remove_voice` / `--remove-voice` / `DUBBER_REMOVE_VOICE`.
- **Rejected:** the `demucs` PyTorch package (≈ 200 MB+ torch on Windows, torchaudio saving breakage, weights host
  blocked here); MDX-Net models via audio-separator (more dependencies); a three-way background menu (two switches
  are simpler and the old `background` setting keeps its meaning).
- **Consequences:** ≈ +5 min per 10 min of video on 4 CPU cores (measured idle; card claims 0.2× real time on a fast
  CPU). The ONNX export is a community one: checked here by ear-free tests (no words left, music level unchanged).
