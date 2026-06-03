# 发布手机版（多文件上传）
$ErrorActionPreference = "Stop"
$Root = Split-Path $PSScriptRoot -Parent
$Site = Join-Path $Root "deploy\mobile-site"
$Zip = Join-Path $Root "dist\mobile-site.zip"

Write-Host "打包手机版..."
New-Item -ItemType Directory -Path "$Site\assets\voices" -Force | Out-Null
Copy-Item (Join-Path $Root "love_for_kewei_mobile.html") (Join-Path $Site "index.html") -Force
Copy-Item (Join-Path $Root "assets\kanna_ref.png"), (Join-Path $Root "assets\bgm.mp3") "$Site\assets\" -Force
Get-ChildItem (Join-Path $Root "assets\voices\p*.mp3"), (Join-Path $Root "assets\voices\extra*.mp3") | Copy-Item -Destination "$Site\assets\voices\" -Force

Write-Host "上传全部文件..."
$curlArgs = @('-s','-X','POST','https://ext.tiiny.host/v1/upload','-H','x-email: kewei.mobile@temp.local')
Get-ChildItem $Site -Recurse -File | ForEach-Object {
  $rel = $_.FullName.Substring($Site.Length + 1).Replace('\', '/')
  $curlArgs += @('-F', "files=@$($_.FullName);filename=$rel")
}
$resp = & curl.exe @curlArgs
$obj = $resp | ConvertFrom-Json
if (-not $obj.success) {
  if (Test-Path $Zip) { Remove-Item $Zip -Force }
  Compress-Archive -Path "$Site\*" -DestinationPath $Zip -Force
  $resp = curl.exe -s -X POST "https://ext.tiiny.host/v1/upload" -H "x-email: kewei.mobile@temp.local" -F "files=@$Zip"
  $obj = $resp | ConvertFrom-Json
}
if (-not $obj.success) { Write-Error "上传失败: $resp"; exit 1 }

$url = "https://$($obj.data.link)"
Write-Host "发布成功：$url" -ForegroundColor Green
@("手机版链接：","","$url","","微信：复制 → 浏览器打开") | Set-Content (Join-Path $Root "docs\手机版-使用说明.txt") -Encoding UTF8
"[InternetShortcut]`nURL=$url`nIconIndex=0" | Set-Content (Join-Path $env:USERPROFILE "Desktop\康娜告白-手机版.url") -Encoding ASCII
