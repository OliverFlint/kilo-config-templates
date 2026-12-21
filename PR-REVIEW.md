# Pull request review — v1.3

## Pick a reviewer

- Standard features and bug fixes: review (Sol medium).
- Large refactors or platform changes: review-expert (Astra high).
- Security-specific changes: security-review (Sol high).
- Security-critical integration or infrastructure: security-review-expert (Astra high).

Use the correct repository privacy profile. Restricted Azure uses one approved deployment by default, regardless of role tier.

## Procedure

1. Check out the PR in a trusted worktree. Verify its actual target branch and local head; obtain/update refs yourself if needed. The reviewer does not fetch.
2. Start a new Review session. Example prompt: "Review the checked-out PR against origin/main, in the locally verified checkout. List changed paths first; inspect only those I approve. Prioritise correctness, security, regressions, maintainability and missing tests. Return file/line references, severity, impact and remediation, then recommend Approve, Comment or Request Changes. Do not modify files or publish anything."
3. In standard profiles, approve the exact local status or name-status diff only when the repo and refs are appropriate. Inspect the changed files first; approve only specific non-sensitive path diffs. Use the actual verified base/head, not necessarily origin/main and HEAD.
4. Review the resulting findings and submit your own PR review. Escalate to the expert or security role for higher-risk changes.

Example commands (local refs must already exist):

```bash
git --no-pager --no-optional-locks status --short --branch
git --no-pager --no-optional-locks diff --no-ext-diff --no-textconv --name-status origin/main...HEAD
git --no-pager --no-optional-locks diff --no-ext-diff --no-textconv origin/main...HEAD -- src/Example.ts
```

Three-dot comparison uses the merge base, as commonly needed for a PR. Confirm that it matches the hosting platform's intended comparison. Uncommitted changes are not part of that comparison.

## Permission model

Kilo matches shell patterns in order. The four review roles use a deny-all fallback with ASK exceptions for the exact status command and the specified diff command prefix. No commands are auto-approved. Modifying Git commands, shell editing, and task delegation are denied by default. The diff wildcard is not an argument-security sandbox: review every command, including options and paths. Do not approve extra flags like --output, --ext-diff, --textconv, --no-index or command chains. Do not save an always-allow rule. Git diff can expose denied files and deleted secrets from history; a normal file read denial does not constrain shell output.

Restricted Azure retains all-shell denial. Supply a client-approved, sanitised diff instead. For any profile, do not use this workflow on untrusted Git configuration or repositories with unapproved sensitive data or tool integrations. Keep OS/network boundaries independently enforced where required.

## Validation

The template validator checks the rule order, expected approval/deny entries, matching tier permissions and provider restrictions offline. Kilo runtime permission matching still requires synthetic live acceptance testing.

References:
- https://kilo.ai/docs/customize/agent-permissions
- https://git-scm.com/docs/git-diff
