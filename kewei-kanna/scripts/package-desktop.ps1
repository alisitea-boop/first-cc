# 打包电脑版静态站（不上传）— 用于 tiiny / Netlify / Surge 等部署
$ErrorActionPreference = "Stop"
$Root = Split-Path $PSScriptRoot -Parent
$SrcHtml = Join-Path $Root "index.html"
if (-not (Test-Path $SrcHtml)) { $SrcHtml = Join-Path $Root "love_for_kewei.html" }
if (-not (Test-Path $SrcHtml)) { Write-Error "找不到电脑版 HTML（index.html / love_for_kewei.html）"; exit 1 }

$Site = Join-Path $Root "deploy\desktop-site"
$Zip = Join-Path $Root "dist\desktop-site.zip"
$DeskZip = Join-Path $Root "dist\科伟哥哥-电脑版.zip"

Write-Host "打包电脑版静态站..."

if (-not (Test-Path $Site)) { New-Item -ItemType Directory -Path "$Site\assets\voices" -Force | Out-Null }
else { New-Item -ItemType Directory -Path "$Site\assets\voices" -Force | Out-Null }

Copy-Item $SrcHtml (Join-Path $Site "index.html") -Force
$localHtml = Join-Path $Root "love_for_kewei.html"
if ((Resolve-Path $SrcHtml).Path -ne (Resolve-Path $localHtml -ErrorAction SilentlyContinue).Path) {
  Copy-Item $SrcHtml $localHtml -Force
}

Copy-Item (Join-Path $Root "assets\kewei_dessert_theme.css") "$Site\assets\" -Force
Copy-Item (Join-Path $Root "assets\kanna_ref.png") "$Site\assets\" -Force
Copy-Item (Join-Path $Root "assets\bgm.mp3") "$Site\assets\" -Force
Get-ChildItem (Join-Path $Root "assets\voices\p*.mp3"), (Join-Path $Root "assets\voices\extra*.mp3") |
  Copy-Item -Destination "$Site\assets\voices\" -Force

if (Test-Path $Zip) { Remove-Item $Zip -Force }
Compress-Archive -Path "$Site\*" -DestinationPath $Zip -Force
Copy-Item $Zip $DeskZip -Force

$mb = [math]::Round((Get-Item $Zip).Length / 1MB, 1)
Write-Host ""
Write-Host "完成！约 ${mb}MB" -ForegroundColor Green
Write-Host "  文件夹: $Site"
Write-Host "  压缩包: $Zip"
Write-Host "  桌面:   $DeskZip"
Write-Host ""
Write-Host "部署说明: $Root\docs\电脑版-部署说明.txt"
