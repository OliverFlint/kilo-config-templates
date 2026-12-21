# Optional Agent Manager setup hook. No installs, network requests or secret copying.
# REVIEW before copying to .kilo/setup-script.ps1.
# Kilo may already have copied root-level dotenv files BEFORE this hook runs.
$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($env:WORKTREE_PATH) -or [string]::IsNullOrWhiteSpace($env:REPO_PATH)) {
    throw 'Agent Manager worktree paths are missing. Run via Agent Manager.'
}

$worktree = (Resolve-Path -LiteralPath $env:WORKTREE_PATH).Path
$repo = (Resolve-Path -LiteralPath $env:REPO_PATH).Path
if ($worktree -eq $repo) {
    throw 'Expected a separate worktree, not the primary checkout.'
}

# Check both directories without reading dotenv contents. The example is allowed
# only if it contains synthetic placeholders; inspect it yourself.
foreach ($directory in @($repo, $worktree)) {
    $dotenv = @(Get-ChildItem -LiteralPath $directory -Force -File |
        Where-Object {
            ($_.Name -eq '.env' -or $_.Name -like '.env.*') -and $_.Name -ne '.env.example'
        })
    if ($dotenv.Count -gt 0) {
        throw 'Potentially sensitive dotenv file detected. Stop this session; review and remove sensitive material from the source and new checkout before continuing.'
    }
}

# Reject missing/stale policy files, e.g. when the base branch predates the
# repository privacy profile. Never overwrite policies in an agent worktree.
$promptNames = @('delivery-lead', 'plan', 'code', 'debug', 'review', 'security-review', 'test', 'docs', 'ask')
$policyFiles = @('.kilo/kilo.jsonc', '.kilocodeignore')
foreach ($name in $promptNames) {
    $policyFiles += ".kilo/prompts/$name.md"
}
foreach ($relative in $policyFiles) {
    $source = Join-Path $repo $relative
    $target = Join-Path $worktree $relative
    if (-not (Test-Path -LiteralPath $source -PathType Leaf) -or -not (Test-Path -LiteralPath $target -PathType Leaf)) {
        throw "Missing policy file: $relative. Commit the approved profile to the base branch and verify the worktree."
    }
    if ((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash -ne (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash) {
        throw "Policy mismatch: $relative. Verify the selected base branch before continuing."
    }
}

Write-Host 'Worktree policy files match and no unexpected root dotenv files were detected.'
Write-Host 'This is a diagnostic guard, not a confidentiality boundary. Verify effective providers and permissions before starting an agent.'
