# Agent workflow for change delivery

Use the [project delivery workflow](../../workflows/change-delivery.md) for publishable changes and the [tracker rules](../issue-tracker.md) for task references.

- Before editing, record the objective, intended behavior, acceptance checks and target base. Preserve unrelated changes.
- In the Draft PR, identify the task, candidate and target SHAs, the reason for Draft, and results grouped by local checks, CI, code review and applicable browser acceptance. State what remains pending. If a required check also fails on the base, record both runs and the remaining evidence needed for release.
- Review the actual candidate diff. Record findings and dispositions against its SHA. Before presenting the candidate for release, identify the current target SHA and intended merge method. If either ref moves, re-evaluate the resulting tree and rerun the affected checks and review.
- Record the owner's explicit release decision in the PR or authorized task conversation with the SHA it covers. Keep the PR in Draft while the decision is pending. After a change to an approved candidate, return it to Draft and record the renewed decision before marking it ready.
- After an authorized merge, match the Pages run to the published SHA. Check the affected live URLs and report separately what passed locally, what CI ran, what deployed and what was observed in a browser or HTTP check. Record unavailable evidence as pending.

For a documentation-only change, `make check` covers the available static gate. GitHub Pages still builds the PR candidate at its preview base path. Browser review applies when the generated site or navigation changes.
