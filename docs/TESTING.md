# Testing

## Test scope

`make test` runs the autonomous Git-gate fixtures. The fixtures use temporary repositories and exercise observable behavior at the Git entrypoints. Keep test-only state outside the source checkout and preserve the developer's Git index, local configuration and remotes.

## Relating a change to tests

Changes to `scripts/checks/`, `.githooks/`, `scripts/setup-checkout.mjs` or the Makefile select the Git-gate suite on push. Add a targeted regression case when a gate changes behavior. For an application change, run the applicable static gates and verify the affected exported routes. There is currently no application unit suite or per-route test runner.

`make verify` runs static checks and the autonomous suite. `make build` separately generates the static export. For visible changes, use the portfolio browser review on the export at mobile and desktop widths. Check locale transitions, internal links, keyboard focus, page overflow and console errors as applicable. Record which locale, route and viewport were checked.
