#!/bin/bash
# SubagentStop — 子 Agent 完成时验证输出质量
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$SCRIPT_DIR/lib/common.sh"

STATE_FILE="$(_sdlc_state_file)"
[ ! -f "$STATE_FILE" ] && exit 0

eval "$(awk '
  /^current_phase:/ { gsub(/[^A-Za-z0-9]/,"",$2); phase=$2; num=phase; gsub(/[^0-9]/,"",num); printf "PHASE=%s\nPHASE_NUM=%d\n", phase, num+0 }
' "$STATE_FILE" 2>/dev/null)"

[ -z "${PHASE:-}" ] || [ "$PHASE" = "P0" ] && exit 0

PHASE_NUM="${PHASE_NUM:-0}"
if [ "$PHASE_NUM" -lt 2 ] || [ "$PHASE_NUM" -gt 4 ]; then
  exit 0
fi

PRD_COUNT="$(_sdlc_prd_count)"

CONTEXT="[SDLC 子 Agent 完成验证] 阶段=${PHASE}。子 Agent 已完成。请验证：(1) 输出符合 PRD（共${PRD_COUNT}条需求） (2) 代码质量符合规范 (3) 无 PRD 外变更 (4) modified_files 已更新。如不合规请修复后再推进。"

_sdlc_json_context SubagentStop "$CONTEXT"
