# Consultancy Openai Only

Use only where each enabled provider and authentication method are approved by the client.
OpenRouter and Kilo Gateway are excluded. Verify OpenAI approval and retention policy; personal OAuth is not ZDR.

Copy .kilo/kilo.jsonc and .kilocodeignore into the repository; see the root README and checklist.

Agent Manager: see AGENT-MANAGER.md in the pack. Merge agent-manager/gitignore.agent-manager into .gitignore, review the optional setup guard before using it, and start worktrees only from a branch that contains this profile.

Version 1.2: 18 model-tiered primary agents with shared prompts in .kilo/prompts/. Copy the whole .kilo directory (including prompt files); see AGENT-SELECTION.md. Review the allowed model/provider selections in a new session.

Version 1.3: reviewers can request approval for narrowly scoped local Git diff inspection. See PR-REVIEW.md.
