---
name: feature-planning
description: "Turn a feature request into a reviewable plan with user outcomes, non-goals, acceptance criteria, and ordered delivery slices. Use when behavior or scope is unsettled, not to choose system architecture or start implementation."
---

# Feature planning

## Define the change

Name the user, the situation, and what they should be able to accomplish that they cannot do today. Check the current entry point, relevant requirements, and prior decisions. Separate agreed outcomes from a suggested interface. Record non-goals and behavior that must remain unchanged. If sources disagree about audience, authority, or expected results, surface that decision rather than treating a guess as a requirement.

## Make acceptance and sequencing concrete

- For each required outcome, describe an actor, starting state, action, and observable result. Include denial, no-change, or recovery cases where they protect the outcome. Specify where evidence must be observed; a button appearing is not proof that a restricted operation is enforced.
- Pick the smallest slice that completes a useful workflow from entry point to outcome. Defer optional audiences, channels, and settings. Split by usable outcomes or a genuine evidence gate, not by a list of components.
- Name dependencies and what proves each is ready. Keep blocked implementation separate from permitted work such as refining acceptance cases or planning a synthetic fixture. Carry forward existing review and rollout gates rather than treating draft approval as permission to act.

## Hand off the plan

Provide the outcome, in-scope behavior, non-goals, first slice, acceptance cases, and unresolved decisions or dependencies. Indicate what has been agreed and what is proposed. Do not invent measurements or mark planned checks as passed.

**Example:** For self-service equipment reservations, start with an eligible member choosing an available item and seeing the persisted booking. Two competing reservations for the same slot must not both succeed; a failed save must not show a booking. Defer reminders and cancellations. Confirm the existing eligibility and availability rules before implementing.
