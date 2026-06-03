# 尽量恢复为脚本改动前的桌面：自动排列 + 移回被归档的文件
# 用法：powershell -ExecutionPolicy Bypass -File "d:\first cc\desktop-layout\Restore-DesktopLayout.ps1"
$ErrorActionPreference = "Stop"

$Desk = [Environment]::GetFolderPath("Desktop")
$Archive = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "Desktop-Archive"
$BagPath = "HKCU:\Software\Microsoft\Windows\Shell\Bags\1\Desktop"

# 1) 移回曾被脚本挪到文档区的文件
$moved = @("全球百位著名导演0.2.docx")
foreach ($name in $moved) {
  $src = Join-Path $Archive $name
  $dst = Join-Path $Desk $name
  if (Test-Path $src) {
    Move-Item $src $dst -Force
    Write-Host "  ✓ 已放回桌面: $name" -ForegroundColor Cyan
  }
}

# 2) 开启「自动排列图标」（改动前 Windows 默认多为开启）
#    1075839524 = 关，1075839525 = 开（常见 Win10/11 桌面 FFlags）
$current = (Get-ItemProperty -Path $BagPath -Name FFlags -ErrorAction SilentlyContinue).FFlags
if ($current -eq 1075839524) {
  Set-ItemProperty -Path $BagPath -Name FFlags -Value 1075839525
  Write-Host "  ✓ 已开启「自动排列图标」" -ForegroundColor Green
} else {
  Write-Host "  · FFlags 已是 $current，未修改" -ForegroundColor DarkYellow
}

# 3) 刷新桌面：重启资源管理器使布局生效
Write-Host "  正在刷新桌面（重启资源管理器）..." -ForegroundColor Gray
Stop-Process -Name explorer -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
Start-Process explorer.exe

Write-Host ""
Write-Host "已尝试恢复为系统默认网格排列。" -ForegroundColor Green
Write-Host "说明：当时未保存每个图标的精确坐标，无法 100% 还原到改之前的每一个位置。"
Write-Host "若仍不对：桌面右键 → 查看 → 勾选「自动排列图标」和「将图标与网格对齐」。"
