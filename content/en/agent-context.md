A user clicks “Download” on page two of a table. The file contains four rows. So does the screen. The test passes. Why does the user still contact support?

They wanted all 24 rows matching their filter. The developer checked the current page. Given “add an export” and the freedom to decide what success means, an agent could easily write both that implementation and the test that confirms it.

I start by asking how the person requesting the change will decide it works. I collected the practices I use to carry that answer through development, review and release in [Project Harness](https://github.com/gertyhiler/project-harness).

## From request to next iteration

Open a step for actions and tools. Follow the arrows to see where to return when a check fails. Review and CI can run in parallel. Each step lists relevant tools. The team chooses which to use and which checks to require.

<!-- lifecycle -->

## Scope

### 01 · Request

“I want to download the table.” I keep the original wording and ask who opens the file and why. The team chooses how to collect requests.

Feedback channel

[Next → 02](#step-02)

### 02 · Discovery and triage

Someone copies rows from several pages by hand. We estimate how often this happens and what a mistake costs. The owner decides whether to proceed.

If the owner has already agreed to the export, we use that decision. Before posting our findings, we check the tracker rules. If the export could expose someone else’s rows, we consult the access policy and find out who can authorise the change before writing code.

We identify who accepts the result and which changes they need to see. We check the current access decision, its exceptions and any later revisions. If the team ruled out filtering on the client, approval to export leaves that restriction in force.

`triage` · `research` · `grill-me` · `investigate`

[Next → 03](#step-03)

### 03 · Specification and plan

Agree on the acceptance criterion. Export all permitted rows matching the filter across pages. Defer custom columns. Split the work into a query, file generation and a button.

`grill-with-docs` · `to-spec` · `to-tickets` · `lplan`

[Next → 04](#step-04)

## Development

### 04 · Context and setup

The agent reads the access rules and runbook, checks the base revision and prepares a separate worktree. It reproduces the table’s behaviour before editing.

`AGENTS.md` · `make worktree-setup` · `make doctor`

[Next → 05](#step-05)

### 05 · Test design

Set up 24 matching rows with a page size of 20. Add one hidden by permissions and one excluded by the filter. Assert the exported IDs and cover an empty result separately.

`design-tests` · `TESTING.md` · `tdd`

[Next → 06](#step-06)

### 06 · Implementation and first draft

Before coding, the agent finds a comparable export in another module and checks it against current architectural decisions. The export reuses the table’s permission checks and filters. Pagination stays in the UI. Tests and user instructions change with the code.

Once the export contract is agreed, run the mandatory commit checks and commit it immediately. Implementation of the export can follow. Push as soon as the required push checks pass. Open a draft PR or MR with the task, SHA and remaining work. Push each subsequent meaningful commit unless project rules specify another cadence. If a hook rejects the push, continue independent work such as writing export tests. Fix the cause within your authority and retry with hooks enabled. Ask the owner if additional permissions are needed.

`implement` · `organize-code` · `ARCHITECTURE.md`

[Next → 07](#step-07)

### 07 · Local verification

Run the query test and download the file through the UI. Compare all 24 IDs. If a check fails, repeat it on the base revision and record the difference.

`verify-changes` · `make check` · `make test`

[↶ Test issue · 05](#step-05) · [↶ Defect · 06](#step-06) · [Next → 08](#step-08)

## Checks

### 08 · Review preparation

Check working files, index, remote SHA and the open PR or MR. Update scope and results. If work remains local, record the reason, branch and next action in the tracker and handoff.

`commit` · `pre-commit` · `commit-msg` · `pre-push`

[Next → 09](#step-09)

### 09 · Independent review

Reviewers inspect the same revision independently without editing it. They check the specification, standards and implementation. Can a direct request expose another user’s rows? Combine confirmed findings and risks into one verdict.

We compare each finding with the base and the agreed scope. The implementer fixes lost filters and missed requirements. An existing sorting issue goes in the review record. If it blocks delivery, we ask the owner. Across restarts and release checks we allow at most two full rounds for this task, then verify fixes directly. Missing mandatory review still blocks release.

`review` · `review-tests` · `review_direction`

[↶ In-scope fixes · 06](#step-06) · [Next → 10](#step-10)

### 10 · Full CI checks

Alongside review, CI runs formatting checks, lint, type checks, validators and required test suites, then builds the artifact. Record the run link and build revision.

`make verify` · `make build`

[↶ CI failure · 06](#step-06) · [Next → 11](#step-11)

### 11 · Staging and acceptance

On staging, a user with limited access downloads the file from page two. Show the result to the owner. A significant behaviour change, uncertain compatibility or difficult rollback requires their decision.

We revisit acceptance against the diff. For a new error message we show the full screen with representative data at the affected widths and record the decision against the revision. A demonstration can run on an authorised staging environment while technical checks continue. Screenshots alone leave acceptance open.

`deliver-to` · `review-compatibility`

[↶ New requirements · 03](#step-03) · [↶ Rejected · 06](#step-06) · [Next → 12](#step-12)

## Release

### 12 · Release decision

Compare the source and target SHAs, merge method and resulting tree ID. Check that CI, review and acceptance still apply to what will ship. On NO-GO, pause release. Resolve the blocker within scope or escalate it to the owner.

`check-release`

[↶ Fix · 06](#step-06) · [↶ Recheck · 10](#step-10) · [↶ Owner decision · 11](#step-11) · [GO → 13](#step-13)

### 13 · Merge, deploy and verify

After GO, act within the agreed permissions. Record the merged SHA and the revision actually deployed. Repeat the download with safe data in production. Close the task against its acceptance criteria.

`Git` · `CI/CD` · `docs/workflows/`

[Next → 14](#step-14)

### 14 · Observation and feedback

Watch errors and generation time for large files. If a download times out, record the conditions and open a new request. Run an architecture audit only when explicitly requested.

`investigate` · `debug` · `architecture-audit`

[↶ New request · 01](#step-01)

<!-- lifecycle -->

## What changes after review

Suppose the access check on the main branch changes during review. The export returned exactly 24 rows on the earlier revision. After merging it might return 25, including the hidden one. Before release I inspect the resulting tree and repeat the affected checks. If the change touches what the owner accepted, I take that scenario back to them.

I report three facts separately. The build passed. The intended revision reached production. A user with limited access received exactly the rows they were allowed to see. Each claim needs its own evidence.

## Adopting the process

I start with a [repository audit](https://github.com/gertyhiler/project-harness/blob/main/audit.md). I put boundaries and links to instructions in `AGENTS.md`, keep skills and scripts in `.agents/`, and give the team and agents the same commands to run and verify changes.

For adoption and updates I use `ph start`, `ph inspect .` and `ph context .`. The team can then work from repository instructions without running PH. Priorities, environment access and release authority stay with the team.

[All stages and rules in Markdown](https://github.com/gertyhiler/project-harness/blob/main/docs/product-lifecycle.md)
