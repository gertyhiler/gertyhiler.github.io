# Logistics workflow port

Source checkout HEAD at inspection: `4bc9ff4`. Reusable packages were copied unchanged from the owner's Logistics checkout, including their references and UI metadata. The [archived provenance records](../third-party/skills-provenance.json) retain the original source paths and hashes, including shared organization skills. The owner authorized publication of the shared organization packages on 2026-09-28. Upstream license notices are retained in `THIRD_PARTY_NOTICES.md` and `docs/third-party/`.

Included: FSD/module organization; architecture and reuse review; planning/spec/ticket/triage flows; GitHub adapter; implementation/debugging/review; design and accessibility guidance; UI/logic prototyping; Next.js and React guidance. Local corrections live in `portfolio-*` adapters.

Adapted contracts: layer READMEs, root agent router, agent zones and precedence, project map, domain/tracker routing, semantic glossary, quality commands and design policy.

The ESLint module-taxonomy implementation is copied from Logistics. The project-boundary rule adds the explicit layer matrix and validates that alternate layers/shared segments cannot creep back in. Steiger configuration preserves the same documented compatibility exceptions, without unrelated Projects-widget exceptions.

Not copied: client content/assets/fonts, Payload models, database/migration/seed/deployment code, runtime environment values, secrets, issue history, task reports, private operational scripts, CMS preview/cache skills and client-specific Figma geometry. README files, not CMS preview, were requested by the owner.

Styling difference: preserve this accepted design using scoped CSS Modules, documented in DESIGN.md. The local styling/browser adapters take precedence over Logistics-specific dimensions in unchanged generic review packages.

## SkillsX registry

The [registry](../../.agents/skills.registry.json) is the operational record for the installed set. The legacy source records predate SkillsX and lack Git commit IDs. The 46 copied packages use the public portfolio Git snapshot at `cf91e4b3abd098b5eb431f67c3481b8a945f57bd` as their reproducible source. The archived provenance links each package to its upstream. The three `portfolio-*` adapters are registered as project-authored.

Run `make setup` to install the lockfile-pinned CLI, then `npm run skills:verify` to check the registry against the tracked files. This check also runs in `make check`. Use `npm exec -- skillsx record <name>` after intentionally editing a project adapter. To switch a copied package to a newer upstream version, select and review an exact upstream revision before changing the registry and payload. Git preserves managed skill bytes across checkouts.
