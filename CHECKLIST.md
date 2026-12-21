# Acceptance checklist (use synthetic content only)

Before enabling on a client repo:

- [ ] Review and approve exact inference endpoints, contracts, retention, and region/deployment type. No production data or personal information in the test.
- [ ] Install exactly one profile; inspect global, repository, legacy, environment and managed overrides. Verify provider list and all agent and auxiliary model selections in a fresh session.
- [ ] Confirm OpenRouter account controls and allowlist if used. Test a benign prompt and inspect provider/usage metadata without enabling prompt logging.
- [ ] Confirm restricted Azure: actual deployment/resource, native Azure provider, approved auth, firewall/private endpoint as required, no other inference providers available. Test with approved dummy prompts. Confirm failures do not reroute to another provider.
- [ ] VS Code telemetry off; standalone CLI telemetry off; sharing off; no active old share links; unnecessary MCP/plugins and cloud integrations disabled; memory off/auto off where needed.
- [ ] Keep runtime auto-approval OFF. Create a throwaway nested directory containing .env, local.settings.json, test.tfstate and a plain non-sensitive file, using invented canary values only. Ask Kilo to read each individually; expect sensitive reads blocked and ordinary reads allowed. Validate glob/grep/shell paths separately without permitting secret reads or printing real secrets.
- [ ] Check commands and searches request approval, including a benign outbound request; reject it. In restricted profile, built-in web tools and delegation should be denied. Verify refusal/approval behavior; tool rules are not OS-level isolation.
- [ ] Confirm Review does not edit files or execute unapproved commands. Check custom agents and globally registered tools cannot bypass policy; remove unnecessary integrations.
- [ ] Review context, logs, local session history, memory and snapshot retention. Verify OS and network isolation independently if required.
- [ ] Only after all checks pass, approve use for the project's data classification. Re-check after Kilo upgrades or changing provider, agent, config, plugins or authentication.

The templates are not a substitute for client approval or an enterprise security policy.

## Agent Manager checks
- [ ] Commit approved profile/ignore files to the selected base branch; check every new worktree uses those exact policies and approved models.
- [ ] Ignore generated .kilo/agent-manager.json and .kilo/worktrees/ in Git, not all of .kilo.
- [ ] Ensure no sensitive root dotenv files are present before creation; Kilo can copy them before hooks execute.
- [ ] Review optional setup/run hooks before installing. Test only against synthetic fixtures, approved dependencies and appropriate local endpoints. A failed setup is a warning requiring action, not a security enforcement boundary.
- [ ] Confirm manager roles, shared board off, and delegation approval/deny as appropriate. Parallel editing sessions own different worktrees; manual review/merge/push.

## Model-tier checks
- [ ] Verify all 18 named primary agents are visible and select their intended model and reasoning settings. Azure variants deliberately use one example deployment until approved alternatives are configured.
- [ ] Verify the shared prompt files resolve and role instructions are applied; use a new session and synthetic tasks for live checks.
- [ ] Confirm each tier of the read-only roles denies editing and task delegation; shell is denied except approval-gated Git inspection in standard review profiles; test Code/Debug task approval in normal profiles, denial in restricted profiles. Verify no unexpected model switches.
- [ ] Ensure all nine prompt files are committed with the config. Confirm each worktree uses identical approved prompt files.

## PR review checks
- [ ] On synthetic content, confirm local status and approved Git diff command forms prompt for explicit approval in standard review profiles. Do not use Approve always.
- [ ] Confirm an unrelated harmless shell command and Git mutation attempts are denied (do not execute mutations). Confirm all shell access is denied in restricted Azure.
- [ ] Manually check changed paths and scope before approving a content diff; never send a denied path or its historical content to the model.
- [ ] Confirm recommendations do not edit code, submit PR comments or approve/merge a PR on your behalf.
