---
name: developer-documentation
description: Create or update developer-facing setup guides, interface contracts, and runbooks. Use when a reader needs accurate steps or examples they can reproduce; use spec-driven delivery to decide requirements or track acceptance.
---

# Developer documentation

## Anchor the change in the repository

Name the reader and what they should be able to do. Inspect the actual entry point, configuration schema, version files, scripts, tests, or implementation for the revision you are documenting. If code and prose disagree, show the mismatch rather than rewriting the docs around an unapproved assumption. Update the maintained page and cross-link it instead of repeating instructions that will drift.

## Make the next action reproducible

- For setup, give the supported tool versions, required services or fixture, working directory and shell when they affect the command, and the team's actual install and check commands. State what success looks like. Explain required versus optional configuration by variable name and scope; use clearly fake values, never credentials, private endpoint URLs, customer identifiers, or copied records.
- For a contract example, use the same input and output shapes as the handler or test. Record the distinctions callers rely on, such as omitted versus null, an allowed caller versus a denied caller, or whether a retry repeats a side effect. Don't claim that a mock represents an active environment or that an implemented route is deployed.
- For a runbook, connect each symptom to a read-only check, the expected result, and the next step if it differs. Separate observation from steps that require access, cause writes, or affect customers. If recovery is described, say what confirms it works and when to stop and ask the responsible operator.

## Check the instructions as a reader would

Verify commands and sample requests from the stated entry point in a clean or isolated authorized environment with synthetic data. Keep inspection, local setup, and state-changing steps distinct. Check links, paths, code fences, and configuration names against the current revision. Mark anything you couldn't run, its prerequisite, and what evidence would resolve it. Don't publish private material or execute a deployment or migration to verify a draft.

**Example:** A cleanup runbook has a preview and a delete command. Make the preview stand alone with its expected count and stopping rule. Put deletion in a separate, authorized step rather than presenting both commands as one block to paste.
