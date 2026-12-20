---
name: release-readiness
description: "Assess an exact software candidate for a named environment and rollout stage. Use for go/no-go evidence, migration and recovery checks, or a release handoff. Do not use a readiness request as permission to deploy, merge, or publish."
---

# Release readiness

## Identify what the evidence covers

Pin the reviewed source revision, artifact identifier or digest, target environment, configuration and flag state, and intended stage. Compare what was tested with what will be promoted. A green check from another build, fixture, environment, or stage is not a pass for this candidate. Recheck affected evidence if those inputs change; do not print secrets.

## Check the gates that matter

- Confirm provenance and the required approvals, tests, and deployment prerequisites for the exact artifact. Inspect migration drift and old/new version compatibility when relevant. If there is a data migration, require a checked recovery option that accounts for new writes, not just a backup name or the ability to revert code.
- Separate readiness and dependency checks from a representative workflow through the actual entry point. Include the authorized allow, denial, or failure cases relevant to the change. A healthy process does not prove a user operation works. Mark unrun or inaccessible evidence explicitly.
- Define the limited first stage, what to observe there, who can stop it, and what evidence permits the next stage. Use agreed thresholds and a defined observation window for relevant errors, latency, or product invariants. If those are missing, list the decision rather than inventing a threshold after seeing results.
- Verify what stop, disablement, rollback, or forward recovery can actually restore. If old code cannot read new state, name the recovery plan and its prerequisites. Keep planning and evidence checks within the authorized environment.

## Give a stage decision

Return the exact candidate and target, required gates with results and evidence, outstanding decisions with owners where known, and the stop or recovery conditions. Use **go for the named stage** only when its mandatory evidence is current; otherwise hold and state the shortest way to resolve the gap. Do not merge, start a rollout, apply migrations, change flags, or publish without separate authorization for that action and target.

**Example:** Staging passed a release, but the package selected for rollout has a different digest. Hold promotion until the exact artifact is validated. If a migration makes it impossible for the previous version to read new writes, require a verified recovery plan before starting a canary.
