# Change delivery

The portfolio adapts [Project Harness](https://github.com/gertyhiler/project-harness/blob/main/base/change-delivery.md) to a small static site.

```mermaid
flowchart LR
  T["Task and branch"] --> R["Self-review the diff"]
  R --> C["PR checks and preview build"]
  C --> M["Merge green PR"]
  M --> P["GitHub Pages publishes main"]
  P --> V["Verify affected live routes"]
```

1. Record the intended change and its verification. Use the GitHub issue when one exists or the owner's request otherwise. Work on a branch targeting `main`. Keep the PR in Draft while work is unfinished.
2. Read the final diff and fix material findings. Run the [quality gates](../engineering/quality-gates.md). For visible changes, check affected pages in EN and RU on the exported site at mobile and desktop widths.
3. When authorized to publish, merge the ready PR after GitHub CI passes on its current candidate. A self-review of the diff is sufficient. Additional review is available when a change warrants it.
4. Merge triggers the [GitHub Pages workflow](../../.github/workflows/pages.yml). Confirm the deploy run for the published commit and open the affected public routes. Close the issue when its criteria are met and closure is authorized.

See the [agent workflow](../agents/workflows/change-delivery.md) for recording evidence.
