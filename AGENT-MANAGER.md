# Agent Manager — repository configuration and workflow

Agent Manager is already part of Kilo's VS Code extension. It uses the same provider, credential, model and agent configuration as the sidebar. There is no separate inference configuration required.

## Configure the project in Agent Manager

1. Open the main Git checkout in a trusted VS Code window and press Ctrl+Shift+M.
2. Open the project's settings > Agent Manager. Set Default Base Branch to Auto-detect or explicitly choose your team's integration branch (main, develop, etc.).
3. For personal projects, automatic branch naming is convenient; for client projects, prefer explicit, non-sensitive branch names. The automatic naming and prefix controls are application-wide, not project policy.
4. Disable automatic PR-fix pushes and retain manual commit/push/merge approval, where the extension exposes these options. GitHub PR integration requires gh authentication; do not connect it for clients without approval.
5. Merge the entries from agent-manager/gitignore.agent-manager into the existing .gitignore. Commit the chosen .kilo/kilo.jsonc, .kilo/prompts/ and .kilocodeignore to the approved base branch before generating worktrees.
6. Verify the active model and allowed providers in each NEW session. A worktree is a separate checkout and branch, not a separate credential store, sandbox, or data security boundary.

Do not commit or prepopulate .kilo/agent-manager.json: Kilo uses it for generated UI/session/worktree state. Do not commit the .kilo/worktrees directory. Keep configuration and approved scripts tracked; don't ignore the entire .kilo directory.

## Specialist roles and model tiers

All four profiles now include 18 user-selectable primary agents. [AGENT-SELECTION.md](AGENT-SELECTION.md) contains the complete catalogue with provider/model and reasoning variant per profile. The same role prompt and permissions are reused across its tiers.

Use Delivery Lead and Plan first, then parallelise independent Code scopes with the appropriate tier. Use Test, Review, Security Review and Docs when the changes are ready. Read-only roles deny edits; Review and Security Review may request approved local Git inspection in standard profiles (see [PR-REVIEW.md](PR-REVIEW.md)). Other shell commands are denied. Test and Docs have scope instructions, not file-level write confinement. Child task delegation requires approval for Code/Debug in normal profiles and is denied throughout the restricted profile. The shared-agent board is off in all profiles.

## Recommended worktree workflow

- Lead: draft a task split and ownership map in a Local session. Review the plan.
- Create a separate managed worktree for each independent implementation scope (Ctrl+N); use explicit branch names, e.g. feature/metadata-entities and feature/metadata-schema-view. Avoid multiple writing agents on the same checkout.
- Work in parallel only where changes do not depend on each other. Keep common contracts/schema changes as their own earlier task. For testing, documentation or review that depends on unmerged changes, use the relevant checkout or a branch built from the change.
- Run checks in the worktree, inspect the diff, then use Review and Security Review on the exact changes. Keep those sessions read-only; test/build commands can create outputs and should not be run concurrently on a checkout if they conflict.
- Integrate in dependency order. Resolve conflicts, repeat validation, and push/merge only after approval. Closing a managed worktree can remove its branch and checkout; preserve approved changes first.

Task subagents share their parent's directory; they are not separate worktrees. Separate top-level sessions do not automatically share a Swarm board. Communicate integration dependencies explicitly through approved local handoff notes or task descriptions.

## Optional Windows hooks

In agent-manager/windows, a setup-script.ps1 guard and two example run scripts are provided separately. They are not installed by default because Agent Manager automatically executes a setup hook on worktree creation. Read each script and commit it to the applicable base branch only if approved.

- Copy setup-script.ps1 to .kilo/setup-script.ps1 if desired. It checks that the chosen profile files and shared prompt files match the main checkout and detects unexpected root-level dotenv files in both checkouts. It does not install dependencies, read secret contents, modify files, or contact the network.
- Copy ONE of node/run-script.ps1 or dotnet/run-script.ps1 to .kilo/run-script.ps1. Ctrl+E runs the selected worktree's test command (npm test or dotnet test --no-restore). Adapt to your solution/package; review the repository test scripts and restore dependencies manually. A test command can execute project code or access the network, so use only approved project code and test endpoints. Do not use the example to deploy.
- For Vite or ASP.NET development servers, customise the run hook to use an isolated port and safe development settings for each worktree; avoid shared local databases, credentials or endpoints.

## Critical privacy warning: dotenv auto-copy

Kilo currently auto-copies root .env and .env.* files from the main checkout to new worktrees **before** the setup hook runs. Ignore files and read-deny permissions do not stop this copying. Use only synthetic configuration in the main checkout, move sensitive files outside the agent-accessible filesystem, and inspect the new checkout. The guard merely reports unexpected files after creation; a failed setup leaves the checkout available and cannot be assumed to stop subsequent agent use. Stop and remediate manually. Do not automatically delete or copy secret files.

For restricted projects, use a separately approved client environment, enforce egress and credentials externally, and never open multiple client repositories with incompatible data policies in one shared extension runtime. If worktree isolation cannot meet client requirements, avoid Agent Manager for that content.

## References

- https://kilo.ai/docs/automate/agent-manager
- https://kilo.ai/docs/automate/agent-manager-workflows
- https://kilo.ai/docs/automate/agent-manager-projects
- https://kilo.ai/docs/customize/custom-subagents
- https://kilo.ai/docs/code-with-ai/agents/orchestrator-mode
