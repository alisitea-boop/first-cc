. "$PSScriptRoot\lib\SdlcState.ps1"
try {
    $inputJson = Read-HookInput
    $command = Get-ToolInputField $inputJson 'command'
    if (-not $command) { Write-HookAllow; exit 0 }
    $state = Read-SdlcState
    if (-not $state) { Write-HookAllow; exit 0 }
    if (Test-IsCreativeRuntimeCommand $command $state) { Write-HookAllow; exit 0 }
    $phaseNum = $state.PhaseNum
    if ($phaseNum -ge 5) { Write-HookAllow; exit 0 }
    if (Test-IsGitWriteCommand $command) {
        Write-HookDeny -EventName 'PreToolUse' -Reason "P$phaseNum 不允许 git 提交（P5可用）"; exit 0
    }
    if ($phaseNum -ge 3) { Write-HookAllow; exit 0 }
    if (Test-IsTestCommand $command) {
        Write-HookDeny -EventName 'PreToolUse' -Reason "P$phaseNum 不允许测试（P3可用）"; exit 0
    }
    Write-HookAllow; exit 0
} catch { Write-HookAllow; exit 0 }