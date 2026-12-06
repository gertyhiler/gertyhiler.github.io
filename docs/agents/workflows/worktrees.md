# Worktrees

Use a linked Git worktree when the current checkout contains unrelated changes
or when the task calls for isolation. After creating it, run
`make worktree-setup` from its root and use `make doctor` to confirm readiness.
Read the [checkout preparation runbook](../../runbooks/command-contract.md#checkout-preparation)
for required tools and hook setup.

The portfolio has no environment files or machine-local inputs to copy.
Dependencies belong to the target worktree and follow its lockfile. Preserve
any files already present in the worktree. If doctor reports a stale
installation, rerun preparation in the target checkout before verifying or
pushing its commits.
