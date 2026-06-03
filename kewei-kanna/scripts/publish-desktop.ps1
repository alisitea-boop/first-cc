# 打包并发布电脑版（多文件上传，确保 CSS/图片/配音都能加载）
$ErrorActionPreference = "Stop"
& (Join-Path $PSScriptRoot "package-desktop.ps1")

$Root = Split-Path $PSScriptRoot -Parent
$Site = Join-Path $Root "deploy\desktop-site"

Write-Host "上传全部文件（约 8MB，请稍候）..."
$curlArgs = @(
  '-s', '-X', 'POST', 'https://ext.tiiny.host/v1/upload',
  '-H', 'x-email: kewei.desktop@temp.local'
)
Get-ChildItem $Site -Recurse -File | ForEach-Object {
  $rel = $_.FullName.Substring($Site.Length + 1).Replace('\', '/')
  $curlArgs += @('-F', "files=@$($_.FullName);filename=$rel")
}

$resp = & curl.exe @curlArgs
$obj = $resp | ConvertFrom-Json
if (-not $obj.success) {
  Write-Host "多文件上传失败，尝试 zip 方式..." -ForegroundColor Yellow
  $Zip = Join-Path $Root "dist\desktop-site.zip"
  $resp = curl.exe -s -X POST "https://ext.tiiny.host/v1/upload" -H "x-email: kewei.desktop@temp.local" -F "files=@$Zip"
  $obj = $resp | ConvertFrom-Json
}
if (-not $obj.success) { Write-Error "上传失败: $resp"; exit 1 }

$url = "https://$($obj.data.link)"
Write-Host ""
Write-Host "发布成功！打开链接：" -ForegroundColor Green
Write-Host $url -ForegroundColor Cyan

# 验证资源是否可访问
$cssOk = (curl.exe -sI "$url/assets/kewei_dessert_theme.css" | Select-String "200 OK")
$imgOk = (curl.exe -sI "$url/assets/kanna_ref.png" | Select-String "200 OK")
if ($cssOk -and $imgOk) {
  Write-Host "资源检测：CSS + 立绘 正常" -ForegroundColor Green
} else {
  Write-Host "警告：部分资源仍无法加载，请用 Netlify Drop 部署 desktop-site 文件夹" -ForegroundColor Yellow
  Write-Host "  https://app.netlify.com/drop" -ForegroundColor Yellow
}

$txt = Join-Path $Root "docs\电脑版-部署说明.txt"
$body = Get-Content $txt -Raw -Encoding UTF8
if ($body -match '最新在线链接') {
  $body = $body -replace '(?s)最新在线链接（自动发布）\r?\n─+\r?\nhttps?://[^\r\n]+', "最新在线链接（自动发布）`r`n──────────────────────────────────────`r`n$url"
} else {
  $body += "`r`n──────────────────────────────────────`r`n最新在线链接（自动发布）`r`n──────────────────────────────────────`r`n$url`r`n"
}
Set-Content -Path $txt -Value $body -Encoding UTF8 -NoNewline

$desk = Join-Path $env:USERPROFILE "Desktop\康娜告白-电脑版.url"
"[InternetShortcut]`nURL=$url`nIconIndex=0" | Set-Content -Path $desk -Encoding ASCII
Copy-Item $txt (Join-Path $env:USERPROFILE "Desktop\电脑版-部署说明.txt") -Force
Write-Host "已更新桌面快捷方式：康娜告白-电脑版.url"
