# Kilo Code configuration templates

Version 1.3 | December 2026 | Windows / VS Code / Kilo CLI

A copy-and-configure kit for Oliver's Dynamics 365, Dataverse, Power Platform, Azure, .NET and TypeScript development workflow.

## Pick a profile

| Profile | Plan | Code / Ask | Debug / Review | Permitted inference providers |
|---|---|---|---|---|
| personal-open-source | Sol / Astra | DeepSeek V4.1 Flash | Sol | OpenAI, OpenRouter |
| consultancy-openai-only | Sol / Astra | Sol | Sol | OpenAI (only if approved) |
| consultancy-openrouter-approved | Sol / Astra | DeepSeek V4.1 Flash | Sol | OpenAI, OpenRouter (both approved) |
| restricted-client-azure | Approved Azure deployment | Same | Same | Native Azure provider only |

Astra = GPT-6.3 Astra; Sol = GPT-6.2 Sol. Availability depends on authentication, deployment and catalogue. The Azure template is illustrative and not immediately configured: it uses a GPT-5.5 example, not an assertion that any specific model is available in your preferred Azure region. No local inference is included.

## Install

1. Unzip into a separate folder. Inspect the contents; no installer or code executes automatically.
2. Optional: back up your existing global Kilo config and merge the fields in `global/kilo.jsonc`. On Windows the default is `%USERPROFILE%\.config\kilo\kilo.jsonc`; Linux/macOS uses `~/.config/kilo/kilo.jsonc`. Keep authentication in trusted settings. The global template intentionally avoids a global provider allowlist; repository profiles provide one. It still disables Kilo Gateway.
3. Open your repository folder in VS Code. From exactly ONE chosen profile folder, copy the entire `.kilo` directory and the `.kilocodeignore` file into the repository root. Preserve dot-prefixed filenames. If files already exist, back them up and manually reconcile the configuration. Do not blindly overwrite or combine profiles.
4. Connect the permitted providers in Kilo settings using the approved authentication method. Use separate API credentials/workspaces for clients. The OpenAI profile is compatible with supported direct OAuth or API credentials, but the two have different retention and billing policies. Do not use personal OAuth for client content unless explicitly approved.
5. Open a fresh session. Review Settings > Providers, Models and Auto Approve and run the checklist before giving Kilo source or data. Manual model selection, existing sessions, global settings, custom agents, environment overrides, and managed settings can affect effective behavior.
6. Commit the reviewed repository config, prompt files and ignore file if permitted by the client. Never commit credentials.

Example PowerShell copy, **for a repository with no existing Kilo files**:

```powershell
$profile = 'C:\path\to\kilo-config-templates\templates\consultancy-openai-only'
Set-Location 'C:\path\to\your-repo'
if ((Test-Path '.kilo') -or (Test-Path '.kilocodeignore') -or (Test-Path 'kilo.jsonc') -or (Test-Path 'kilo.json')) {
    throw 'Existing configuration found; reconcile manually.'
}
Copy-Item -LiteralPath "$profile\.kilo" -Destination . -Recurse
Copy-Item -LiteralPath "$profile\.kilocodeignore" -Destination .
```

Inspect legacy `opencode.json(c)`, `.kilocode` and other inherited configuration too. Kilo may merge them. The last matching permission rule wins; keep broad rules first, specific denies afterwards. Check effective values, not merely the template.

## Agent Manager

All repository profiles now include 18 selectable model-tiered agents and nine reusable Markdown role prompts. See [AGENT-SELECTION.md](AGENT-SELECTION.md) for exact model/variant selections, role descriptions and escalation guidance. See [AGENT-MANAGER.md](AGENT-MANAGER.md) for the worktree workflow, UI settings, Git exclusions and optional Windows hooks. No generated Agent Manager state file is included. **Kilo can automatically copy root dotenv files into new worktrees before setup; remove sensitive files from the source checkout before creating worktrees.**

## Model strategy

Each profile contains a selectable Review agent for an independent, read-only review. Review agents cannot edit, delegate or use built-in web tools. In standard profiles, they can request approval for narrowly scoped local Git inspection; the restricted Azure profile retains shell denial. See [PR-REVIEW.md](PR-REVIEW.md). It asks for a prioritised findings list. Other tools or global integrations may still exist; disable unneeded integrations. Code remains the default agent. The global baseline remains a simple default for unconfigured repositories; the repository templates supply the full catalogue. Copy the complete .kilo directory, including .kilo/prompts/. All tiers of a role share prompts and permissions. Plan, Ask and Delivery Lead deny writes and shell execution. Review and Security Review deny writes and all shell commands except approval-gated Git inspection in standard profiles. Azure tiers intentionally use the same approved example model and omit reasoning variants until configured. The personal profile uses Flash for lightweight tasks. The consultancy profiles use Sol for auxiliary tasks so opening a Sol session does not implicitly send auxiliary context to OpenRouter; subagents/compaction generally inherit the active model unless configured otherwise. All Azure profile model paths (including memory, title, compaction and subagents) point to Azure, and delegation is denied.

