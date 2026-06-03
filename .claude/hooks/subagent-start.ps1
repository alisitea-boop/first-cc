# SubagentStart — inject SDLC context for sub-agents
. "$PSScriptRoot\lib\SdlcState.ps1"

$state = Read-SdlcState
if (-not $state -or $state.Phase -eq 'P0') { exit 0 }

$prdSummary = Get-PrdSummary $state

switch ($state.Phase) {
    'P2' { $toolsNote = 'P2 编码阶段：可用 Read/Glob/Grep/Write/Edit/Bash（非测试非 git），严格按 PRD 编码' }
    'P3' { $toolsNote = 'P3 测试阶段：可用 Read/Glob/Grep/Write/Edit/Bash（含测试），每条 PRD 需求至少一个测试' }
    'P4' { $toolsNote = 'P4 审查阶段：可用 Read/Glob/Grep，Write/Edit 仅修复审查问题' }
    default { $toolsNote = "当前阶段 $($state.Phase)，请遵守该阶段工具限制" }
}

$context = "[SDLC 子 Agent 上下文] 阶段=$($state.Phase)，任务=$($state.Task)。${toolsNote}。PRD 摘要：${prdSummary}。编码规范：函数≤50行、嵌套≤3层、命名遵循语言约定。完成后报告修改的文件列表。"
Write-HookContext -EventName 'SubagentStart' -Context $context
