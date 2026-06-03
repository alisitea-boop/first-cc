#!/bin/bash
# TaskCompleted — 子任务完成时验证
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$SCRIPT_DIR/lib/common.sh"

STATE_FILE="$(_sdlc_state_file)"
[ ! -f "$STATE_FILE" ] && exit 0

eval "$(awk '
  /^current_phase:/ { gsub(/[^A-Za-z0-9]/,"",$2); phase=$2; num=phase; gsub(/[^0-9]/,"",num); printf "PHASE=%s\nPHASE_NUM=%d\n", phase, num+0 }
' "$STATE_FILE" 2>/dev/null)"

PHASE_NUM=${PHASE_NUM:-0}
if [ "$PHASE_NUM" -lt 2 ] || [ "$PHASE_NUM" -gt 4 ]; then
  exit 0
fi

CONTEXT="[SDLC 子任务完成检查] 阶段=${PHASE}。子任务已完成，请验证：(1) 修改的文件已追加到 modified_files (2) 代码符合 PRD 需求 (3) 无 PRD 范围外的代码。如有问题请修复后再推进。"

_sdlc_json_context "" "$CONTEXT" stop
