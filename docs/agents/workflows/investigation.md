# Investigation

Start with the reported URL, locale, time, and expected behavior. For a live
issue, identify the published workflow run and SHA using the
[hosting entrypoint](access.md#hosting). Read the corresponding application
source, article metadata, and export configuration to locate the behavior.
Compare the live page with the relevant static export before attributing a
difference to application code or deployment.

Keep reproduction commands and sanitized logs under `.agents/work/`. Cite
the concrete URL, revision, or build log for each finding. Summarize the evidence,
remaining uncertainty, and possible follow-up using the
[tracker workflow](../issue-tracker.md).
