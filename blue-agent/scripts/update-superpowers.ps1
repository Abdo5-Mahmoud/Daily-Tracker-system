# Script to pull latest Superpowers updates and verify NTFS link
Write-Host "Updating Superpowers from origin/main..." -ForegroundColor Cyan

if (Test-Path .\blue-agent\superpowers\.git) {
    git -C .\blue-agent\superpowers pull origin main
    $latestCommit = git -C .\blue-agent\superpowers log -1 --oneline
    Write-Host "Superpowers is now at: $latestCommit" -ForegroundColor Green
} else {
    Write-Warning "blue-agent/superpowers directory or .git not found."
}

# Verify Directory Junction
$junctionTarget = (Get-Item "$env:USERPROFILE\.gemini\config\plugins\superpowers").Target
Write-Host "Active Global Antigravity Junction points to: $junctionTarget" -ForegroundColor Yellow
