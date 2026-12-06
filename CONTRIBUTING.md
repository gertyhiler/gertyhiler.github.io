# Contributing

From the repository root, use `make setup` to install the dependencies pinned by
the lockfile and configure the repository hooks. Start Next.js with `make dev`,
then open `http://localhost:3000`. For a static preview, run `make build` and
`make preview`. Stop either foreground server with Ctrl-C.

Read the [architecture](docs/ARCHITECTURE.md), [coding standards](docs/CODING_STANDARDS.md),
and [test policy](docs/TESTING.md) for the area you change. The [project map](docs/agents/project-map.md)
points to the source, content, design, and delivery docs.

Put your change in a branch. Run `make verify` and `make build` for the
candidate, review its diff, and open a PR. GitHub Actions verifies the PR
under the preview base path. Follow the [delivery workflow](docs/workflows/change-delivery.md)
for merging and verifying the Pages deployment.
