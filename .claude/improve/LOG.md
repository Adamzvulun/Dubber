# Task log

The orchestrator adds one row after every task (`.claude/CLAUDE.md`, Self-improvement). `retro` reads it, rolls the oldest rows into a summary past ~150, and adds a `**— retro N —**` row after each retro; the session-start line counts the task rows since the last one.

**Result:** `first-pass` (reviewer passed first time) · `rework` (needed fixes after review or verification) · `failed` (abandoned or escalated) · `unreviewed` (no reviewer ran: CLAUDE.md step 5 was skipped, and the retro lists each one). **Cost:** subagent tokens / tool calls, as the Agent tool reports them; `inline` when the orchestrator did it alone.

| Date | Task | Agents (model/effort) | Result | Cost | Lesson |
|------|------|-----------------------|--------|------|--------|
