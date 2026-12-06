# Git workflow

Use an English Conventional Commit subject, for example
`docs(workflow): describe the Pages release`. The scope is optional. Default
Git merge, revert, and autosquash subjects are supported. When an issue
exists, an optional final paragraph of the form `refs: #123, #456` can link the
work. Use the subject alone for work without an issue.

`make setup` installs the repository hooks in `.githooks/`. The pre-commit
hook formats eligible staged files, commit-msg checks the message, and pre-push
checks the outgoing Git tree. See the [quality gates](../engineering/quality-gates.md)
for the tested rules and troubleshooting.

Stage the authorized work, inspect the staged diff and create the commit within
the task's authorization. Follow the [delivery process](../workflows/change-delivery.md)
for pushing, opening a PR, and merging.
