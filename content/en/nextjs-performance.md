## Context

When HornyBox moved from an external team to in-house development, I audited the application and drew up a refactoring plan. One goal was to keep the site responsive under load. As traffic increased, the homepage slowed down, then requests began timing out or connections dropped.

## What we changed

We first restored incremental static regeneration (ISR) in Next.js. We then set up Redis to cache content and catalog data so the site could reuse it and call external services less often. I built a Node.js proxy in front of Next.js to reuse completed server-rendered responses. We scaled the application to 11 replicas.

We made these changes as part of the same performance effort. After each stage, we increased traffic in k6 until the homepage stopped responding reliably.

## What k6 showed

- **Before the changes.** The homepage took around 4 seconds to respond. The site stopped loading at around 200 requests per second.
- **After the changes.** The first response took around 700 ms and repeat responses around 200 ms. In the final k6 run, the homepage handled around 3,000 requests per second. The site was still usable, with occasional timeouts.

These figures describe the homepage under load in the final test configuration. These tests did not measure API throughput.

## Verification and operations

Alongside the performance work, I set up CI/CD, feature flags, error tracking in Sentry, and logging in Loki. I used unit and integration tests to check changes.
