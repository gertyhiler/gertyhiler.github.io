## Make the installed set reproducible

A skill package can contain instructions, scripts, reference files, and assets. After installing a few packages across agents, I wanted a fresh checkout to tell me which packages belonged to the project, where they came from, and whether the files had changed.

[SkillsX](https://github.com/gertyhiler/skillsx) stores that information in `.agents/skills.registry.json`. The registry records installed skills, source revisions, file hashes, and agent destinations. A single canonical installation can be exposed to agents directly, through relative symlinks, or through checked copies. Project-authored skills can also be registered.

## Follow one installation

The [recorded demo](https://github.com/gertyhiler/skillsx/blob/main/docs/assets/demo.json) installs a skill from a disposable local source, creates a relative symlink for Claude, moves the skill, and then deliberately edits a payload file. A clean installation passes `skillsx verify`. The same command reports drift after the edit, so an unexpected local change is visible before the package is shared.

For a Git source, the CLI uses existing Git authentication and records the resolved revision. The registry gives teammates enough information to identify and verify the same source and payload. File hashes measure integrity. Choosing which sources to trust remains a separate engineering decision.

## Try it

With Node.js 22 or newer, run `npx @gertyhiler/skillsx --help`. The [README](https://github.com/gertyhiler/skillsx#external-skill) walks through an external installation, and the [demo instructions](https://github.com/gertyhiler/skillsx/tree/main/scripts/demo) reproduce the drift example offline.
