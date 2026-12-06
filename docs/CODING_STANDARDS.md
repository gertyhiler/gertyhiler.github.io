# Coding standards

## Ownership and names

Place page composition in the owning page slice and independently meaningful regions in widgets. Keep behavior and editorial data in their narrowest owner. Import another slice through its public entrypoint and use the role suffixes in the [module taxonomy](code/module-taxonomy.md). For example, a page-owned editorial record belongs in `model/data/*.data.ts`.

Keep filesystem reads behind server-only entrypoints. Export client-safe types and metadata from the client-safe entrypoint. Add interface translations in both EN and RU and preserve the current document when switching locale.

## Styling and checks

Scope component rules with CSS Modules. Shared styles own the tokens, reset and typography. Use [DESIGN.md](../DESIGN.md) for the accepted visual contract. Run `make check` for formatting, lint, boundaries, types and skill integrity. See [Testing](TESTING.md) for the autonomous test scope and browser scenarios.
