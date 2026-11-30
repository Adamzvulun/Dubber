#!/usr/bin/env bash
# PreToolUse hook from .claude/settings.json: picks the write guard for the subagent that made the call.
# Agent-frontmatter hooks don't run in sessions without the workspace trust dialog (cloud, -p),
# but settings hooks do, and their input names the subagent in agent_type.
# Calls from the main session and other agents pass through.
script=$(dirname "$0")/write-only-under.sh
input=$(cat)
if ! agent=$(jq -r '.agent_type // empty' <<<"$input" 2>/dev/null); then
  # Unreadable call: fail closed if it might come from a subagent, otherwise leave it alone.
  if [[ "$input" == *agent_type* ]]; then
    echo "blocked: the agent guard couldn't read this tool call" >&2
    exit 2
  fi
  exit 0
fi
case "$agent" in
scout | reviewer | cleanup) args=(".claude/agent-memory/$agent" --bash-read-only) ;;
researcher) args=(.claude/agent-memory/researcher) ;;
retro) args=(.claude/improve --bash-read-only) ;;
*) exit 0 ;;
esac
exec "$script" "${args[@]}" <<<"$input"
