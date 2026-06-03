#!/bin/bash
# SubagentStart — 子 Agent 启动时注入 SDLC 上下文
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$SCRIPT_DIR/lib/common.sh"

STATE_FILE="$(_sdlc_state_file)"
[ ! -f "$STATE_FILE" ] && exit 0

eval "$(awk '
  /^current_phase:/ { phase=$2 }
  /^task_description:/ { sub(/^task_description:[[:space:]]*"?/,""); sub(/"$/,""); task=$0 }
  END {
    gsub(/["\\]/,"",task)
    printf "PHASE=%s\nTASK=%s\n", phase, task
  }
' "$STATE_FILE" 2>/dev/null)"

[ -z "${PHASE:-}" ] || [ "$PHASE" = "P0" ] && exit 0

PRD_SUMMARY="$(_sdlc_prd_summary)"

case "$PHASE" in
  P2) TOOLS_NOTE="P2 编码阶段：可用 Read/Glob/Grep/Write/Edit/Bash（非测试非 git），严格按 PRD 编码" ;;
  P3) TOOLS_NOTE="P3 测试阶段：可用 Read/Glob/Grep/Write/Edit/Bash（含测试），每条 PRD 需求至少一个测试" ;;
  P4) TOOLS_NOTE="P4 审查阶段：可用 Read/Glob/Grep，Write/Edit 仅修复审查问题" ;;
  *)  TOOLS_NOTE="当前阶段 ${PHASE}，请遵守该阶段工具限制" ;;
esac

CONTEXT="[SDLC 子 Agent 上下文] 阶段=${PHASE}，任务=${TASK}。${TOOLS_NOTE}。PRD 摘要：${PRD_SUMMARY}。编码规范：函数≤50行、嵌套≤3层、命名遵循语言约定。完成后报告修改的文件列表。"

_sdlc_json_context SubagentStart "$CONTEXT"
