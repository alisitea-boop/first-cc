# SubagentStop — verify sub-agent output quality
. "$PSScriptRoot\lib\SdlcState.ps1"

$state = Read-SdlcState
if (-not $state -or $state.Phase -eq 'P0') { exit 0 }

$pn = $state.PhaseNum
if ($pn -lt 2 -or $pn -gt 4) { exit 0 }

$prdCount = Get-PrdCount $state
$context = "[SDLC 子 Agent 完成验证] 阶段=$($state.Phase)。子 Agent 已完成。请验证：(1) 输出符合 PRD（共${prdCount}条需求） (2) 代码质量符合规范 (3) 无 PRD 外变更 (4) modified_files 已更新。如不合规请修复后再推进。"
Write-HookContext -EventName 'SubagentStop' -Context $context
