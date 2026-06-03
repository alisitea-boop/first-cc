# SDLC + Creative shared helpers

function Get-SdlcProjectDir {
    if ($env:CLAUDE_PROJECT_DIR) { return $env:CLAUDE_PROJECT_DIR.Trim('"') }
    return (Get-Location).Path
}

function Get-SdlcStatePath {
    return Join-Path (Get-SdlcProjectDir) ".claude\project-state.md"
}

function Read-HookInput {
    try {
        $raw = [Console]::In.ReadToEnd()
        if ([string]::IsNullOrWhiteSpace($raw)) { return $null }
        return $raw | ConvertFrom-Json
    } catch { return $null }
}

function Get-JsonField {
    param([object]$Data, [string]$Field)
    if (-not $Data) { return $null }
    if ($Data.PSObject.Properties[$Field]) { return $Data.$Field }
    return $null
}

function Get-ToolInputField {
    param([object]$Data, [string]$Field)
    $value = Get-JsonField $Data $Field
    if ($value) { return $value }
    $toolInput = Get-JsonField $Data 'tool_input'
    if ($toolInput) { return Get-JsonField $toolInput $Field }
    return $null
}

function Read-SdlcState {
    $path = Get-SdlcStatePath
    if (-not (Test-Path $path)) { return $null }
    $lines = Get-Content $path -Encoding UTF8
    $state = @{
        Phase='P0'; PhaseNum=0; Task=''; KeyContext=''; Roadmap=''; PrdFile=''
        TaskMode='auto'; CreativeBrief=''
        ModifiedFiles=@(); CompletedCount=0; HasLastUpdated=$false
    }
    $inModified=$false; $inCompleted=$false
    foreach ($line in $lines) {
        if ($line -match '^current_phase:\s*(\S+)') {
            $state.Phase = $Matches[1] -replace '#.*','' -replace '\s',''
            $state.PhaseNum = [int]($state.Phase -replace '\D','')
            $inModified=$false; $inCompleted=$false; continue
        }
        if ($line -match '^task_mode:\s*(\S+)') {
            $state.TaskMode = $Matches[1] -replace '#.*','' -replace '\s',''
            continue
        }
        if ($line -match '^creative_brief:\s*"?(.+?)"?\s*(#|$)') {
            $state.CreativeBrief = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^task_description:\s*"?(.+?)"?\s*(#|$)') {
            $state.Task = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^key_context:\s*"?(.+?)"?\s*(#|$)') {
            $state.KeyContext = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^project_roadmap:\s*"?(.+?)"?\s*(#|$)') {
            $state.Roadmap = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^prd_file:\s*"?(.+?)"?\s*(#|$)') {
            $state.PrdFile = $Matches[1].Trim('"').Trim(); continue
        }
        if ($line -match '^last_updated:') { $state.HasLastUpdated=$true; continue }
        if ($line -match '^modified_files:') { $inModified=$true; $inCompleted=$false; continue }
        if ($line -match '^completed_tasks:') { $inCompleted=$true; $inModified=$false; continue }
        if ($line -match '^\s*-\s*"(.+)"' -and $inModified) { $state.ModifiedFiles += $Matches[1]; continue }
        if ($line -match '^\s*-\s*task:' -and $inCompleted) { $state.CompletedCount++; continue }
        if ($line -match '^[a-z_]+:' -and -not ($line -match '^\s')) { $inModified=$false; $inCompleted=$false }
    }
    return $state
}

function Test-IsCreativeMode {
    param([hashtable]$State)
    if (-not $State) { return $false }
    return $State.TaskMode -in @('creative','C')
}

function Test-CreativeFile {
    param([string]$Path)
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    $ext = [System.IO.Path]::GetExtension($Path).TrimStart('.').ToLower()
    $creativeExt = @('html','htm','css','scss','sass','less','js','ts','tsx','jsx','vue','svelte','py','svg','fountain','csv')
    if ($ext -notin $creativeExt) { return $false }
    $norm = $Path -replace '\\','/'
    return $norm -match '(^|/)(designs|scripts|assets|kewei-kanna|mobile-site|frames|archive)(/|$)'
}

function Test-DocExtension {
    param([string]$Path)
    $ext = [System.IO.Path]::GetExtension($Path).TrimStart('.').ToLower()
    return $ext -in @('md','txt','json','yaml','yml','toml','ini','cfg','conf','csv','xml','svg','log','gitignore','editorconfig','prettierrc','eslintrc','lock')
}

function Test-IsTestCommand {
    param([string]$Command)
    if ([string]::IsNullOrWhiteSpace($Command)) { return $false }
    $patterns = @('npm\s+(test|run\s+test)','npx\s+(jest|vitest|mocha)','yarn\s+test','pnpm\s+test','pytest','go\s+test','cargo\s+test','\bjest\b','\bvitest\b')
    foreach ($p in $patterns) { if ($Command -match $p) { return $true } }
    return $false
}

function Test-IsGitWriteCommand {
    param([string]$Command)
    if ([string]::IsNullOrWhiteSpace($Command)) { return $false }
    return $Command -match 'git\s+(commit|push|tag|merge\s)'
}

function Test-IsCreativeRuntimeCommand {
    param([string]$Command, [hashtable]$State)
    if (-not $Command) { return $false }
    if (Test-IsCreativeMode $State) { return $true }
    if ($State.TaskMode -eq 'auto') {
        return $Command -match 'python|py\s|node\s|npm\s|npx\s|ffmpeg|powershell'
    }
    return $false
}

function Write-HookContext {
    param([string]$EventName, [string]$Context, [switch]$StopReason)
    if ($StopReason) { $obj = @{ stopReason = $Context } }
    else { $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; additionalContext = $Context } } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookAllow {
    param([string]$EventName = 'PreToolUse')
    $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; permissionDecision = 'allow' } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookDeny {
    param([string]$EventName, [string]$Reason)
    $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; permissionDecision = 'deny'; permissionDecisionReason = $Reason } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookPermission {
    param([string]$Behavior, [string]$Message = '')
    if ($Behavior -eq 'deny' -and $Message) {
        $obj = @{ hookSpecificOutput = @{ hookEventName = 'PermissionRequest'; decision = @{ behavior = 'deny'; message = $Message } } }
    } else {
        $obj = @{ hookSpecificOutput = @{ hookEventName = 'PermissionRequest'; decision = @{ behavior = 'allow' } } }
    }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Get-PhaseName {
    param([string]$Phase)
    switch ($Phase) {
        'P0' { '等待任务' } 'P1' { '需求+设计' } 'P2' { '编码' }
        'P3' { '测试' } 'P4' { '审查' } 'P5' { '交付' } default { '未知' }
    }
}

function Get-ModeLabel {
    param([hashtable]$State)
    if (-not $State) { return '?' }
    switch ($State.TaskMode) {
        'creative' { '创意' } 'dev' { '开发' } default { '自动' }
    }
}