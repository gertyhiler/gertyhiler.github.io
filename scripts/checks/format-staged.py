#!/usr/bin/env python3
"""Format the indexed blobs and keep existing unstaged changes intact."""

import os
from pathlib import Path
import subprocess
import sys

from check_scope import check_format


def git(*args, **options):
    return subprocess.check_output(["git", *args], **options)


def main():
    prettier = Path("node_modules/.bin/prettier").resolve()
    selected = set(git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split(b"\0"))
    index_info = []
    working_copy = []

    for entry in git("ls-files", "--stage", "-z").split(b"\0"):
        if not entry:
            continue
        metadata, encoded_path = entry.split(b"\t", 1)
        mode, blob, stage = metadata.split()
        path = os.fsdecode(encoded_path)
        if (
            encoded_path not in selected or stage != b"0"
            or mode not in {b"100644", b"100755"} or not check_format(path)
        ):
            continue
        if not prettier.is_file():
            raise ValueError("Prettier is unavailable. Run make setup.")
        original = git("cat-file", "blob", blob.decode("ascii"))
        formatted = subprocess.check_output(
            [str(prettier), "--stdin-filepath", path], input=original,
        )
        if original == formatted:
            continue
        updated_blob = git("hash-object", "-w", "--stdin", input=formatted).strip()
        index_info.append(mode + b" " + updated_blob + b"\t" + encoded_path + b"\0")
        file = Path(path)
        if not file.is_symlink() and file.is_file() and file.read_bytes() == original:
            working_copy.append((file, original, formatted))

    if index_info:
        git("update-index", "-z", "--index-info", input=b"".join(index_info))
    for file, original, formatted in working_copy:
        if not file.is_symlink() and file.is_file() and file.read_bytes() == original:
            file.write_bytes(formatted)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print(f"Cannot format staged files: {error}", file=sys.stderr)
        sys.exit(1)