## Privacy controls

- OpenRouter: sign in at https://openrouter.ai/settings/privacy; enforce ZDR only (not Safety Retention), exclude provisional providers, disable input/output logging, data discount/sharing and unneeded broadcast destinations. Review provider policies. The sample allowlist (DeepInfra, Fireworks, Baseten) is illustrative, not a client approval or regional residency guarantee. Requests can fail when no eligible provider is available; don't loosen policy silently.
- OpenAI: for personal OAuth, disable model improvement via ChatGPT Data Controls if desired. No-training and ZDR are different; standard API abuse monitoring may retain data and API ZDR requires approval. Verify client-specific terms.
- Native Azure: see the Azure setup below. Region/deployment type, network routing, identity, data handling and client approval are separate from provider selection.
- VS Code user settings (not in the repo Kilo config): set `"telemetry.telemetryLevel": "off"`. Global `experimental.openTelemetry: false` applies to standalone CLI; optionally set `KILO_TELEMETRY_LEVEL=off` before launch. Restart standalone processes. These options do not turn off necessary inference requests.
- Set Share mode to Disabled; review existing shared sessions. Turn off memory auto capture using `/memory auto off`; use `/memory off` as appropriate. Disable unnecessary MCP servers, plugins, remote agent sessions, code indexing and observability. Memory/session/log files may remain on disk.
- Keep sensitive files and credentials out of agent workspaces. The global/read permissions and ignore file are overlapping safeguards, not an OS boundary. Bash and grep require approval; reject any attempt to read denied files, print secrets or transfer data. Disable runtime auto-approval. Build/test output may contain secrets. Never give an agent production access; use synthetic data.
- Windows Kilo sandbox is not supported in the documented version. For restricted work use a client-approved isolated VM/user and externally enforced network controls. Do not assume a deny rule prevents every read or exfiltration path.
- Repository config can be edited or overridden. An allowlist does not guarantee data residency, remove old sessions, or enforce a legal policy. In regulated projects enforce policy independently of the repository.

## Restricted Azure profile setup

The repository config contains no auth material and references `azure/gpt-5.5` as an example. Confirm the actual Azure model/deployment with the client. Update ALL model references if changing the model key; check the Azure deployment's actual limits, supported tool calls and reasoning settings.

Merge only the provider block in `global/azure-provider.example.jsonc` into the trusted client-specific global config (or an approved managed config). Change the deployment ID placeholder and model metadata/limits to match your deployment. The sample context/output caps are conservative examples. Set both environment variables through approved secret-management processes before the IDE starts. Alternatively configure credentials using approved Kilo provider settings. Do not broaden network or enable key-based auth if prohibited; seek a client-approved alternative if the authentication method is incompatible.

Kilo does not resolve `{env:...}` and `{file:...}` in repository provider options. Keep secret references in trusted global or managed configuration. Do not put a real key in a repo. Never print key values to the terminal or agent. Ensure that the resource is client-owned/approved, controls are in place, and the selected model is available before using the profile.

If no approved service exists, do not process restricted content with Kilo. This pack does not configure a private endpoint, establish identity controls, or verify data residency.

## Validation

Run `python tools/validate_templates.py` from the extracted directory (standard library only). This checks JSON, model routing, all 18 agents, shared prompt references, identical permissions between tiers, worktree hook files and basic policy invariants; it does not execute Kilo or verify its runtime config/schema, credentials, model catalog or provider settings. Use CHECKLIST.md with dummy data for live acceptance.

## References

- https://kilo.ai/docs/automate/agent-manager
- https://kilo.ai/docs/automate/agent-manager-workflows

- https://kilo.ai/docs/getting-started/settings
- https://kilo.ai/docs/customize/agent-permissions
- https://kilo.ai/docs/customize/context/kilocodeignore
- https://kilo.ai/docs/getting-started/settings/product-telemetry
- https://kilo.ai/docs/getting-started/settings/sandboxing
- https://kilo.ai/docs/code-with-ai/agents/custom-models
- https://kilo.ai/docs/code-with-ai/agents/model-selection
- https://openrouter.ai/blog/run-deepseek-us-eu-servers/
- https://learn.openrouter.ai/courses/guardrails/control-model-access
- https://developers.openai.com/api/docs/guides/your-data

- https://kilo.ai/docs/customize/custom-modes
- https://blog.kilo.ai/p/match-skills-to-models-with-custom
