#!/bin/bash
# Stop — 回复后轻量自检
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib/common.sh
. "$SCRIPT_DIR/lib/common.sh"

INPUT=$(cat)

case "$INPUT" in
  *'"stop_hook_active"'*true*) exit 0 ;;
esac

STATE_FILE="$(_sdlc_state_file)"
[ ! -f "$STATE_FILE" ] && exit 0

eval "$(awk '
  /^current_phase:/ { gsub(/[^0-9]/,"",$2); phase=$2 }
  /^modified_files:/,/^[a-z]/ { if(/^\s*-\s/) fc++ }
  /^last_updated:/ { has_lu=1 }
  END { printf "PHASE_NUM=%s\nFILES_COUNT=%d\nHAS_LU=%d\n", phase, fc, has_lu }
' "$STATE_FILE" 2>/dev/null)"

PHASE_NUM="${PHASE_NUM:-0}"
[ "$PHASE_NUM" = "0" ] && exit 0

CHECKS=""
case "$PHASE_NUM" in
  1) CHECKS="阶段P1：展示 PRD（含架构+原型）后等待用户确认，不要自问自答。" ;;
  2) CHECKS="自动驱动阶段(P2)：编码完成后直接推进 P3，无需 /review。确认 modified_files 是否最新。" ;;
  3) CHECKS="自动驱动阶段(P3)：测试完成后直接推进 P4 并执行 /review 综合审查。确认 modified_files 是否最新。" ;;
  4) CHECKS="P4 审查阶段：执行 /review 综合审查，通过后推进 P5。确认 modified_files 是否最新。" ;;
  5) CHECKS="P5 交付阶段：确认已输出交付摘要（PRD 完成率、修改文件、测试结果、Git 提交信息）。" ;;
esac

[ "${HAS_LU:-0}" -eq 0 ] && CHECKS="${CHECKS} 注意：last_updated 未设置，请更新 project-state.md。"
[ -z "$CHECKS" ] && exit 0

CONTEXT="[SDLC 自检] 阶段=P${PHASE_NUM}，已修改${FILES_COUNT:-0}个文件。${CHECKS}"
_sdlc_json_context "" "$CONTEXT" stop
