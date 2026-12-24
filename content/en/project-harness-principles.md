I have two questions for an agent that just finished a task. How did you know you delivered what was asked for? And what will the next developer have to change when the requirements shift again?

Tests and review results usually answer the first question. The second is harder. A table export can work perfectly even though the rule that determines who can see each row has already been copied into three places.

I collect practices that help answer both questions in [Project Harness](https://github.com/gertyhiler/project-harness). These are the principles I use to choose between several workable solutions.

## Who owns the decisions?

### 01. Project Ownership

_The project owns its architectural and engineering decisions._

I start with how the team works today. Who defines access rights? Where are the exceptions recorded? How do changes ship? When a template conflicts with an existing decision, I ask why. The team may have a good reason to distinguish viewing a record from downloading it.

### 02. Project Self-Sufficiency

_Once PH is in place, the project can operate on its own._

I test adoption with a clean checkout on a machine without PH. Can a newcomer find the rules, run the application and verify a change? If they need my conversation with the agent or my copy of the handbook, I missed a step.

### 03. Human & Agent Parity

_People and agents follow the same engineering practices._

When an agent says it verified a change, I want to repeat the check. We use the same entry points. For example, `make verify` runs static checks and tests, while `make build` produces the artifact. The team implements each command in its own stack.

### 04. Composability

_The project’s needs determine which tools work together._

Some required skills see little use. For example, the `architecture-audit` skill must be installed and runs only on explicit request. I add stack-specific skills where they apply. I check each skill’s version and origin and confirm the agent can find it in a fresh worktree.

## How does an agent find the right context?

### 05. Progressive Disclosure

_Context unfolds as the task calls for it._

I keep the facts an agent needs before its first action in the root `AGENTS.md`. These include the scope of the task, critical constraints and directions to the right document for a given situation. Each step says what to do and when to stop. Beside each link to more detailed guidance, I explain when to follow it. An agent starting at release must find every required check in the release instructions.

> **Why does the file have four rows?** Read the export rule, find the query and compare filtering with pagination. Answer with a reference to the code.

> **Fix the export.** Add the access rules and testing policy to that context. Reproduce the failure, fix it and verify the result.

> **Can we ship?** Open the release procedure. Check the revision, review and CI results, merge method and required approvals.

If every question makes the agent read all three sets of documents, I check the links and what the client loads automatically. A short entry document alone guarantees little.

### 06. Single Source of Truth

_Each piece of knowledge has one authoritative source._

I look up an architectural decision in its decision record, the export format in the specification and access to restricted rows in the domain documentation. The agent instructions can repeat the critical restriction briefly and link to the rule. When the policy changes, the team knows where to record it and which references to revisit.

### 07. Separation of Concerns

_Rules, workflows, knowledge and tools each serve a distinct purpose._

The team workflow identifies who accepts the export. Agent instructions specify which examples to show that person. A skill explains how to design a test. The test checks the file contents. A change of approver leaves the testing method intact.

### 08. Knowledge Persistence

_Decisions remain accessible beyond the agent’s conversation history._

After a discussion I record the decision, its rationale and its scope alongside the code. Temporary logs and local settings stay in ignored directories. The next agent should understand why the export covers every page even if it never sees the original conversation.

## How far can an agent go?

### 09. Least Privilege & Scope Control

_The agent gets only the permissions it needs and stays within the agreed scope._

Asked to find out why rows disappeared, an agent can identify the cause and show how to reproduce it. That completes the investigation. Applying a fix requires authority to edit. When several agents contribute, the lead remains responsible for the combined result and scope.

### 10. Risk-Based Autonomy

_Risk determines how far the agent can proceed independently._

Renaming a column and widening access to data can each take one line of code. An agent can finish the agreed work on a reversible label change independently. For the second change, I show the owner who would see additional data and wait for a decision. A downloaded file is hard to recall.

The team records which actions it authorises in advance and what evidence each one needs in its delivery policy. If fixing the heading turns out to require a change to access rights, the agent reassesses the risk before proceeding.

**Publish early, update continuously.** When I request implementation, the agent can by default create a task branch, commit, push and open a draft PR or MR. Project and user restrictions take precedence. Merge and release require separate authority. The agent commits the first self-contained result as soon as it passes the required checks. A colleague can then pick up the work before the whole task is complete. If a step is blocked, the agent continues independent work and resolves the cause within its authority.

### 11. Isolation & Reproducibility

_Changes are isolated and the environment can be reproduced._

I prepare a separate worktree with dependencies from its own lockfile. I record the starting revision and test data. This lets me run the same action on the old and new versions side by side and see what changed in the file.

## How do we know a change is ready?

### 12. Behavioral Verification

_Verify the system’s observable behaviour._

I name the failure the test should catch. The table has 24 permitted rows across two pages and one hidden by access rules. Even a file with exactly 24 rows could include one forbidden record in place of a permitted one. So the test compares the actual IDs.

### 13. Mechanical Enforcement

_Encode verifiable rules in tools._

I put unambiguous rules into tools. Related tests run before a push and CI runs the full required suite. If a required test cannot run, the push stops. The error message should tell the developer how to restore the check.

### 14. Independent Review

_A separate reviewer independently checks the result._

The author tested the download button. A reviewer takes the same revision and checks what happens when a request bypasses the UI. Each material finding needs a trigger and a consequence. After a fix I record what was checked again and what remains outside the review.

I give reviewers the agreed limits and any accepted risks, including where they apply. A reviewer can reproduce a sorting bug on both the base and the candidate. That gives me a useful finding. It takes a separate decision to add a sorting fix to the export task.

### 15. Integration Candidate Verification

_Verify the actual result of integrating the change._

Access rules changed on the main branch during review. The green branch build reflects earlier conditions. Before release I check both revisions, the merge method and the resulting file tree. I rerun affected checks and return to the owner if the scenario they accepted has changed.

### 16. Evidence-Based Delivery

_Each delivery stage requires its own evidence._

A build record shows which checks passed. A deployment record identifies the version running in production. Repeating the export with safe data shows how that version behaves. I report the release decision, merge, deployment and actual acceptance separately.

## What happens after the tenth change?

### 17. Simplicity & Locality of Change

_A simple design keeps changes local to the owner of the behaviour._

I ask who owns a decision and how many places will need editing when it changes. Similar formatting in two reports may evolve for different reasons. Keeping each format local can be simpler. I extract a shared function when the consumers genuinely share a rule.

### 18. Architectural Integrity

_Prevent, detect and correct architectural degradation._

Suppose large exports now need to run in the background. An agent finds a working example and copies the access check into the queue worker. Both paths work correctly at release.

> **Before the change.** The table and the regular export use one rule to select permitted rows.

> **After the change.** Background exports have their own copy. Restricting a new category of records now requires someone to remember both places.

> **After the fix.** Both export paths consult the same owner of the rule. Tests exercise each path separately.

First I check whether the requirements really match. A background export might need the permissions in effect when the job was queued. That distinction needs a decision before we combine the code.

During a normal task an agent can simplify the solution within scope. If the problem keeps appearing across modules, I request a separate architecture audit. I compare several real changes against the rules in force at the time. I distinguish new regressions from inherited debt, unfinished migrations and deliberate exceptions.

The audit ends with a discussion. A systemic fix requires the owner’s decision. After an agreed change I exercise both paths again and check whether the rule still needs a second edit elsewhere. That shows exactly what became easier to maintain.

Before copying a worker I check which module owns access decisions today. A migration may have left an old worker in place for archived files only. I follow the current contract and test that the existing download still works.

### 19. Continuous Evolution

_The harness evolves with the project._

If agents repeatedly miss the background export, I investigate how they discover consumers of the rule. The module map may be stale or the instructions may lead only to the UI. I correct the source, update related descriptions and follow the same route from a fresh session.

### 20. Empirical Validation

_Evaluate engineering practices through experiments._

Did the new map help? I take the revision before the fix and give independent sessions the same task without revealing the answer. I keep the model, tools, permissions and data constant and change only the map. I check whether agents found both paths, how often they needed help and what they missed.

One successful pair of runs tells me little. I repeat the comparison across several tasks and record the variation. If an agent finishes faster but misses a data leak, I reject that “improvement”.

[Principles and references in the PH handbook](https://github.com/gertyhiler/project-harness/blob/main/docs/principles.md)
