# Quality gates

Run `make setup` in a checkout to install the locked dependencies and connect the tracked hooks under `.githooks/`. Use `make doctor` to diagnose tools, dependencies and hook setup.

| Entry point                 | Evidence                                                          |
| --------------------------- | ----------------------------------------------------------------- |
| `npm run format:check`      | Authored application, content, docs and tool formatting           |
| `npm run lint`              | Next/TypeScript/a11y lint, module taxonomy and project boundaries |
| `npm run test:architecture` | Steiger FSD checks with documented local exceptions               |
| `npm run typecheck`         | Generated route types and strict TypeScript                       |
| `npm run skills:verify`     | SkillsX registry coverage and installed file integrity            |
| `make check`                | All checks above                                                  |
| `make test`                 | Autonomous Git gate fixtures                                      |
| `make verify`               | Project checks followed by tests                                  |
| `make build`                | Static export, including build-time server-only content reads     |

## Local Git hooks

- **Pre-commit** formats tracked Markdown, configuration and supported source staged for commit. It reads the staged blobs and preserves working copies that contain unstaged changes. SkillsX-managed skill contents are outside the formatting scope.
- **Commit message** applies the [Git convention](../agents/git.md), including validation of the final issue footer when one is supplied.
- **Pre-push** compares branch updates with the destination's published history and checks the named files from the actual outgoing commit. The hook validates the prepared dependencies against the candidate lockfile before checking formatting, lint, applicable types and the linked test suite. It preserves existing worktree edits and reads missing published objects without advancing local remote-tracking refs. An empty receiving repository checks the candidate tree. Branch deletion and tag updates follow Git's normal behavior.

The hook scripts live in `scripts/checks/`. To run the same checker on a selected candidate and explicit paths, pass repository-relative names separated by NUL.

```sh
printf '%s\0' README.md docs/TESTING.md | scripts/checks/check-outgoing HEAD
```

A Markdown-only change skips typecheck and tests. Source files under `app/` and `src/` and changes to package, TypeScript or Next.js configuration trigger typecheck. A change to a hook, a script in `scripts/checks/`, the checkout setup script, or the Makefile runs the [linked test suite](../TESTING.md). Failed checks and missing required inputs block push. Run `make setup` to re-prepare dependencies for the candidate.

## CI and browser checks

GitHub Actions runs `make verify` and then `make build`. Pull requests export under `/preview` and leave deployment to the workflow for `main`. Review visible changes in both languages on mobile and desktop widths using the exported routes. Verify relevant navigation, keyboard behavior, overflow, console errors and asset loading. Record the local result, CI and live deployment separately in the [delivery workflow](../workflows/change-delivery.md).
