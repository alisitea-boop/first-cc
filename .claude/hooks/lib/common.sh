# SDLC bash hook helpers (macOS/Linux fallback)

_sdlc_project_dir() {
  echo "${CLAUDE_PROJECT_DIR:-.}"
}

_sdlc_state_file() {
  echo "$(_sdlc_project_dir)/.claude/project-state.md"
}

_sdlc_phase_num() {
  local f="$(_sdlc_state_file)"
  [ ! -f "$f" ] && echo "0" && return
  awk '/^current_phase:/{gsub(/[^0-9]/,"",$2); print $2; exit}' "$f" 2>/dev/null
}

_sdlc_prd_file() {
  local f="$(_sdlc_state_file)"
  [ ! -f "$f" ] && return
  awk '/^prd_file:/{ sub(/^prd_file:[[:space:]]*"?/,""); sub(/"$/,""); sub(/[[:space:]]*#.*$/,""); gsub(/"/,""); print; exit }' "$f" 2>/dev/null
}

_sdlc_prd_count() {
  local prd rel base count=0
  prd="$(_sdlc_prd_file)"
  [ -z "$prd" ] && echo "0" && return
  base="$(_sdlc_project_dir)"
  if [ "${prd#/}" = "$prd" ]; then rel="$base/$prd"; else rel="$prd"; fi
  [ ! -f "$rel" ] && echo "0" && return
  while IFS= read -r line; do
    case "$line" in *"| R"[0-9]*"|"*) count=$((count+1)) ;; esac
  done < "$rel"
  echo "$count"
}

_sdlc_prd_summary() {
  local prd rel base summary=""
  prd="$(_sdlc_prd_file)"
  [ -z "$prd" ] && echo "（无 PRD 文件）" && return
  base="$(_sdlc_project_dir)"
  if [ "${prd#/}" = "$prd" ]; then rel="$base/$prd"; else rel="$prd"; fi
  [ ! -f "$rel" ] && echo "（无 PRD 文件）" && return
  while IFS= read -r line; do
    case "$line" in
      *"| R"[0-9]*"|"*)
        summary="${summary}$(echo "$line" | awk -F'|' '{gsub(/^ +| +$/,"",$2); gsub(/^ +| +$/,"",$3); printf "%s:%s; ", $2, $3}')"
        ;;
    esac
  done < "$rel"
  [ -z "$summary" ] && echo "（PRD 无需求表）" || echo "$summary"
}

_sdlc_json_context() {
  # Usage: _sdlc_json_context SessionStart "message" | _sdlc_json_context "" "message" stop
  local event="$1" text="$2" mode="${3:-context}"
  if command -v python3 &>/dev/null; then
    if [ "$mode" = "stop" ]; then
      python3 -c 'import json,sys; print(json.dumps({"stopReason": sys.argv[1]}))' "$text"
    else
      python3 -c 'import json,sys; print(json.dumps({"hookSpecificOutput":{"hookEventName":sys.argv[1],"additionalContext":sys.argv[2]}}))' "$event" "$text"
    fi
  elif command -v jq &>/dev/null; then
    if [ "$mode" = "stop" ]; then
      jq -n --arg t "$text" '{stopReason: $t}'
    else
      jq -n --arg e "$event" --arg t "$text" '{hookSpecificOutput:{hookEventName:$e,additionalContext:$t}}'
    fi
  else
    # Minimal fallback — escape quotes manually
    text="${text//\\/\\\\}"
    text="${text//\"/\\\"}"
    if [ "$mode" = "stop" ]; then
      printf '{"stopReason":"%s"}' "$text"
    else
      printf '{"hookSpecificOutput":{"hookEventName":"%s","additionalContext":"%s"}}' "$event" "$text"
    fi
  fi
}
