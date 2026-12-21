# Agent selection guide

Select the repository privacy profile first, then choose a role and tier in Kilo or Agent Manager (Ctrl+Shift+M; /agents). Model selection is a default, not an immutable lock. Confirm the active model before sending sensitive context.

| Agent ID | Personal / OpenRouter-approved | OpenAI-only | Restricted Azure | Role |
|---|---|---|---|---|
| `delivery-lead` | Sol / high | Sol / high | Approved Azure* | Delivery planning, task ownership and integration order |
| `delivery-lead-expert` | Astra / high | Astra / high | Approved Azure* | Delivery planning, task ownership and integration order |
| `plan` | Sol / medium | Sol / medium | Approved Azure* | Solution architecture and implementation planning |
| `plan-expert` | Astra / high | Astra / high | Approved Azure* | Solution architecture and implementation planning |
| `code` | DeepSeek Flash / default | Sol / low | Approved Azure* | Software implementation and refactoring |
| `code-advanced` | Sol / medium | Sol / medium | Approved Azure* | Software implementation and refactoring |
| `code-expert` | Astra / high | Astra / high | Approved Azure* | Software implementation and refactoring |
| `debug` | Sol / high | Sol / high | Approved Azure* | Root cause analysis and targeted fixes |
| `debug-expert` | Astra / high | Astra / high | Approved Azure* | Root cause analysis and targeted fixes |
| `review` | Sol / medium | Sol / medium | Approved Azure* | Independent, read-only code review |
| `review-expert` | Astra / high | Astra / high | Approved Azure* | Independent, read-only code review |
| `security-review` | Sol / high | Sol / high | Approved Azure* | Read-only security and privacy review |
| `security-review-expert` | Astra / high | Astra / high | Approved Azure* | Read-only security and privacy review |
| `test` | DeepSeek Flash / default | Sol / low | Approved Azure* | Focused unit and integration tests |
| `test-advanced` | Sol / medium | Sol / medium | Approved Azure* | Focused unit and integration tests |
| `docs` | DeepSeek Flash / default | Sol / low | Approved Azure* | Developer documentation, ADRs and handovers |
| `ask` | DeepSeek Flash / default | Sol / low | Approved Azure* | Read-only technical assistance and codebase exploration |
| `ask-advanced` | Sol / medium | Sol / medium | Approved Azure* | Read-only technical assistance and codebase exploration |

* Azure profile intentionally uses one illustrative deployment for all tiers, without hardcoded reasoning variants. Approve and configure additional Azure deployment IDs or variants separately if needed. No local LLM or automatic cross-provider fallback is included.

## Typical workflow

1. `delivery-lead` for PBI breakdown; use expert for difficult cross-system work.
2. `plan` for most features; `plan-expert` for architectural choices, private networking and difficult integrations.
3. `code` for scoped work; `code-advanced` for complex implementations; `code-expert` for difficult cross-service or structural changes.
4. `debug` or `debug-expert` for root-cause analysis; `test` or `test-advanced` for coverage.
5. `review` / `review-expert` and `security-review` / `security-review-expert` for independent, read-only findings.
6. `docs` for handover. `ask` / `ask-advanced` for questions without edits.

## How prompts and permissions work

Each role has one Markdown prompt file under .kilo/prompts/. Its model-tier variants reference the same file and carry the same explicit per-role tool permissions. Kilo documents {file:./path} resolution relative to the config file; use a fresh session and verify the prompt actually loads in your installed version. The pack overrides the four built-in role prompts explicitly rather than relying on custom modes inheriting built-in behavior. Project instructions still apply.

Read-only roles deny edit and delegation. Review and Security Review can request approved Git inspection in standard profiles; their other shell commands are denied. In restricted Azure, shell remains denied. See [PR-REVIEW.md](PR-REVIEW.md). Test and Docs scopes are advisory rather than complete filesystem write restrictions. Code and Debug may request task approval in normal profiles only. All restricted agent variants deny delegation and web tools. Tool rules do not constrain plugin lifecycle, shell file reads or external processes; use approved isolated environments and OS/network controls. Never use automatic model fallback to bypass privacy policy.

Reference: https://blog.kilo.ai/p/match-skills-to-models-with-custom
Reference: https://kilo.ai/docs/customize/custom-modes
Reference: https://kilo.ai/docs/customize/agent-permissions
