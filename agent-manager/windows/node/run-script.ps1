# Optional Agent Manager run hook for npm projects.
# Review package.json scripts before using. Install dependencies manually first.
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($env:WORKTREE_PATH)) { throw 'WORKTREE_PATH is missing.' }
Set-Location -LiteralPath $env:WORKTREE_PATH
if (-not (Test-Path -LiteralPath 'package.json' -PathType Leaf)) { throw 'No package.json at checkout root; adapt this script to your project.' }
& npm test
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
