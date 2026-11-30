# ADR-005 — Third-party Claude skills are vendored after review

- **Status:** Accepted
- **Date:** 2026-10-16

- **Decision:** Skills from GitHub are read in full before being copied into `.claude/skills/`, with their LICENSE and a
  pinned commit recorded in `docs/SKILLS.md`. Skills without a license are not copied (used as reference only).
  Scripts that install software or phone home without asking are stripped.
