# PreCompact — state check before context compression
. "$PSScriptRoot\lib\SdlcState.ps1"

$state = Read-SdlcState
if (-not $state) { exit 0 }

$warnings = ''
if ([string]::IsNullOrWhiteSpace($state.KeyContext)) { $warnings += 'key_context 为空！' }
if (-not $state.HasLastUpdated) { $warnings += ' last_updated 未设置。' }

$prdCount = Get-PrdCount $state
$fc = $state.ModifiedFiles.Count
$phase = $state.Phase
$task = $state.Task

$context = "[SDLC 压缩前紧急保存] 上下文即将被压缩！阶段=$phase，任务=$task，PRD ${prdCount}条，已修改${fc}个文件。${warnings}请立即用 Edit 更新 project-state.md：(1) 确认 modified_files 列表完整 (2) 将当前工作摘要写入 key_context (3) 更新 last_updated (4) 确认 project_roadmap 和 global_architecture 已记录（如有长期规划）。压缩后早期对话将丢失，这是最后保存机会。"

Write-HookContext -EventName 'PreCompact' -Context $context -StopReason
