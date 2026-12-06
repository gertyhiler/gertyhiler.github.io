# Repository agent layer

Root `AGENTS.md` owns engineering policy; `docs/agents/project-map.md` routes knowledge. The portfolio uses Project Harness for local tooling, skills and change delivery, and Logistics conventions for source organization.

For publication, follow the [agent delivery workflow](../docs/agents/workflows/change-delivery.md) from self-review and CI through verification of the published revision.

## Zones

- `local/`: ignored machine-local settings; never shell-source or print secrets.
- `tmp/`: ignored disposable exports and raw output.
- `work/`: ignored handoffs, plans, screenshots and unfinished research.
- `reports/`: durable reports only when requested.
- `prompts/`, `scripts/`, `schemas/`: stable automation inputs only when used.
- `skills/`: canonical SkillsX packages.

The README in each local zone is tracked. Working files are ignored by [the agent-layer rules](.gitignore). GitHub Issues in `gertyhiler/gertyhiler.github.io` is the task tracker. When no issue is assigned, the user request is the work contract; do not invent issue IDs or introduce another tracker.

## Skills and precedence

[SkillsX](https://github.com/gertyhiler/skillsx) tracks installed packages in [`skills.registry.json`](skills.registry.json). Codex reads the canonical `skills/` directory directly. Run `npm run skills:verify` to check all tracked package bytes and detect unregistered skills. For source pins, restoration and local adapters, see the [skill port](../docs/agents/skill-port.md).

- Load `feature-sliced-design` + `organize-module-code` for source changes; project naming and taxonomy override the generic baseline.
- `portfolio-ui-styling` applies the accepted design instead of Logistics Figma dimensions, fonts or CMS rules.
- `portfolio-test-policy` overrides broad TDD recipes: test critical behavior, not implementation details.
- `portfolio-browser-review` owns this project's viewports and static-hosting checks.
- `github-matt-workflow` adapts planning skills to direct GitHub Issues when configured. See [tracker](../docs/agents/issue-tracker.md) and [triage](../docs/agents/triage-labels.md).

Small tasks need focused implementation and checks. Use wayfinder/to-spec/to-tickets only when uncertainty or scale justifies them. Upstream examples that commit automatically, spawn reviewers, mandate TDD, or assume a tracker do not override user authorization or these rules. An unavailable tool is a limitation, not permission to invent its result.

## Codex roles

Use the [project Codex roles](../.codex/agents/) when delegation is useful. Assign one role a bounded task and the relevant checkout or diff. `scan_lite` gathers facts, `impl_spark` implements within assigned ownership, `review_mini` reviews a small diff, `review_direction` checks one topic and `deep_advisor` compares options. Four roles are read-only. Self-review is enough for the standard delivery workflow.

For generic `qa-browser-review` or `design-match-review` requests, apply the portfolio adapter and DESIGN.md dimensions instead of the source project canvas. Figma/CMS-related skill paths are optional capabilities only; do not introduce those systems to make a skill runnable.
