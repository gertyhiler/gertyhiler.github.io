# Logistics workflow port

Source checkout HEAD at inspection: `4bc9ff4`. Reusable packages were copied unchanged from the owner's Logistics checkout, including their references and UI metadata. The [archived provenance records](../third-party/skills-provenance.json) retain the original source paths and hashes, including shared organization skills. The owner authorized publication of the shared organization packages on 2026-09-28. Upstream license notices are retained in `THIRD_PARTY_NOTICES.md` and `docs/third-party/`.

Included: FSD/module organization; architecture and reuse review; planning/spec/ticket/triage flows; GitHub adapter; implementation/debugging/review; design and accessibility guidance; UI/logic prototyping; Next.js and React guidance. Local corrections live in `portfolio-*` adapters.

Adapted contracts: layer READMEs, root agent router, agent zones and precedence, project map, domain/tracker routing, semantic glossary, quality commands and design policy.

The ESLint module-taxonomy implementation is copied from Logistics. The project-boundary rule adds the explicit layer matrix and validates that alternate layers/shared segments cannot creep back in. Steiger configuration preserves the same documented compatibility exceptions, without unrelated Projects-widget exceptions.

Not copied: client content/assets/fonts, Payload models, database/migration/seed/deployment code, runtime environment values, secrets, issue history, task reports, private operational scripts, CMS preview/cache skills and client-specific Figma geometry. README files, not CMS preview, were requested by the owner.

Styling difference: preserve this accepted design using scoped CSS Modules, documented in DESIGN.md. The local styling/browser adapters take precedence over Logistics-specific dimensions in unchanged generic review packages.

## SkillsX registry

The [registry](../../.agents/skills.registry.json) tracks the current 75
packages. Codex uses the canonical tree directly. Existing flat paths remain
valid alongside the categorized additions. The three `portfolio-*` adapters
are registered as project-authored.

The [original source records](../third-party/skills-provenance.json) predate
SkillsX and lack upstream Git commit IDs. Existing copied packages use the
public portfolio Git snapshot at `cf91e4b3abd098b5eb431f67c3481b8a945f57bd`.
The current `review` package comes from the Harness source and declares an
exact dependency on Matt Pocock's `code-review`. The two prior payloads remain
available in the archived snapshot. The other 47 previously installed
packages retain their bytes and paths.

The installed set covers the 40 applicable base skill IDs. The Claude Code
guardrails apply when that runtime is used. The three scenario review packages
for accessibility, design, and SEO are available when a change needs them.
The registry pins added packages to their actual Git revisions. The
`review-compatibility` dependency uses the same main-branch revision as
`check-release` and `deliver-to`. Its package tree matches the named Harness
branch exactly.

Run `make setup` to install the lockfile-pinned CLI, then
`npm run skills:verify` to verify registered packages. For the documentation
contracts, run this analyzer from the repository root:

```sh
python3 .agents/skills/processes/setup-workflows/scripts/audit.py --root .
```

The audit checks exact paths and anchors. The
[issue tracker](issue-tracker.md), [triage mapping](triage-labels.md), and
[domain notes](domain.md) are the project inputs for Matt's setup conventions.

Use `npm exec -- skillsx record <name>` after intentionally editing a project
adapter. For an external update, verify the selected upstream revision and the
dependent packages before accepting the diff.
