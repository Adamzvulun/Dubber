# ADR-023 — Hosting on Hugging Face Spaces: researched, not adopted for now

- **Status:** Accepted
- **Date:** 2026-10-18

- **Context:** Adam asked whether Hugging Face Spaces could host Dubber (no install on the user's PC, open from
  anywhere). Details and sources: `RESEARCH.md` → "Hosting on Hugging Face Spaces".
- **Decision:** stay on the home PC for now. The app itself would run on a Docker Space unchanged, but: YouTube
  blocks Hugging Face's datacenter addresses (the main input fails — the same block we hit in the cloud sandbox),
  a Docker Space needs HF PRO ($9/month), the free 2 vCPU is slower than the PC, the disk is wiped on restart (a
  paid Storage Bucket is needed for the library), and a public URL would let anyone spend the Claude key (needs a
  private Space + HF login, or our own login page).
- **Revisit when:** the website can take an uploaded video file (then YouTube isn't needed on the server), or a
  reliable YouTube path from a server exists. A "Duplicate this Space" demo for others is possible then too.
