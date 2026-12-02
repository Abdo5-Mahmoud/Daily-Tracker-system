param(
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$srcHook = Join-Path $PSScriptRoot "hooks\pre-commit"
$dstHook = Join-Path $repoRoot ".git\hooks\pre-commit"

if (-not (Test-Path $srcHook)) {
    throw "Missing source hook template: $srcHook"
}

if ((Test-Path $dstHook) -and -not $Force) {
    Write-Host "Hook already exists at $dstHook (pass -Force to overwrite)."
    exit 0
}

Copy-Item -Path $srcHook -Destination $dstHook -Force
Write-Host "Installed pre-commit hook at $dstHook"
