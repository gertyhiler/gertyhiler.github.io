#!/usr/bin/env python3
"""Exercise the templates through actual Git hooks and a disposable local remote."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECKS = Path(__file__).resolve().parent
ROOT = CHECKS.parent.parent
VALID = "refs: #123"


class GitHooks(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="harness-git-checks-")
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.local = self.directory / "local"
        self.remote = self.directory / "remote.git"
        self.local.mkdir()
        self.log = self.directory / "checks.jsonl"
        self.env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        for name in subprocess.check_output(
            ["git", "rev-parse", "--local-env-vars"], text=True,
        ).splitlines():
            self.env.pop(name, None)
        self.git("init", "-q", "-b", "main")
        self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("remote", "add", "origin", str(self.remote))

        self.git("config", "core.hooksPath", ".githooks")
        shutil.copytree(ROOT / ".githooks", self.local / ".githooks")
        shutil.copytree(CHECKS, self.local / "scripts/checks")
        (self.local / "node_modules").symlink_to((ROOT / "node_modules").resolve(), target_is_directory=True)
        self.checker = self.local / "scripts/checks/check-outgoing"
        self.checker.write_text(
            "#!/usr/bin/env python3\n"
            "import json, os, sys\n"
            f"with open({str(self.log)!r}, 'a') as output:\n"
            "    paths = [os.fsdecode(p) for p in sys.stdin.buffer.read().split(b'\\0') if p]\n"
            "    print(json.dumps([sys.argv[1], paths]), file=output)\n",
            encoding="utf-8",
        )
        self.checker.chmod(0o755)

    def git(self, *args, cwd=None, ok=True):
        result = subprocess.run(
            ["git", *args], cwd=cwd or self.local, env=self.env, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def put(self, path, text):
        file = self.local / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def commit(self, path, text, subject="fix: update fixture"):
        self.put(path, text)
        self.git("add", "--", path)
        self.git("commit", "-qm", subject, "-m", VALID)

    def push(self, branch, *options, paths):
        self.log.unlink(missing_ok=True)
        self.git("push", "-q", *options, "origin", branch)
        lines = self.log.read_text().splitlines() if self.log.exists() else []
        head = self.git("rev-parse", branch).stdout.strip()
        self.assertEqual([json.loads(line) for line in lines], [[head, sorted(paths)]] if paths else [])

    def seed(self):
        self.commit("src/base.txt", "package fixture\n")
        self.push("main", paths=["src/base.txt"])

    def real_gate(self):
        shutil.copy2(CHECKS / "check-outgoing", self.checker)
        shutil.copy2(ROOT / "scripts/setup-checkout.mjs", self.local / "scripts/setup-checkout.mjs")
        dependencies = self.local / "node_modules"
        dependencies.unlink()
        dependencies.mkdir()
        (dependencies / ".bin").symlink_to((ROOT / "node_modules/.bin").resolve(), target_is_directory=True)
        shutil.copy2(ROOT / "package-lock.json", self.local / "package-lock.json")
        runtime = subprocess.check_output(
            ["node", "-p", 'process.platform + "-" + process.arch + "-node" + process.versions.node.split(".")[0]'],
            text=True,
        )
        lockfile = (self.local / "package-lock.json").read_text()
        receipt = hashlib.sha256((runtime + lockfile).encode()).hexdigest()
        (dependencies / ".portfolio-install").write_text(receipt + "\n")

        self.put("package.json", json.dumps({
            "scripts": {"typecheck": "tsc --checkJs --noEmit --skipLibCheck src/probe.js"},
        }))
        self.put("eslint.config.mjs", "export default [{ files: [\"**/*.js\"], rules: {} }];\n")
        self.put("src/probe.js", '/** @type {string} */\nconst value = 1;\n')
        self.put("scripts/checks/test-hooks.py", 'raise SystemExit("linked fixture failed")\n')
        self.git("add", "package.json", "package-lock.json", "eslint.config.mjs", "src", "scripts/checks/test-hooks.py")
        self.git("commit", "-qm", "test: prepare real checker fixture")
        self.git("-c", f"core.hooksPath={os.devnull}", "push", "-q", "origin", "main")
        self.git("switch", "-qc", "topic")

    def test_real_gate_docs_skip_types_source_checks_candidate_and_dependencies_are_required(self):
        self.real_gate()
        self.commit("src/read me.md", "# Guide\n")
        self.commit("scripts/checks/guide.md", "# Hook guide\n")
        receipt = self.local / "node_modules/.portfolio-install"
        saved_receipt = receipt.read_text()
        receipt.unlink()
        result = self.git("push", "-q", "origin", "topic", ok=False)
        self.assertIn("Run make setup", result.stderr)
        receipt.write_text(saved_receipt)
        self.git("push", "-q", "origin", "topic")

        self.commit("src/probe.js", '/** @type {string} */\nconst value = 2;\n')
        self.put("src/probe.js", '/** @type {string} */\nconst value = "worktree edit";\n')
        result = self.git("push", "-q", "origin", "topic", ok=False)
        self.assertIn("TS2322", result.stdout)
        self.assertIn('worktree edit', (self.local / "src/probe.js").read_text())

    def test_real_gate_failing_and_missing_linked_tests_block_push(self):
        self.real_gate()
        self.commit("scripts/checks/fixture.txt", "Gate changes select the suite.\n")
        result = self.git("push", "-q", "origin", "topic", ok=False)
        self.assertIn("linked fixture failed", result.stderr)
        self.git("rm", "scripts/checks/test-hooks.py")
        self.git("commit", "-qm", "test: remove a required runner")
        result = self.git("push", "-q", "origin", "topic", ok=False)
        self.assertIn("Expected linked test is missing", result.stderr)
        self.assertFalse(self.git("ls-remote", "origin", "refs/heads/topic").stdout)

    def test_commit_message_accepts_requests_and_validates_issue_footer(self):
        self.put("README.md", "# Guide\n")
        self.git("add", "README.md")
        bad_messages = (
            "update guide",
            "docs: update guide\n\nrefs: #0",
            "docs: update guide\n\nrefs: #123\nFollow-up text",
        )
        for message in bad_messages:
            self.git("commit", "-qm", message, ok=False)
        self.git("commit", "-qm", "docs: update guide")
        self.git("commit", "-q", "--allow-empty", "-m", "chore: reference an issue", "-m", "refs: #123, #456")

    def test_precommit_formats_staged_content_and_preserves_unstaged_and_skill_bytes(self):
        self.put("docs/partial.md", "#   Staged\n")
        self.put("docs/full.md", "#   Fully staged\n")
        self.put(".agents/skills/example/SKILL.md", "#   Skill\n")
        self.git("add", "docs", ".agents")
        self.put("docs/partial.md", "#   Working change\n")
        self.git("commit", "-qm", "docs: commit part of a change")
        self.assertEqual(self.git("show", "HEAD:docs/partial.md").stdout, "# Staged\n")
        self.assertEqual((self.local / "docs/partial.md").read_text(), "#   Working change\n")
        self.assertEqual((self.local / "docs/full.md").read_text(), "# Fully staged\n")
        self.assertEqual(self.git("show", "HEAD:.agents/skills/example/SKILL.md").stdout, "#   Skill\n")

    def test_first_and_subsequent_docs_push(self):
        self.seed()
        self.git("switch", "-qc", "docs")
        self.commit("notes/read me.md", "# Initial\n")
        self.put("src/base.txt", "unstaged changes\n")
        self.push("docs", paths=["notes/read me.md"])
        self.commit("notes/read me.md", "# Updated\n")
        self.push("docs", paths=["notes/read me.md"])
        self.assertEqual((self.local / "src/base.txt").read_text(), "unstaged changes\n")

    def test_fast_forward_to_already_published_commit(self):
        self.seed()
        self.git("switch", "-qc", "task")
        self.push("task", paths=[])
        self.git("switch", "main")
        self.commit("published.txt", "package fixture\n")
        self.push("main", paths=["published.txt"])
        self.git("switch", "task")
        self.git("merge", "--ff-only", "main")
        self.push("task", paths=[])

    def test_both_orders_of_published_merge_parents(self):
        self.seed()
        for name in ("left", "right"):
            self.git("switch", "-qc", name, "main")
            self.commit(f"{name}.txt", "package fixture\n")
            self.push(name, paths=[f"{name}.txt"])
        for first, second in (("left", "right"), ("right", "left")):
            branch = f"merge-{first}"
            self.git("switch", "-qc", branch, first)
            self.git("merge", "--no-ff", "-qm", "chore: combine branches", "-m", VALID, second)
            self.commit("task.md", "# Outgoing only\n")
            self.push(branch, paths=["task.md"])

    def test_new_change_in_merge_resolution(self):
        self.seed()
        for name in ("left", "right"):
            self.git("switch", "-qc", name, "main")
            self.commit("src/base.txt", f"package {name}\n")
            self.commit(f"{name}.txt", "package fixture\n")
            self.push(name, paths=[f"{name}.txt", "src/base.txt"])
        self.git("switch", "-qc", "resolution", "left")
        self.git("merge", "--no-commit", "right", ok=False)
        self.commit("src/base.txt", "package resolved\n")
        self.push("resolution", paths=["src/base.txt"])

    def test_forced_update_checks_destination_delta(self):
        self.seed()
        self.git("switch", "-qc", "task")
        self.commit("removed.txt", "package fixture\n")
        self.push("task", paths=["removed.txt"])
        self.git("switch", "--detach", "main")
        self.git("branch", "-f", "task", "main")
        self.push("task", "--force-with-lease", paths=["removed.txt"])

    def test_checker_failure_blocks_the_push(self):
        self.seed()
        self.git("switch", "-qc", "blocked")
        self.commit("broken.txt", "package fixture\n")
        self.checker.write_text("#!/bin/sh\necho checker-failed >&2\nexit 7\n")
        result = self.git("push", "-q", "origin", "blocked", ok=False)
        self.assertIn("checker-failed", result.stderr)
        self.assertFalse(self.git("ls-remote", "origin", "refs/heads/blocked").stdout)

    def test_reads_missing_published_objects_without_moving_local_refs(self):
        self.seed()
        peer = self.directory / "peer"
        self.git("clone", "-q", "--no-local", str(self.remote), str(peer))
        self.git("config", "user.name", "Fixture", cwd=peer)
        self.git("config", "user.email", "fixture@example.invalid", cwd=peer)
        self.git("switch", "-qc", "peer", cwd=peer)
        self.git("commit", "-q", "--allow-empty", "-m", "chore: move remote only", cwd=peer)
        peer_tip = self.git("rev-parse", "HEAD", cwd=peer).stdout.strip()
        self.git("push", "-q", "origin", "peer", cwd=peer)
        self.git("cat-file", "-e", peer_tip, ok=False)
        fetch_head = self.local / ".git/FETCH_HEAD"
        fetch_head.write_text("sentinel\n")

        self.git("switch", "-qc", "doc")
        self.commit("doc.md", "# Only this file\n")
        self.push("doc", paths=["doc.md"])
        self.git("cat-file", "-e", peer_tip)
        self.git("show-ref", "--verify", "refs/remotes/origin/peer", ok=False)
        self.assertEqual(fetch_head.read_text(), "sentinel\n")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(GitHooks)
    if not suite.countTestCases():
        sys.exit("Expected linked Git gate tests were not discovered")
    result = unittest.TextTestRunner().run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
