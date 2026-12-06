#!/usr/bin/env python3
"""Validate the portfolio's commit subject and optional issue footer."""

import re
import sys
from pathlib import Path


SUBJECT = re.compile(r"[a-z][a-z0-9-]*(?:\([\w./-]+\))?!?: \S.*")
ISSUE_FOOTER = re.compile(r"refs: #[1-9][0-9]*(?:, #[1-9][0-9]*)*")
GIT_SUBJECT = re.compile(r'merge .+|revert ".+"|(?:fixup|squash|amend)! .+', re.IGNORECASE)


def main():
    if len(sys.argv) != 2:
        print("Usage: commit-message.py MESSAGE_FILE", file=sys.stderr)
        return 2

    try:
        lines = [
            line for line in Path(sys.argv[1]).read_text(encoding="utf-8").strip().splitlines()
            if not line.startswith("#")
        ]
        while lines and not lines[-1].strip():
            lines.pop()
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 1

    if not lines or not any(pattern.fullmatch(lines[0]) for pattern in (SUBJECT, GIT_SUBJECT)):
        print("Expected a Conventional Commit subject.", file=sys.stderr)
        return 1
    footers = [index for index, line in enumerate(lines[1:], 1) if line.startswith("refs:")]
    if footers and (
        footers != [len(lines) - 1] or len(lines) < 3 or lines[-2].strip()
        or not ISSUE_FOOTER.fullmatch(lines[-1])
    ):
        print("Use the issue footer as the last paragraph: refs: #123.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
