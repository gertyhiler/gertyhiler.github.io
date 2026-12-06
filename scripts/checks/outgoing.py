#!/usr/bin/env python3
"""Dispatch checks for the exact commits and paths supplied by Git pre-push."""

import argparse
import re
import subprocess
import sys


OBJECT_ID = re.compile(rb"(?:[a-f0-9]{40}|[a-f0-9]{64})")


def git(*args, **kwargs):
    return subprocess.check_output(["git", *args], **kwargs)


def object_names(revisions):
    return {
        line.decode("ascii")
        for line in git(
            "cat-file", "--batch-check=%(objectname)",
            input="".join(f"{revision}\n" for revision in revisions).encode("ascii"),
        ).splitlines()
        if OBJECT_ID.fullmatch(line)
    }


def fetch_objects(location, revisions):
    missing = sorted(set(revisions) - object_names(revisions))
    if missing:
        git(
            "fetch", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance",
            "--refmap=", "--", location, *missing,
            stderr=subprocess.PIPE,
        )


def published_commits(location, previous):
    try:
        advertised = git(
            "ls-remote", "--refs", "--heads", "--tags", "--", location,
            stderr=subprocess.PIPE,
        )
        refs = [line.split(b"\t", 1)[0] for line in advertised.splitlines()]
        if any(not OBJECT_ID.fullmatch(ref) for ref in refs):
            raise ValueError("Invalid object ID advertised by the push destination.")
        revisions = [ref.decode("ascii") for ref in refs]
        fetch_objects(location, [*revisions, *previous])
        return object_names([f"{revision}^{{commit}}" for revision in revisions])
    except subprocess.CalledProcessError:
        raise ValueError("Cannot read published history from the push destination.") from None


def diff_paths(base, head):
    return git("diff", "--no-ext-diff", "--name-only", "--no-renames", "-z", base, head, "--")


def outgoing_paths(head, published):
    revisions = [head, "--not", *sorted(published)]
    boundary = git("rev-list", "--boundary", *revisions).splitlines()
    if not boundary:
        return b""

    bases = [line[1:].decode("ascii") for line in boundary if line.startswith(b"-")]
    if not bases:
        return git("ls-tree", "-r", "--name-only", "-z", head)
    if len(bases) == 1:
        return diff_paths(bases[0], head)

    # Combined merge diffs omit files inherited unchanged from any parent.
    return git(
        "log", "--format=", "--name-only", "--no-renames",
        "--diff-merges=combined", "-z", *revisions,
    )


def push_updates(records):
    for line in records:
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) != 4 or any(not OBJECT_ID.fullmatch(fields[i]) for i in (1, 3)):
            raise ValueError("Invalid Git pre-push record.")
        _, head, remote_ref, previous = fields
        if remote_ref.startswith(b"refs/heads/") and head != previous and int(head, 16):
            old_tip = previous.decode("ascii") if int(previous, 16) else None
            yield head.decode("ascii"), old_tip


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", required=True, help="project checker executable")
    parser.add_argument("remote", help="remote name from Git pre-push")
    parser.add_argument("location", help="push location from Git pre-push")
    args = parser.parse_args()
    try:
        updates = list(push_updates(sys.stdin.buffer))
        if not updates:
            return 0
        published = published_commits(
            args.location, [previous for _, previous in updates if previous is not None],
        )
        checks = {}
        for head, previous in updates:
            if previous is None:
                paths = outgoing_paths(head, published)
            else:
                result = subprocess.run(["git", "merge-base", "--is-ancestor", previous, head])
                if result.returncode not in (0, 1):
                    raise ValueError("Cannot compare the destination tip and candidate.")
                # A forced update may remove paths even when the new tip is already published.
                paths = (
                    diff_paths(previous, head) if result.returncode == 1
                    else outgoing_paths(head, published | {previous})
                )
            checks.setdefault(head, set()).update(path for path in paths.split(b"\0") if path)
        for head, paths in checks.items():
            if paths:
                subprocess.run(
                    [args.check, head],
                    input=b"".join(path + b"\0" for path in sorted(paths)),
                    check=True,
                )
    except subprocess.CalledProcessError as error:
        return error.returncode if error.returncode > 0 else 1
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
