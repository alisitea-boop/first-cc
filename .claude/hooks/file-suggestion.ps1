# fileSuggestion — prioritize SDLC files for @ completion
. "$PSScriptRoot\lib\SdlcState.ps1"

$projectDir = Get-SdlcProjectDir
$sdlcFiles = @(
    '.claude\project-state.md',
    'CLAUDE.md',
    '.claude\settings.json',
    '.claude\prd.md'
)

foreach ($f in $sdlcFiles) {
    $full = Join-Path $projectDir $f
    if (Test-Path $full) { Write-Output ($f -replace '\\','/') }
}

$rulesDir = Join-Path $projectDir '.claude\rules'
if (Test-Path $rulesDir) {
    Get-ChildItem $rulesDir -Filter '*.md' | ForEach-Object {
        Write-Output (".claude/rules/$($_.Name)")
    }
}

$reviewsDir = Join-Path $projectDir '.claude\reviews'
if (Test-Path $reviewsDir) {
    Get-ChildItem $reviewsDir -Filter '*.md' |
        Sort-Object LastWriteTime -Descending |
        Select-Object -First 5 |
        ForEach-Object { Write-Output (".claude/reviews/$($_.Name)") }
}
