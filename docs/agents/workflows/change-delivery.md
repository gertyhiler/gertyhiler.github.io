# Agent workflow for change delivery

Use the [project delivery workflow](../../workflows/change-delivery.md) and the [tracker rules](../issue-tracker.md).

- Before editing, identify the objective, scope and intended checks. Preserve unrelated changes.
- Read the final diff yourself. In the PR, record the task or request, scope, checks, applicable browser evidence and any remaining work. Leave unfinished work in Draft. If the head or base moves, check the current diff and use the CI run for the current candidate.
- A self-reviewed diff and green CI are sufficient for the release workflow. The scope of the user's request governs whether you can mark ready, merge and trigger deployment.
- After an authorized merge, match the GitHub Pages run to the published commit and verify the affected live URLs. Report checks, merge, deployment and runtime evidence separately.
