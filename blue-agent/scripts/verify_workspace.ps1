param(
    [switch]$SkipProcessAudit
)

$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Push-Location $repoRoot

$failures = [System.Collections.Generic.List[string]]::new()
$warnings = [System.Collections.Generic.List[string]]::new()

function Invoke-Step {
    param([string]$Label, [scriptblock]$Action)
    Write-Host "[*] $Label..."
    try {
        & $Action
        if ($LASTEXITCODE -and $LASTEXITCODE -ne 0) {
            throw "Exited with code $LASTEXITCODE"
        }
        Write-Host "    [PASS] $Label"
    } catch {
        $msg = "${Label}: $($_.Exception.Message)"
        $script:failures.Add($msg)
        Write-Host "    [FAIL] $msg" -ForegroundColor Red
    }
}

try {
    Invoke-Step "MCP Server Suite (workspace-tools)" {
        python blue-agent/mcp/workspace-tools/test_mcp_server.py
    }

    Invoke-Step "Task Lifecycle Auditor Tests" {
        powershell -ExecutionPolicy Bypass -File blue-agent/scripts/tests/test_manage_task_lifecycle.ps1
    }

    Invoke-Step "Text Formatting Gate Tests" {
        node blue-agent/scripts/tests/test_audit_text_formatting.js
    }

    if (Test-Path "blue-agent/scripts/tests/test_multi_model_router.py") {
        Invoke-Step "Multi-Model Router Tests" {
            python blue-agent/scripts/tests/test_multi_model_router.py
        }
    }

    Invoke-Step "Core Markdown Relative Link Integrity" {
        $coreDocs = @(
            "AGENTS.md",
            "README.md",
            "blue-agent/README.md",
            "WORKSPACE_MENTAL_MODEL.md"
        ) + (Get-ChildItem "blue-agent/skills" -Filter "SKILL.md" -Recurse | ForEach-Object { $_.FullName })

        $broken = @()
        $linkRe = [regex]'\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)'
        foreach ($doc in $coreDocs) {
            $docPath = if ([System.IO.Path]::IsPathRooted($doc)) { $doc } else { Join-Path $repoRoot $doc }
            if (-not (Test-Path $docPath)) {
                $broken += "Missing core doc: $doc"
                continue
            }
            $docDir = Split-Path -Parent $docPath
            $lines = Get-Content $docPath -Encoding UTF8
            $inCode = $false
            foreach ($line in $lines) {
                if ($line.Trim().StartsWith('```')) { $inCode = -not $inCode; continue }
                if ($inCode) { continue }
                foreach ($m in $linkRe.Matches($line)) {
                    $target = $m.Groups[1].Value.Trim()
                    if ($target -match '^(https?:|mailto:|conversation:)') { continue }
                    if ($target.StartsWith('file:///')) {
                        $fsPath = $target.Substring(8) -replace '/', '\'
                        if (-not (Test-Path $fsPath)) { $broken += "$doc -> $target" }
                        continue
                    }
                    $resolved = Join-Path $docDir $target
                    if (-not (Test-Path $resolved)) {
                        $rootResolved = Join-Path $repoRoot $target
                        if (-not (Test-Path $rootResolved)) {
                            $broken += "$doc -> $target"
                        }
                    }
                }
            }
        }
        if ($broken.Count -gt 0) {
            throw ("Broken links:`n" + ($broken -join "`n"))
        }
    }

    Invoke-Step "Active Stale Pre-Refactor Path Scan" {
        $scanFiles = Get-ChildItem -Path "blue-agent", "store/scripts", "programming/career", "programming/daily-challenges" -File -Include *.md,*.ps1,*.js,*.py,*.json -Recurse -ErrorAction SilentlyContinue |
            Where-Object { $_.FullName -notmatch '\\superpowers\\|\\node_modules\\|verify_workspace\.ps1$' }
        $hits = $scanFiles | Select-String -Pattern "local-business-store|engineering-learning|workspace_mcp_server"
        if ($hits) {
            $summary = ($hits | ForEach-Object { "$($_.Filename):$($_.LineNumber)" }) -join ", "
            throw "Stale paths found in: $summary"
        }
    }

    Write-Host "[*] Checking Runtime Readiness..."
    if (-not (Test-Path ".git/hooks/pre-commit")) {
        $warnings.Add("Git pre-commit hook not installed at .git/hooks/pre-commit (run blue-agent/scripts/install_hooks.ps1).")
    }
    if (-not (Test-Path "store/market-intelligence/amazon_market.db")) {
        $warnings.Add("Missing store/market-intelligence/amazon_market.db.")
    }
    if (Test-Path ".env") {
        $envMap = @{}
        foreach ($rawLine in Get-Content ".env") {
            $trimmed = $rawLine.Trim()
            if (-not $trimmed -or $trimmed.StartsWith("#") -or ($trimmed -notmatch "=")) { continue }
            $parts = $trimmed -split "=", 2
            $k = $parts[0].Trim()
            $v = $parts[1].Trim().Trim('"').Trim("'")
            $envMap[$k] = $v
        }
        if (-not $envMap["NOTION_TOKEN"]) { $warnings.Add("NOTION_TOKEN is empty in .env") }
        if (-not $envMap["OPENROUTER_API_KEY"]) { $warnings.Add("OPENROUTER_API_KEY is empty in .env (external OpenRouter deliberation disabled)") }
    } else {
        $warnings.Add(".env file missing (copy .env.example to .env)")
    }

    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        $warnings.Add("GitHub CLI (gh) not installed in PATH")
    }

    if (-not $SkipProcessAudit) {
        $staleProc = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
            Where-Object { $_.CommandLine -match 'scripts[\\/]+workspace_mcp_server\.py' }
        if ($staleProc) {
            $pids = ($staleProc | ForEach-Object { $_.ProcessId }) -join ", "
            $warnings.Add("Stale workspace-tools MCP process still running old pre-refactor script (PID: $pids). Reload MCP Servers in Antigravity UI.")
        }
    }

    Write-Host ""
    if ($warnings.Count -gt 0) {
        Write-Host "WARNINGS ($($warnings.Count)):" -ForegroundColor Yellow
        foreach ($w in $warnings) { Write-Host "  [WARN] $w" -ForegroundColor Yellow }
    }
    if ($failures.Count -gt 0) {
        Write-Host "FAILURES ($($failures.Count)):" -ForegroundColor Red
        foreach ($f in $failures) { Write-Host "  [FAIL] $f" -ForegroundColor Red }
        exit 1
    }
    Write-Host "[+] WORKSPACE VERIFICATION PASSED (0 failures, $($warnings.Count) runtime warnings)"
} finally {
    Pop-Location
}
