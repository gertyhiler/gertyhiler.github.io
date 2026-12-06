## Start with how the repository already works

When I bring a coding agent into a project, I first look at how the team runs the application, checks changes, and ships them. I collected an audit checklist, templates, and an adoption sequence in [Project Harness](https://github.com/gertyhiler/project-harness). The audit shows which conventions already work and where the agent needs more context.

## Give the agent an entry point

The root `AGENTS.md` explains the project's boundaries and points to its documentation, commands, and working rules. The `.agents/` directory holds agent instructions, skills, and scripts. Stack commands, environments, and decisions live with the project. Reusable procedures can live in skills, with their sources and versions recorded using [SkillsX](https://github.com/gertyhiler/skillsx).

I document worktree setup alongside the code. A fresh checkout should tell you how to install dependencies and what local configuration is needed to repeat the checks. In this portfolio, `make worktree-setup` installs from the checkout’s own lockfile, and `make doctor` diagnoses its readiness.

## Give people and agents the same commands

In [this portfolio's repository](https://github.com/gertyhiler/gertyhiler.github.io), `make help` lists the available commands. `make check` runs static checks, `make verify` adds tests, and `make build` produces the static site separately. The command contract describes what each command does. The implementation follows the project's stack.

Put rules that can be checked into tooling. For example, the portfolio's pull request workflow runs checks and builds for a subpath to catch broken links under a deployment base path. A browser review answers a different question about whether the page is readable and its navigation works.

## From a change to a release

```text
Repository audit → rules and commands → implementation
                 → checks → review → release decision
```

Before implementation, I describe the intended behavior and how to verify it. Afterwards, I record what passed, what remains open, and whether the change reached the live environment. On this portfolio, I review the final diff myself and use the green pull request checks before merging. GitHub Pages publishes the result, then I check the affected public pages. Start with the [audit checklist](https://github.com/gertyhiler/project-harness/blob/main/audit.md) and adopt the parts your repository needs.
