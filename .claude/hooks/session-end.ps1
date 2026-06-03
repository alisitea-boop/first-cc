# SessionEnd — archive session summary
. "$PSScriptRoot\lib\SdlcState.ps1"

$state = Read-SdlcState
if (-not $state -or $state.Phase -eq 'P0') { exit 0 }

$reviewsDir = Join-Path (Get-SdlcProjectDir) '.claude\reviews'
if (-not (Test-Path $reviewsDir)) {
    New-Item -ItemType Directory -Path $reviewsDir -Force | Out-Null
}

$timestamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$outFile = Join-Path $reviewsDir "session-end-$timestamp.md"

$modList = if ($state.ModifiedFiles.Count -gt 0) {
    ($state.ModifiedFiles | ForEach-Object { "  - $_" }) -join "`n"
} else {
    '  （无）'
}

$content = @"
# 会话结束摘要

- **结束时间**: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
- **阶段**: $($state.Phase)
- **任务**: $($state.Task)

## 已修改文件
$modList
"@

Set-Content -Path $outFile -Value $content -Encoding UTF8
