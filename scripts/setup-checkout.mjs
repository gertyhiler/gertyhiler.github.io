import { execFileSync, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import {
  accessSync,
  constants,
  lstatSync,
  readFileSync,
  readdirSync,
  realpathSync,
  writeFileSync,
} from "node:fs";
import { join } from "node:path";
import process from "node:process";

const hooksPath = ".githooks";
const packageLock = "package-lock.json";
const installDirectory = "node_modules";
const installReceipt = join(installDirectory, ".portfolio-install");
const projectExecutables = [
  "eslint",
  "next",
  "prettier",
  "skillsx",
  "steiger",
  "tsc",
];

function git(...args) {
  return execFileSync("git", args, {
    encoding: "utf8",
    stdio: ["ignore", "pipe", "pipe"],
  }).trim();
}

function requireCommand(command, args, guidance) {
  if (spawnSync(command, args, { stdio: "ignore" }).status !== 0) {
    throw new Error(guidance);
  }
}

function requiresNode() {
  if (Number(process.versions.node.split(".")[0]) < 24) {
    throw new Error("Install Node.js 24 or later, then run make setup.");
  }
}

function requirePrerequisites(npm) {
  requiresNode();
  requireCommand("git", ["--version"], "Install Git, then run make setup.");
  requireCommand(
    "python3",
    ["--version"],
    "Install Python 3 for Git hooks and tests, then run make setup.",
  );
  requireCommand(npm, ["--version"], "Install npm, then run make setup.");

  if (
    git("rev-parse", "--is-inside-work-tree") !== "true" ||
    realpathSync(git("rev-parse", "--show-toplevel")) !==
      realpathSync(process.cwd())
  ) {
    throw new Error("Run this command at the root of a Git checkout.");
  }
  if (!lstatSync(packageLock, { throwIfNoEntry: false })?.isFile()) {
    throw new Error("Restore the checkout's tracked package-lock.json.");
  }
}

function installFingerprint(lockfile) {
  const content = readFileSync(lockfile, "utf8").replaceAll("\r\n", "\n");
  return createHash("sha256")
    .update(
      `${process.platform}-${process.arch}-node${process.versions.node.split(".")[0]}\n`,
    )
    .update(content)
    .digest("hex");
}

function requireOwnDependencies() {
  const directory = lstatSync(installDirectory, { throwIfNoEntry: false });
  if (directory && !directory.isDirectory()) {
    throw new Error(
      "Use a checkout-local node_modules directory. Move the non-directory entry at node_modules aside before running make setup.",
    );
  }
}

function isExecutable(path) {
  try {
    accessSync(path, constants.X_OK);
    return true;
  } catch {
    return false;
  }
}

function missingExecutables() {
  return projectExecutables.filter(
    (name) => !isExecutable(join(installDirectory, ".bin", name)),
  );
}

function dependencyProblem(lockfile) {
  if (!lstatSync(installReceipt, { throwIfNoEntry: false })?.isFile()) {
    return "Locked dependencies have not been prepared for this checkout.";
  }
  if (
    readFileSync(installReceipt, "utf8").trim() !== installFingerprint(lockfile)
  ) {
    return "Locked dependencies do not match the supplied lockfile or runtime.";
  }
  const missing = missingExecutables();
  if (missing.length) {
    return `Missing installed tools: ${missing.join(", ")}.`;
  }
  return undefined;
}

function hookConfiguration() {
  try {
    return git("config", "--get", "core.hooksPath");
  } catch (error) {
    if (error.status === 1) return undefined;
    throw error;
  }
}

function requireHookFiles() {
  const missing = ["pre-commit", "commit-msg", "pre-push"].filter(
    (hook) => !isExecutable(join(hooksPath, hook)),
  );
  if (missing.length) {
    throw new Error(
      `Restore executable project hooks in ${hooksPath}: ${missing.join(", ")}.`,
    );
  }
}

function requireCompatibleHooks(configuredPath) {
  if (configuredPath !== undefined) {
    if (configuredPath !== hooksPath) {
      throw new Error(
        "An existing core.hooksPath selects a different hook chain. Integrate the project hooks into that chain before changing it.",
      );
    }
    return;
  }

  const defaultPath = git("rev-parse", "--git-path", "hooks");
  if (!lstatSync(defaultPath, { throwIfNoEntry: false })) return;
  const active = readdirSync(defaultPath, { withFileTypes: true }).some(
    (entry) =>
      !entry.name.endsWith(".sample") &&
      (entry.isFile() || entry.isSymbolicLink()) &&
      isExecutable(join(defaultPath, entry.name)),
  );
  if (active) {
    throw new Error(
      "Existing executable Git hooks are active. Integrate the project hooks into that chain before changing it.",
    );
  }
}

function installDependencies(npm) {
  requireOwnDependencies();
  const fingerprint = installFingerprint(packageLock);
  const installation = spawnSync(npm, ["ci", "--include=dev"], {
    stdio: "inherit",
  });
  if (installation.status !== 0) {
    throw new Error(
      "Locked dependency installation failed. Rerun make setup after fixing the error.",
    );
  }
  if (fingerprint !== installFingerprint(packageLock)) {
    throw new Error(
      "The lockfile changed during installation. Run make setup for the intended checkout.",
    );
  }
  const missing = missingExecutables();
  if (missing.length) {
    throw new Error(
      `Installation did not prepare required tools: ${missing.join(", ")}.`,
    );
  }
  writeFileSync(installReceipt, `${fingerprint}\n`);
}

function isLinkedWorktree() {
  return (
    realpathSync(git("rev-parse", "--absolute-git-dir")) !==
    realpathSync(git("rev-parse", "--git-common-dir"))
  );
}

function prepare(mode, npm) {
  requirePrerequisites(npm);
  requireOwnDependencies();
  requireHookFiles();
  const configuredPath = hookConfiguration();
  requireCompatibleHooks(configuredPath);

  if (mode === "worktree-setup") {
    if (!isLinkedWorktree()) {
      throw new Error(
        "Create a linked Git worktree first, or run make setup in this checkout.",
      );
    }
    console.log("No local inputs are copied into this worktree.");
  }

  if (mode === "setup" || dependencyProblem(packageLock)) {
    installDependencies(npm);
  }
  if (configuredPath === undefined) {
    git("config", "--local", "core.hooksPath", hooksPath);
  }
  console.log("Checkout dependencies and Git hooks are ready.");
}

function doctor(npm) {
  requirePrerequisites(npm);
  console.log("OK: Git, Node.js, npm, Python 3 and the checkout lockfile");
  requireOwnDependencies();
  const missing = dependencyProblem(packageLock);
  const configuredPath = hookConfiguration();
  requireHookFiles();
  requireCompatibleHooks(configuredPath);
  if (missing || configuredPath === undefined) {
    for (const problem of [
      missing,
      configuredPath === undefined && "Project hooks are not connected.",
    ]) {
      if (problem) console.error(`ERROR: ${problem}`);
    }
    const target = isLinkedWorktree() ? "worktree-setup" : "setup";
    throw new Error(`Run make ${target} in this checkout.`);
  }
  console.log("OK: checkout dependencies and Git hooks are ready");
}

const [mode, arg] = process.argv.slice(2);
try {
  switch (mode) {
    case "dependencies": {
      requiresNode();
      const problem = dependencyProblem(arg ?? packageLock);
      if (problem)
        throw new Error(
          `${problem} Run make setup in the checkout for the candidate being pushed.`,
        );
      break;
    }
    case "doctor":
      doctor(arg ?? "npm");
      break;
    case "setup":
    case "worktree-setup":
      prepare(mode, arg ?? "npm");
      break;
    default:
      throw new Error("Use make doctor, make setup or make worktree-setup.");
  }
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
