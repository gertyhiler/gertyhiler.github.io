# Architecture

The portfolio is a bilingual static Next.js site. Pages are assembled at build time from repository content. GitHub Pages serves the exported files, and article Markdown is read on the build host.

## Boundaries

The root `app/` directory adapts Next.js routes to the page layer. Product code follows `pages → widgets → features → entity → shared`, with the article adapters documented in the [layer architecture](code/architecture.md). Rendering reads locale-specific metadata and Markdown through the server-only article API. The client-safe article catalog contains metadata and types.

The home page owns its own editorial copy. The article entity owns the catalog and Markdown reads. The shared locale library owns language validation and common interface labels. Keep internal links compatible with both root hosting and the CI preview base path. The [project map](agents/project-map.md) links the layer contracts and operational entrypoints.
