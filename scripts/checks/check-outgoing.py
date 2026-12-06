#!/usr/bin/env python3
"""Validate selected paths in a disposable checkout of the candidate."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from check_scope import check_format, check_lint, check_tests, check_types


def git(*args, **options):
    return subprocess.check_output(["git", *args], **options)


def selected_files(snapshot, paths, predicate):
    return [
        path for path in paths
        if predicate(path) and (snapshot / path).is_file() and not (snapshot / path).is_symlink()
    ]


def validate(snapshot, paths):
    formatting = selected_files(snapshot, paths, check_format)
    linting = selected_files(snapshot, paths, check_lint)
    typecheck = any(check_types(path) for path in paths)
    tests = any(check_tests(path) for path in paths)
    if formatting or linting or typecheck or tests:
        subprocess.run(
            ["node", "scripts/setup-checkout.mjs", "dependencies", snapshot / "package-lock.json"],
            check=True,
        )
        (snapshot / "node_modules").symlink_to(Path("node_modules").resolve(), target_is_directory=True)
    if formatting:
        subprocess.run(
            ["node_modules/.bin/prettier", "--check", "--", *formatting],
            cwd=snapshot, check=True,
        )
    if linting:
        subprocess.run(
            ["node_modules/.bin/eslint", "--max-warnings=0", "--", *linting],
            cwd=snapshot, check=True,
        )
    if typecheck:
        subprocess.run(["npm", "run", "typecheck"], cwd=snapshot, check=True)
    if tests:
        runner = Path("scripts/checks/test-hooks.py")
        if not (snapshot / runner).is_file():
            raise ValueError(f"Expected linked test is missing from the candidate: {runner}")
        subprocess.run([sys.executable, "-B", runner], cwd=snapshot, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="candidate commit")
    args = parser.parse_args()
    paths = [os.fsdecode(path) for path in sys.stdin.buffer.read().split(b"\0") if path]
    if not paths:
        parser.error("supply changed paths separated by NUL on stdin")
    for path in paths:
        parsed = Path(path)
        if parsed.is_absolute() or ".." in parsed.parts or not parsed.parts:
            parser.error("supply paths relative to the repository root")
    head = git("rev-parse", "--verify", "--end-of-options", f"{args.revision}^{{commit}}").strip()
    with tempfile.TemporaryDirectory(prefix="portfolio-outgoing-") as temporary:
        snapshot = Path(temporary) / "checkout"
        snapshot.mkdir()
        archive = Path(temporary) / "candidate.tar"
        git("archive", "--format=tar", "-o", archive, head.decode("ascii"))
        subprocess.run(["tar", "-xf", archive, "-C", snapshot], check=True)
        validate(snapshot, paths)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode or 1)
    except (OSError, ValueError) as error:
        print(f"Cannot check outgoing files: {error}", file=sys.stderr)
        sys.exit(1)
