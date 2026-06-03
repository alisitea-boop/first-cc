. "$PSScriptRoot\lib\SdlcState.ps1"
$state = Read-SdlcState
if (-not $state) { exit 0 }
$mode = Get-ModeLabel $state
if ($state.TaskMode -eq 'creative') {
    $context = "[创意模式] C1-C4 直接交付。MCP生图+完整文件。L4推理+一次给全。"
} elseif ($state.Phase -ne 'P0') {
    $context = "[dev $($state.Phase)] 遵守 SDLC 阶段限制。"
} else {
    $context = "[模式=$mode] 自动识别创意/开发。复杂任务用 L4 推理链。"
}
Write-HookContext -EventName 'UserPromptSubmit' -Context $context