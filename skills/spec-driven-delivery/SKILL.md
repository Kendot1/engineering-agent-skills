---
name: spec-driven-delivery
description: "Connect approved web feature requirements to an implementation plan, runnable tasks, and candidate acceptance. Use when a change spans delivery stages, not for a standalone design, test, or review."
---

# Spec-driven delivery

Keep the requirement, implementation, and evidence connected as the feature changes. Use the project's existing spec and task conventions. A small feature can use one document or pull request checklist; do not add a planning framework just to get separate files.

## Establish the baseline

- Find the approved scope, decisions, and current behavior. Keep proposed changes and unanswered decisions separate from requirements. If two sources disagree, treat only the affected work as blocked and continue independent work within scope. Use feature planning to settle behavior and architecture planning to settle material design choices.
- Give each required outcome or acceptance case a stable reference. Describe what an actor can observe and the boundary that must prove it. Include an important denial or failure where success alone would miss a broken contract. For material UI work, record a visible quality criterion tied to the task, such as keeping the primary action reachable at narrow widths.

## Link the plan and tasks

- Map each acceptance reference to the smallest end-to-end slice that proves it. For each task, record its acceptance references, prerequisite, change, and specific check. A dependency names what must be true, not just who is working on it.
- Check the map in both directions: every required case has an owner or task and a check, and every planned behavior change serves a requirement. Record enabling work under its dependent slice rather than inventing a new product requirement.
- When behavior, scope, or a prerequisite changes, update the affected spec, plan, tasks, and checks together. Keep reviewer sign-off with its owner. Do not weaken an assertion or silently count a missing requirement as deferred.

## Decide what is ready

- Record evidence beside the acceptance reference: exact revision or artifact, test boundary and environment, and observed result. A checked-off task means work was done, not that the outcome passed. Label what was mocked, failed, blocked, or unrun; an approved deferral is still unpassed.
- Route verification to the appropriate skills. For changed task-critical UI, look for a rendered path that proves the visible criterion; a build or a design screenshot is not that check. For changed permissions, persistence, or integration, require evidence at the boundary that enforces the outcome.
- Reconcile the map with the named release stage and its required gates. Recheck impacted evidence when the candidate or relevant configuration changes. Give a go recommendation only when mandatory results are current; otherwise give the shortest path to clear the hold. Readiness does not authorize merge or deployment.

**Example:** `A04a` requires a manager to archive an item and still see it archived after reload; `A04b` requires a viewer's attempt to leave the item unchanged. Link both to the archive slice and give the server and browser tasks their own checks. A passing browser test with a fake permission service covers the visible journey, not the pending staging enforcement gate. Report those results separately.
