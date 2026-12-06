"""The paths covered by the project's Git checks."""

from pathlib import PurePosixPath


FORMATTABLE = {
    ".css", ".html", ".js", ".json", ".md", ".mjs", ".ts", ".tsx", ".yaml", ".yml",
}
LINTABLE = {".js", ".mjs", ".ts", ".tsx"}
CODE_DIRS = {"app", "scripts", "src"}
FORMAT_DIRS = CODE_DIRS | {"content", "docs"}


def check_format(path):
    parsed = PurePosixPath(path)
    if parsed.suffix not in FORMATTABLE:
        return False
    return (
        len(parsed.parts) == 1
        or parsed.parts[0] in FORMAT_DIRS
        or parsed.parts[:2] == (".github", "workflows")
        or path in {
            ".agents/AGENTS.md", ".agents/context.md", ".agents/skills.registry.json",
            ".agents/local/README.md", ".agents/tmp/README.md", ".agents/work/README.md",
            ".agents/prompts/README.md", ".agents/scripts/README.md",
        }
    )


def check_lint(path):
    parsed = PurePosixPath(path)
    return parsed.parts[0] in CODE_DIRS and parsed.suffix in LINTABLE


def check_types(path):
    parsed = PurePosixPath(path)
    return (
        (parsed.parts[0] in {"app", "src"} and parsed.suffix != ".md")
        or path in {"next.config.ts", "package.json", "package-lock.json", "tsconfig.json"}
    )


def check_tests(path):
    return PurePosixPath(path).suffix != ".md" and (
        path.startswith((".githooks/", "scripts/checks/"))
        or path in {"Makefile", "scripts/setup-checkout.mjs"}
    )
