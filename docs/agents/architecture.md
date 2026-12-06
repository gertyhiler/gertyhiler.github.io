# Architecture for agents

Read the [architecture](../ARCHITECTURE.md) and relevant layer README before
placing code. Route adapters belong in `app/`. Product layers stay in
`src/pages`, `src/widgets`, `src/features`, `src/entity`, and `src/shared`.
Keep Markdown loading behind the server entrypoint and localized content with
its owning page or entity. For a route or asset change, verify behavior in the
static export at the root and at the preview base path.
