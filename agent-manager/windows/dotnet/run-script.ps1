# Optional Agent Manager run hook for a .NET repository.
# Run approved dotnet restore manually first. Set the intended solution/project if needed.
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($env:WORKTREE_PATH)) { throw 'WORKTREE_PATH is missing.' }
Set-Location -LiteralPath $env:WORKTREE_PATH
& dotnet test --no-restore
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
