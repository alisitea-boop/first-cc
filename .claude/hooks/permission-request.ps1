# PermissionRequest — auto-decide permissions by SDLC phase
. "$PSScriptRoot\lib\SdlcState.ps1"

$inputJson = Read-HookInput
$state = Read-SdlcState
$phaseNum = if ($state) { $state.PhaseNum } else { 0 }

$toolName = Get-ToolInputField $inputJson 'tool_name'
$toolAction = Get-ToolInputField $inputJson 'command'
if (-not $toolAction) { $toolAction = Get-ToolInputField $inputJson 'file_path' }

$behavior = 'allow'
$message = ''

switch ($toolName) {
    { $_ -in @('Write','Edit') } {
        if (Test-DocExtension $toolAction) {
            $behavior = 'allow'
        } else {
            $ext = [System.IO.Path]::GetExtension($toolAction).TrimStart('.').ToLower()
            if ($ext -in @('html','css')) {
                if ($phaseNum -ge 1) { $behavior = 'allow' }
                else { $behavior = 'deny'; $message = "阶段 P$phaseNum 不允许修改文件" }
            } elseif ($phaseNum -ge 2) {
                $behavior = 'allow'
            } else {
                $behavior = 'deny'
                $message = "阶段 P$phaseNum 不允许修改代码文件（P2 起可用，P1 仅允许原型 HTML/CSS）"
            }
        }
    }
    'Bash' {
        if ($toolAction -match 'git\s+(status|diff|log|branch|stash)') {
            $behavior = 'allow'
        } elseif ($toolAction -match 'rm\s+-rf|--force|reset\s+--hard') {
            exit 0
        } elseif (Test-IsGitWriteCommand $toolAction) {
            if ($phaseNum -ge 5) { $behavior = 'allow' }
            else { $behavior = 'deny'; $message = 'Git 提交操作仅 P5 允许' }
        } elseif (Test-IsTestCommand $toolAction) {
            if ($phaseNum -ge 3) { $behavior = 'allow' }
            else { $behavior = 'deny'; $message = '测试命令仅 P3 起允许' }
        } elseif ($toolAction -match 'npx\s+eslint|npx\s+tsc|npm\s+run\s+lint|npm\s+run\s+build') {
            $behavior = 'allow'
        } elseif ($phaseNum -ge 2) {
            $behavior = 'allow'
        }
    }
    'Chrome' {
        if ($phaseNum -eq 1 -or $phaseNum -ge 3) { $behavior = 'allow' }
        else { $behavior = 'deny'; $message = 'Chrome 仅在 P1（原型展示）和 P3+（测试/审查）阶段允许' }
    }
    { $_ -in @('Read','Glob','Grep','WebSearch','WebFetch') } {
        $behavior = 'allow'
    }
    default { exit 0 }
}

if ($behavior -eq 'deny' -and $message) {
    Write-HookPermission -Behavior 'deny' -Message $message
} elseif ($behavior -eq 'allow') {
    Write-HookPermission -Behavior 'allow'
}
