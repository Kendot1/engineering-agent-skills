---
name: architecture-planning
description: "Plan a material software change when boundaries, compatibility, data ownership, or rollout need a decision. Use for a design proposal or decision record, not a contained edit with an agreed implementation."
---

# Architecture planning

## Establish the decision

State the outcome, the decision to make, and which constraints are mandatory. Keep unrelated improvements out of the proposal. Separate what is known, what is assumed, and what still needs a decision.

Trace one affected operation through the current entry point, callers, and state owner. Use executable behavior, contracts, schema, or configuration to check the design notes. Cite the evidence that matters. A code path does not prove which version or flag is active in a deployed environment.

## Choose and de-risk an approach

- Compare the smallest viable change with a credible alternative when the choice matters. Explain the tradeoff that decides it, what would reverse the recommendation, and what can stay unchanged.
- Describe what crosses each changed boundary and who validates it, owns the state, and handles failure. Keep one source of truth unless the plan explains how temporary copies reconcile and when they go away.
- When data, wire formats, or deployments may overlap, account for both old and new readers and writers. Order the changes so each intermediate state is usable. Define the evidence that permits cutover and retirement. If reverting code would not undo data changes, describe the recovery path instead of promising rollback.
- If an unknown could change the decision, propose the smallest authorized check that resolves it. Name the distinguishing observation and mark the decision conditional until it is observed.

## Return a decision record

Include the recommendation and why, the affected contracts and boundaries, the ordered changes and prerequisites, and acceptance evidence for the riskiest behavior. Distinguish plans from verified results. Call out decisions requiring approval; a design request does not authorize edits, migrations, provisioning, or deployment.

**Example:** A new column is requested for a schedule export. An existing importer test requires the exact header order, but deployed importer versions are unknown. Keep the old export contract and propose a versioned one. Check both reader contracts and inventory active consumers before retiring the old export. Do not assume a new column is backward-compatible just because existing values look unchanged.
