. "$PSScriptRoot\lib\SdlcState.ps1"
$raw = [Console]::In.ReadToEnd()
if ($raw -match '"stop_hook_active"\s*:\s*true') { exit 0 }
$state = Read-SdlcState
if (-not $state) { exit 0 }
if ($state.TaskMode -eq 'creative') {
    $checks = '创意模式：C4交付清单(路径+用法)写了吗？关键视觉尝试 Pictify 了吗？'
} elseif ($state.PhaseNum -eq 0) { exit 0 }
else {
    $checks = switch ($state.PhaseNum) {
        1 { 'P1: 等 PRD 确认' }
        2 { 'P2: 完成→P3，无需/review' }
        3 { 'P3: 完成→P4 /review' }
        4 { 'P4: /review 通过后→P5' }
        5 { 'P5: 交付摘要' }
        default { '' }
    }
}
if ($checks) {
    Write-HookContext -EventName 'Stop' -Context "[自检] $checks" -StopReason
}