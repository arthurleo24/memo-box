# 用法：先构建并运行 publish_update.py 生成 latest.json，再执行本脚本
# 例：.\release.ps1 -Repo "OWNER/memo-box" -Notes "修复xx；新增xx"
param(
  [Parameter(Mandatory=$true)][string]$Repo,
  [Parameter(Mandatory=$false)][string]$Notes = ""
)
$ErrorActionPreference = "Stop"
$cfg = Get-Content "src-tauri/tauri.conf.json" -Raw | ConvertFrom-Json
$ver = $cfg.version
$tag = "v$ver"
$setup = Get-ChildItem "src-tauri/target/release/bundle/nsis/*$ver*setup.exe" | Select-Object -First 1
$sig = Get-ChildItem "src-tauri/target/release/bundle/nsis/*$ver*setup.exe.sig" | Select-Object -First 1
$exe = "src-tauri/target/release/memo-box.exe"
if (-not $setup -or -not $sig) { throw "找不到版本 $ver 的安装包或签名，请先构建" }
if (-not (Test-Path "latest.json")) { throw "缺 latest.json，请先运行 publish_update.py --github $Repo" }
& gh release view $tag --repo $Repo 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) {
  & gh release upload $tag $setup.FullName $sig.FullName latest.json $exe --repo $Repo --clobber
} else {
  & gh release create $tag $setup.FullName $sig.FullName latest.json $exe --repo $Repo --title "MemoBox $ver" --notes $Notes
}
Write-Host "已发布 $tag 到 $Repo"
