. "$PSScriptRoot\lib\SdlcState.ps1"
$state = Read-SdlcState
if (-not $state) { Write-Output '[SDLC] 未初始化'; exit 0 }
$mode = Get-ModeLabel $state
if ($state.TaskMode -eq 'creative') {
    $task = if ($state.Task.Length -gt 24) { $state.Task.Substring(0,24) } else { $state.Task }
    Write-Output "[创意] $task"
} else {
    $name = Get-PhaseName $state.Phase
    $pn = [Math]::Min([Math]::Max($state.PhaseNum,0),5)
    $bar = (1..5 | ForEach-Object { if ($_ -le $pn) { [char]0x25CF } else { [char]0x25CB } }) -join ''
    Write-Output "[$mode $($state.Phase)] $name $bar"
}