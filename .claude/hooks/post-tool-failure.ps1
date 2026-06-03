# PostToolUseFailure — recovery suggestions after tool failure
. "$PSScriptRoot\lib\SdlcState.ps1"

$inputJson = Read-HookInput
$state = Read-SdlcState
$phase = if ($state) { $state.Phase } else { 'P0' }
$toolName = Get-ToolInputField $inputJson 'tool_name'
if (-not $toolName) { $toolName = 'unknown' }

$context = "[SDLC 工具失败] 阶段=$phase，工具=$toolName。建议：(1) 检查命令/路径是否正确 (2) 确认当前阶段允许此操作 (3) 如为权限问题检查 permissions 配置 (4) 更新 project-state.md 记录异常。"
Write-HookContext -EventName 'PostToolUseFailure' -Context $context
