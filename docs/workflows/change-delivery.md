# Change delivery

This is the portfolio's implementation of the [Project Harness delivery workflow](https://github.com/gertyhiler/project-harness/blob/main/base/change-delivery.md).

```mermaid
flowchart LR
  T["Task and branch"] --> D["Draft PR to main"]
  D --> R["Code review"]
  R --> C["Candidate checks and applicable acceptance"]
  C --> A["Portfolio owner approves candidate"]
  A --> M["Mark ready and merge"]
  M --> P["GitHub Pages deploys main"]
  P --> V["Verify the live revision"]
```

1. Record the task and acceptance criteria. Use the GitHub issue when one exists and the owner's request otherwise. Make the change on a branch targeting `main`.
2. When publication is authorized, open a Draft PR. Identify the head SHA, target SHA, validation already run, and what remains before the owner can approve it.
3. Review the diff on the candidate, resolve findings, and confirm the current integration with `main`. The [quality gates](../engineering/quality-gates.md) define the commands and evidence. The PR runs the checks and a static export at `/preview`. For visible changes, review the export in EN and RU at mobile and desktop widths. The owner decides whether the result meets the acceptance criteria.
4. The portfolio owner explicitly approves release of the identified candidate. A change to the source or target requires checking the resulting tree again. If the approved candidate changes, return the PR to Draft, refresh affected evidence, and obtain approval for the new candidate before marking it ready.
5. Merge within the authorization granted for the PR. Merging into `main` triggers [GitHub Pages](../../.github/workflows/pages.yml). Verify the run for the actual published SHA and open the affected public routes. Record merge, deployment and live verification as separate results, then close the issue if its criteria are met and closure is authorized.

The [agent workflow](../agents/workflows/change-delivery.md) specifies how to collect and record evidence.
