# Restricted client — Azure OpenAI / Foundry

Only the native Azure provider is enabled. All listed primary and auxiliary inference paths target an example Azure GPT-5.5 deployment. This model is illustrative; choose a client-approved model actually available in your region.

Merge the provider definition from global/azure-provider.example.jsonc into a trusted client-specific global configuration; fill in the actual deployment ID, verify model limits and configure the credentials via client-approved secret management. Do not place credentials or environment-variable references in the repository config. Use a separate client user/VM and no global OpenRouter or personal OpenAI credentials if possible.

Disable MCP and plugins, memory capture, cloud agents, session sharing and optional network integrations. Enforce approved egress destinations, private endpoint routing if required, and audit client policy and provider retention settings. The profile is not a residency guarantee or a hard security boundary. Do not send real data until the client approves and tests the effective setup.

If an approved Azure deployment is unavailable, do not use an AI agent for restricted data. Do not switch back to public inference.

Agent Manager: see AGENT-MANAGER.md in the pack. Merge agent-manager/gitignore.agent-manager into .gitignore, review the optional setup guard before using it, and start worktrees only from a branch that contains this profile.

Version 1.2: 18 model-tiered primary agents with shared prompts in .kilo/prompts/. Copy the whole .kilo directory (including prompt files); see AGENT-SELECTION.md. All tiers use the same Azure example deployment until the client approves separate deployments.

Version 1.3: reviewers retain shell denial; use a client-approved sanitised diff. See PR-REVIEW.md.
