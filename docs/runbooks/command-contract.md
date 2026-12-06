# Repository command contract

Version 1.1. Platform is Unix (macOS/Linux), with GNU Make and POSIX shell.
The targets implement the [Project Harness command contract](https://github.com/gertyhiler/project-harness/blob/main/base/makefile.md).

| Command               | Contract and local implementation                                                                                      |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `make help`           | List commands and material side effects. Bare `make` does the same.                                                    |
| `make doctor`         | Check required tools, locked dependencies and hook configuration. Report how to prepare the current checkout.          |
| `make setup`          | Install locked dependencies with npm, then connect Git hooks. Network access may be needed.                            |
| `make worktree-setup` | Prepare an already created linked worktree. Install dependencies locally when needed and connect Git hooks.            |
| `make dev`            | Run the primary development process in the foreground on localhost:3000.                                               |
| `make stop`           | Report that the checkout owns no background services and explain how to stop foreground processes.                     |
| `make fmt`            | Format supported source and documentation files.                                                                       |
| `make check`          | Run formatting, lint, architecture, types and SkillsX checks. Generated route types and caches are disposable.         |
| `make test`           | Run the autonomous Git-hook suite once.                                                                                |
| `make verify`         | Run check, then test, stopping on failure.                                                                             |
| `make build`          | Create the distributable static `out/` artifact.                                                                       |
| `make clean`          | Remove `.next`, `out` and `tsconfig.tsbuildinfo` after checking for tracked files, symlinks and required Git metadata. |

## Checkout preparation

Requirements are GNU Make, Git, Node.js 24+, npm and Python 3. Run `make setup`
on a new clone or after a lockfile change. For a linked checkout created with
`git worktree add`, run `make worktree-setup` inside it. Both commands are
independent. The site needs no copied environment file, local configuration
or service. Each checkout owns its `node_modules`. Worktree setup reuses that
checkout's installation when the lockfile, platform and Node.js major version
match and the expected tools are present. Otherwise it installs in that
checkout. It preserves local files and the main checkout's dependencies.

Setup configures the repository's local Git setting `core.hooksPath=.githooks`.
The setting is shared by linked worktrees. Git resolves the hook directory
relative to each active checkout. Setup detects a different configured hook
path or active default hooks and reports the conflict. `make doctor` checks
the installed tools, lockfile fingerprint and active hook chain without
modifying the checkout.

## Execution rules

Required failures and missing tools return a nonzero status. Targets run
sequentially even with `make -j`. Static checks and tests preserve source
files and may create disposable artifacts. The Pages workflow delegates to
`make verify`, then `make build`. The [release workflow](../workflows/change-delivery.md)
covers publishing the resulting artifact.

`make install` is an alias for setup. `make preview` serves an existing export
on localhost:4317 with Python 3. `make deployment-validate` uses Prettier to
parse and check workflow YAML locally. Use GitHub Actions results for runtime
evidence.

Stop foreground servers before cleaning their artifacts. Clean requires Git
metadata to verify tracked-file protection.
