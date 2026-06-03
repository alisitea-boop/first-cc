. "$PSScriptRoot\lib\SdlcState.ps1"
try {
    $inputJson = Read-HookInput
    $filePath = Get-ToolInputField $inputJson 'file_path'
    if (-not $filePath) { Write-HookAllow; exit 0 }
    if (Test-DocExtension $filePath) { Write-HookAllow; exit 0 }
    if ($filePath -match '\.env(\.|$)') { Write-HookAllow; exit 0 }
    $state = Read-SdlcState
    if (-not $state) { Write-HookAllow; exit 0 }
    if (Test-IsCreativeMode $state) { Write-HookAllow; exit 0 }
    if ($state.TaskMode -eq 'auto' -and (Test-CreativeFile $filePath)) { Write-HookAllow; exit 0 }
    $phaseNum = $state.PhaseNum
    if ($phaseNum -ge 2) { Write-HookAllow; exit 0 }
    if ($phaseNum -eq 1) {
        $ext = [System.IO.Path]::GetExtension($filePath).TrimStart('.').ToLower()
        if ($ext -in @('html','css')) { Write-HookAllow; exit 0 }
    }
    Write-HookDeny -EventName 'PreToolUse' -Reason "dev模式 P$phaseNum 不允许改代码。用 /creative 切换创意模式"
} catch { Write-HookAllow; exit 0 }