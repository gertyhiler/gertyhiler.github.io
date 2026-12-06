# Delivery

## Production

Use the [change delivery workflow](../../workflows/change-delivery.md) to publish through a PR to `main`. GitHub Pages publishes a successful run for `main` to the public portfolio.

## Non-production

Use the PR's static export at `/preview` to test subpath compatibility. Run `make build` and `make preview` for a local browser check. The PR workflow has no public preview deployment.

## Compatibility

Keep links compatible with root hosting and a base path. For visitor-facing changes, check locale switching and affected pages on mobile and desktop. The [architecture](../../ARCHITECTURE.md) documents the static export boundary.

## Evidence

Record the current PR commit, self-review and green CI. For visible changes, include the routes and browser behavior checked. After an authorized merge, record the Pages run for the published SHA and the affected public URLs you verified.
