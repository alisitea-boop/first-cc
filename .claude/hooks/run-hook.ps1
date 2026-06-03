param([Parameter(Mandatory)][string]$HookName)
if (-not $env:CLAUDE_PROJECT_DIR) {
    $env:CLAUDE_PROJECT_DIR = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
}
$psHook = Join-Path $PSScriptRoot "$HookName.ps1"
$shHook = Join-Path $PSScriptRoot "$HookName.sh"
if ($IsWindows -or $env:OS -match 'Windows') {
    if (Test-Path -LiteralPath $psHook) { . $psHook; exit 0 }
}
if (Test-Path -LiteralPath $shHook) { & bash $shHook; exit $LASTEXITCODE }
Write-Error "Hook not found: $HookName"; exit 1