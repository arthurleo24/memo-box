# 发布绿色版：先构建并运行 publish_update.py 生成 latest.json，再执行本脚本
# 例：.\release.ps1 -Repo "OWNER/memo-box" -Notes "更新说明"
param(
  [Parameter(Mandatory=$true)][string]$Repo,
  [Parameter(Mandatory=$false)][string]$Notes = ""
)
$ErrorActionPreference = "Stop"
$cfg = Get-Content "src-tauri/tauri.conf.json" -Raw | ConvertFrom-Json
$ver = $cfg.version
$tag = "v$ver"
$portable = "MemoBox_${ver}_portable.exe"
if (-not (Test-Path $portable)) { throw "缺 $portable，请先运行 publish_update.py" }
if (-not (Test-Path "latest.json")) { throw "缺 latest.json" }
& gh release view $tag --repo $Repo 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) {
  & gh release upload $tag $portable latest.json --repo $Repo --clobber
} else {
  & gh release create $tag $portable latest.json --repo $Repo --title "MemoBox $ver" --notes $Notes
}
Write-Host "已发布 $tag 到 $Repo"
