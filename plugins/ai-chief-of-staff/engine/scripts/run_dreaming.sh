#!/bin/bash
# run_dreaming.sh — Headless dreaming runner for the Chief of Staff brain
#
# Invokes Claude Code headlessly against the dreaming prompt.
# Schedule via cron (Linux) or launchd (macOS) at ~5:00am daily,
# after kb_index_build.py runs at ~4:30am.
#
# Usage: ./scripts/run_dreaming.sh
# Requires: Claude Code CLI installed and authenticated

# Resolve the brain root (two levels up from this script's location)
BRAIN_ROOT="$(cd "$(dirname "$0")/../" && pwd)"
PROMPT_FILE="$BRAIN_ROOT/scripts/dreaming_prompt.md"
LOG_DIR="$BRAIN_ROOT/learning"
LOG_FILE="$LOG_DIR/dreaming_run_$(date +%F).log"

echo "[$(date)] Starting dreaming pass..." >> "$LOG_FILE"

# Run Claude Code headlessly against the dreaming prompt
# --allowedTools restricts to local file tools only (no external calls during sleep)
claude \
  --print \
  --allowedTools "Read,Write,Edit,Bash" \
  -p "$(cat "$PROMPT_FILE")" \
  >> "$LOG_FILE" 2>&1

echo "[$(date)] Dreaming pass complete." >> "$LOG_FILE"

# Optional: commit the outputs to git if this brain is version-controlled
# git -C "$BRAIN_ROOT" add -A \
#   && git -C "$BRAIN_ROOT" commit -m "Dreaming pass $(date +%F)" \
#   && git -C "$BRAIN_ROOT" push 2>/dev/null || true

# --- SCHEDULING ---
#
# macOS (launchd):
#   Create ~/Library/LaunchAgents/com.cos.dreaming.plist with:
#     <key>StartCalendarInterval</key>
#     <dict><key>Hour</key><integer>5</integer><key>Minute</key><integer>0</integer></dict>
#     <key>ProgramArguments</key>
#     <array><string>/bin/bash</string><string>/path/to/run_dreaming.sh</string></array>
#   Then: launchctl load ~/Library/LaunchAgents/com.cos.dreaming.plist
#
# Linux (cron):
#   0 5 * * * <brain-root>/scripts/run_dreaming.sh
#
# Schedule kb_index_build.py ~30 min before (4:30am) so dreaming reads a fresh index:
#   30 4 * * * cd /path/to/the kit && python3 scripts/kb_index_build.py
