#!/bin/bash
# UserPromptSubmit — 注入当前 SDLC 阶段上下文
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$SCRIPT_DIR/lib/common.sh"

STATE_FILE="$(_sdlc_state_file)"
[ ! -f "$STATE_FILE" ] && exit 0

PHASE=$(awk '/^current_phase:/{gsub(/[^A-Za-z0-9]/,"",$2); print $2; exit}' "$STATE_FILE" 2>/dev/null)
[ -z "$PHASE" ] || [ "$PHASE" = "P0" ] && exit 0

CONTEXT="[SDLC 当前阶段: ${PHASE}] 请遵守 ${PHASE} 阶段的工具限制和规范要求。操作前先确认 .claude/project-state.md 状态是否最新。"

_sdlc_json_context UserPromptSubmit "$CONTEXT"
