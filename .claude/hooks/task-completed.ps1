# TaskCompleted — remind to verify sub-task compliance
. "$PSScriptRoot\lib\SdlcState.ps1"

$state = Read-SdlcState
if (-not $state) { exit 0 }

$pn = $state.PhaseNum
if ($pn -lt 2 -or $pn -gt 4) { exit 0 }

$context = "[SDLC 子任务完成检查] 阶段=$($state.Phase)。子任务已完成，请验证：(1) 修改的文件已追加到 modified_files (2) 代码符合 PRD 需求 (3) 无 PRD 范围外的代码。如有问题请修复后再推进。"
Write-HookContext -EventName 'TaskCompleted' -Context $context -StopReason
