# 布局：顶部中间=常用 | 最左列=创作办公 | 最右列=游戏与工具
#   powershell -ExecutionPolicy Bypass -File "d:\first cc\desktop-layout\Apply-DesktopLayout.ps1"
$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$Layout = Get-Content (Join-Path $Root "layout.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$Desk = [Environment]::GetFolderPath("Desktop")
$BagPath = "HKCU:\Software\Microsoft\Windows\Shell\Bags\1\Desktop"

Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class DeskIcon {
  public const int LVM_FIRST = 0x1000;
  public const int LVM_SETITEMPOSITION = LVM_FIRST + 15;
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string w);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindowEx(IntPtr p, IntPtr a, string c, string w);
  [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, IntPtr l);
  public static IntPtr GetListView() {
    IntPtr worker = IntPtr.Zero, defView = IntPtr.Zero;
    while (true) {
      worker = FindWindowEx(IntPtr.Zero, worker, "WorkerW", null);
      if (worker == IntPtr.Zero) break;
      defView = FindWindowEx(worker, IntPtr.Zero, "SHELLDLL_DefView", null);
      if (defView != IntPtr.Zero) break;
    }
    if (defView == IntPtr.Zero) {
      IntPtr prog = FindWindow("Progman", null);
      defView = FindWindowEx(prog, IntPtr.Zero, "SHELLDLL_DefView", null);
    }
    return FindWindowEx(defView, IntPtr.Zero, "SysListView32", "FolderView");
  }
  public static void SetPos(IntPtr lv, int idx, int x, int y) {
    IntPtr lparam = (IntPtr)((y << 16) | (x & 0xFFFF));
    SendMessage(lv, LVM_SETITEMPOSITION, (IntPtr)idx, lparam);
  }
}
"@

function Get-LayoutDisplayName($fileName) {
  [System.IO.Path]::GetFileNameWithoutExtension($fileName)
}

function Test-OnDesktop($fileName) {
  Test-Path (Join-Path $Desk $fileName)
}

function Resolve-DesktopEntry($entry) {
  if ($entry -is [string]) {
    if (Test-OnDesktop $entry) { return $entry }
    return $null
  }
  if ($entry.names) {
    foreach ($n in $entry.names) {
      if (Test-OnDesktop $n) { return $n }
    }
  }
  $null
}

function Ensure-DesktopShortcuts {
  if (-not $Layout.create_shortcuts) { return }
  $wsh = New-Object -ComObject WScript.Shell
  foreach ($prop in $Layout.create_shortcuts.PSObject.Properties) {
    $lnkName = $prop.Name
    $target = [string]$prop.Value
    $lnkPath = Join-Path $Desk $lnkName
    if (-not (Test-Path $lnkPath) -and (Test-Path $target)) {
      $s = $wsh.CreateShortcut($lnkPath)
      $s.TargetPath = $target
      $s.Save()
      Write-Host "  + 已创建桌面快捷方式: $lnkName" -ForegroundColor Cyan
    }
  }
}

function Get-DesktopIconMap {
  $shell = New-Object -ComObject Shell.Application
  $folder = $shell.Namespace($Desk)
  $map = @{}
  $i = 0
  foreach ($item in $folder.Items()) {
    $map[$item.Name] = $i
    $i++
  }
  $map
}

function Disable-AutoArrange {
  $flags = (Get-ItemProperty -Path $BagPath -Name FFlags -ErrorAction SilentlyContinue).FFlags
  if ($flags -eq 1075839525) {
    Set-ItemProperty -Path $BagPath -Name FFlags -Value 1075839524
    Write-Host "  ✓ 已关闭「自动排列图标」" -ForegroundColor Gray
  }
}

Ensure-DesktopShortcuts

$listView = [DeskIcon]::GetListView()
if ($listView -eq [IntPtr]::Zero) {
  Write-Host "未找到桌面图标列表。请先取消「自动排列图标」后重试。" -ForegroundColor Red
  exit 1
}

Disable-AutoArrange

$iconMap = Get-DesktopIconMap

function Get-IconIndex($layoutFileName) {
  $display = Get-LayoutDisplayName $layoutFileName
  if ($iconMap.ContainsKey($display)) { return $iconMap[$display] }
  -1
}

$positions = @{}
$screenW = if ($Layout.screen.width) { [int]$Layout.screen.width } else { 1920 }

# 顶部中间：常用（微信/QQ/Cursor/Spotify/Chrome）
$z = $Layout.zones.top_primary
$topResolved = @()
foreach ($entry in $Layout.assignments.top_primary) {
  $file = Resolve-DesktopEntry $entry
  if ($file) { $topResolved += $file }
  elseif ($entry.PSObject.Properties['names'] -and (($entry.names | Out-String) -match '微信|WeChat|Weixin')) {
    Write-Host "  ! 未找到微信快捷方式，请把微信图标拖到桌面后再运行" -ForegroundColor Yellow
  }
}

$step = [int]$z.xStep
$iw = if ($z.iconWidth) { [int]$z.iconWidth } else { 80 }
$span = [Math]::Max(0, ($topResolved.Count - 1) * $step) + $iw
$x = [int](($screenW - $span) / 2)
foreach ($file in $topResolved) {
  $positions[$file] = @{ x = $x; y = [int]$z.y }
  $x += $step
}

function Add-EdgeColumn($zoneName, $assignName) {
  $z = $Layout.zones.$zoneName
  if (-not $z) { return }
  $y = [int]$z.yStart
  foreach ($entry in $Layout.assignments.$assignName) {
    $file = Resolve-DesktopEntry $entry
    if ($file) {
      $script:positions[$file] = @{ x = [int]$z.x; y = $y }
      $y += [int]$z.yStep
    }
  }
}

Add-EdgeColumn "left_edge" "left_edge"
Add-EdgeColumn "right_edge" "right_edge"

$ok = 0
foreach ($kv in $positions.GetEnumerator()) {
  $idx = Get-IconIndex $kv.Key
  if ($idx -ge 0) {
    [DeskIcon]::SetPos($listView, $idx, $kv.Value.x, $kv.Value.y)
    $ok++
    Write-Host ("  ✓ {0} → ({1},{2})" -f (Get-LayoutDisplayName $kv.Key), $kv.Value.x, $kv.Value.y)
  }
}

$archive = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "Desktop-Archive"
New-Item $archive -ItemType Directory -Force | Out-Null
foreach ($name in $Layout.assignments.relocate_off_desktop) {
  $p = Join-Path $Desk $name
  if (Test-Path $p) {
    Move-Item $p (Join-Path $archive $name) -Force
    Write-Host ("  已移出桌面: {0}" -f $name) -ForegroundColor Cyan
  }
}

Write-Host ""
Write-Host "已排列 $ok 个图标。" -ForegroundColor Green
Write-Host "  顶部中间 = 微信·QQ·Cursor·Spotify·Chrome（本机有的会排上）"
Write-Host "  最左侧 = 剪辑/Adobe/办公  |  最右侧 = 游戏/网盘/其他"
Write-Host "若位置未变：桌面右键 → 查看 → 取消「自动排列图标」，再运行本脚本。"
