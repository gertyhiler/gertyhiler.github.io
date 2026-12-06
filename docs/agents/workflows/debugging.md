# Debugging

From the repository root, use `make doctor` to diagnose checkout setup and
`make dev` to reproduce behavior in Next.js. Capture the route, locale, console
error, and reproduction steps. For differences that appear only on Pages, build
the matching base path and inspect the files in `out/`. Use `make preview` for
a root-path export and the PR build for the configured preview base path.

Save reproducible evidence in `.agents/work/` and retain the failing output
before changing code. After a fix, rerun the original scenario and the
[applicable checks](verification.md#checks). Stop the foreground server with
Ctrl-C. Ask the owner to confirm any issue that depends on their browser or
access.
