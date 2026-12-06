# Issue tracker

GitHub Issues in `gertyhiler/gertyhiler.github.io` owns tracked work. The
current user request is the task contract when no issue is assigned.
Use `gh issue view <number> --json number,title,body,labels,comments` to read an
issue and `gh issue list --state open` to look for related work. Verify the
target with `gh repo view --json nameWithOwner` before writing.

## Publish or fetch a ticket

Publishing to the tracker means opening a GitHub issue within the user's
authorization. Search first and record the objective, scope, acceptance criteria,
and verification. Use one issue for small work and linked issues when there
are separately actionable parts. Use the GitHub dependency relation for a real
blocker. Store interim drafts under `.agents/work/`.

Apply the [triage labels](triage-labels.md) after reading the live issue. Use
GitHub PRs for delivery. **PRs as a request surface: no.** Merge, publication,
and issue closure follow the [delivery workflow](../workflows/change-delivery.md)
and the user's authorization.

## Wayfinding operations

Store the map and its decisions in a GitHub issue. Link separate tasks as
sub-issues and use GitHub's blocked-by relation for dependencies. The frontier
is the first open, unassigned child with no open blockers in map order. Claim
or close a child only within the task's tracker authorization. For a small
change, use its GitHub issue or the current user request directly.
