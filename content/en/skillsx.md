I installed one review skill and got three entries in the registry. Where did the other two come from? Can I update one of them independently? What will a teammate get when they open the repository a month from now?

I built [SkillsX](https://github.com/gertyhiler/skillsx), a CLI and library for managing agent skills, to answer questions like these. I ran the following example in a disposable repository with version 0.2.2.

## What comes with a skill

In this example, `review` examines a change and uses `report` to present findings. In turn, `report` relies on `evidence` for instructions on documenting reproduction steps.

```text
review
  └─ report
       └─ evidence
```

Mentioning `report` in the instructions helps a reader, but leaves the installer unaware of the dependency. So alongside `skills/review/SKILL.md` I added a manifest at `skills/review/agents/skillsx.json`.

```json
{
  "version": 1,
  "dependencies": [{ "path": "skills/report" }]
}
```

The manifest in `report` points to `skills/evidence` in the same way. A path alone tells SkillsX to take the dependency from the same Git repository and commit as the declaring skill. Paths start at the repository root.

I can now request just the top-level skill from an empty project. For this example the source Git repository lives in a sibling directory named `source` and has a `main` branch.

```sh
skillsx init
skillsx source team --url "$PWD/../source" --ref main
skillsx install review --source team --path skills/review
skillsx verify
```

SkillsX follows the entire dependency chain and installs it in a single transaction. The registry gains three individual entries. The indentation above shows which skill needs which. On disk the new dependencies sit side by side in `.agents/skills/`. Installation never runs package scripts or invokes an agent.

## Which revision wins?

If `evidence` is already installed, SkillsX checks its source, path and commit. A match lets it reuse the existing installation, even inside a category. If another skill needs the same ID at an incompatible revision, installation stops before applying changes. Cycles are rejected too.

A dependency from a different repository needs three fields in the manifest — `url`, `path` and `revision`. The URL must match exactly one registered Git source. The revision is a full commit ID. The dependency stays pinned even as the source branch moves forward.

A skill authored inside the consuming project has no Git source of its own in the registry. I use the full URL and commit form for its dependencies. I install those first, then run `register`. After later edits, `record` checks that compatible packages are present. Neither command downloads missing dependencies.

## What a teammate gets

I commit `.agents/skills.registry.json` alongside the skills. It records sources, resolved revisions, file hashes, categories and agent destinations. Verification covers the manifest, reference material and scripts. SkillsX tracks the agent interface in `agents/openai.yaml` separately so project settings survive updates.

One agent can read the shared directory directly. Another may need a relative symlink or a checked copy. Running `skillsx sync` brings those destinations in line with the registry. A teammate needs no installation database from my machine.

## Breaking the installation

I tried to remove the middle package with `skillsx remove report`. The CLI identified the skill that still needed it.

```text
skillsx: Cannot remove report: required by review
```

Then I edited `SKILL.md` in the last package in the chain. Here is what `skillsx verify` reported.

```text
verify: findings
  payload-modified: evidence (.agents/skills/evidence)
```

Verification left the file and recorded hashes untouched. In my disposable checkout I deliberately discarded the edit and restored the entire chain by naming the top-level package.

```sh
skillsx restore review
skillsx verify
```

The result was `verify: OK`. In a working project I inspect the difference first. Restoring can discard a useful local edit. Git restores require access to the recorded commit. A local copy source has no historical storage, so it must still contain files that reproduce the recorded content.

## When to update

- `skillsx verify` checks the installation against the registry and validates dependency requirements.
- `skillsx check` compares the installation with its sources without changing files. In this example `review` is `current`, while `report` and `evidence` are `pinned`. A new repository commit might only affect an unrelated skill.
- `skillsx update review` reads the new manifest and updates dependencies in the same transaction. Requirements from other installed skills still apply.

If a newer `review` drops its dependency on `report`, the latter stays installed. The team decides whether it still needs that skill independently. I read the registry and package diff, verify the installation and run a real review scenario. Matching hashes tell us we have the same files. Trying the workflow tells us whether the instructions help.

## Try it

With Node.js 22 or newer, start with `npx @gertyhiler/skillsx --help`. To use the short command in these examples, install the CLI with `npm install --global @gertyhiler/skillsx`.

The [dependency contract](https://github.com/gertyhiler/skillsx/blob/main/docs/contract.md#skill-dependencies) covers revision selection and conflicts. The separate [offline demo](https://github.com/gertyhiler/skillsx/tree/main/scripts/demo) walks through moving a skill, creating a symlink and detecting an edited file.
