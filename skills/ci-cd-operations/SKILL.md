---
name: ci-cd-operations
description: >-
  Design, implement, or repair CI/CD workflows when triggers, required checks,
  reproducible builds, artifact promotion, or rollback automation need work.
  Use release-readiness for the decision to ship a candidate, not to change its pipeline.
---

# CI/CD operations

## Map the workflow people rely on

Trace the relevant events, branch or merge references, required check identities, artifacts, and protected environments. Check repository rules as well as workflow files where available. A pull request head, a merge candidate, and a later push can exercise different inputs. If a change renames or splits a required job, plan the rule transition explicitly; an unexpectedly missing or skipped check is not evidence of success. Preserve required coverage when changing filters. Treat an incomplete change classification as unverified, not as grounds to skip a required suite.

## Make verification and promotion reproducible

- Make the runner, tool versions, locked install, and working directory reproducible on a cold cache. Keep untrusted checks unprivileged. Do not execute their scripts or restore their writable caches in credentialed jobs, or promote artifacts they produced.
- Build once in the authorized producer workflow. Bind gates and promotion to its source revision, run, and immutable artifact digest. Reject an unexpected producer, wrong digest, stale run, or missing gate; do not rebuild after verification.
- Define concurrency per environment so older runs cannot supersede a newer authorized promotion. Retrying an ambiguous operation requires checking its recorded state first. Design recovery around a known previous immutable artifact and compatible configuration and data. If state has changed irreversibly, document the forward repair or restore mechanism instead of promising that a code rollback is enough.

## Exercise the workflow without releasing

Check config and relevant trigger paths, including a fresh run, a failing gate, and a stale or interrupted run where applicable. Exercise promotion and recovery logic with isolated artifacts or a dry run, and label what that evidence cannot prove. Report the exact checks that ran and any branch-rule, credential, or recovery gaps. Do not bypass required checks. Changing a protection or deploying requires separate authorization for the exact target; this skill never grants it.
