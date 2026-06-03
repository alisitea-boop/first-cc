. "$PSScriptRoot\lib\SdlcState.ps1"
$inputJson = Read-HookInput
$source = Get-JsonField $inputJson 'source'
if (-not $source) { $source = 'startup' }
$state = Read-SdlcState
if (-not $state) { exit 0 }
$mode = Get-ModeLabel $state
$persist = ''
if ($state.Roadmap) { $persist += '有长期规划，' }
if ($state.CompletedCount -gt 0) { $persist += "已完成$($state.CompletedCount)个任务，" }
$fc = $state.ModifiedFiles.Count
if ($state.TaskMode -eq 'creative') {
    $context = "创意模式 C1-C4。${persist}任务=$($state.Task)。Read CREATIVE.md 开始。MCP: Pictify/devsigner。"
} elseif ($state.Phase -eq 'P0' -or [string]::IsNullOrWhiteSpace($state.Phase)) {
    $context = "模式=$mode，P0 等待任务。创意词→creative，开发词→dev。/creative /dev 切换。"
} else {
    $context = "模式=$mode，阶段=$($state.Phase)，任务=$($state.Task)，已改${fc}个文件。${persist}Read project-state.md。"
}
if ($env:CLAUDE_ENV_FILE) {
    Add-Content $env:CLAUDE_ENV_FILE "SDLC_PHASE=$($state.Phase)"
    Add-Content $env:CLAUDE_ENV_FILE "SDLC_MODE=$($state.TaskMode)"
}
Write-HookContext -EventName 'SessionStart' -Context $context