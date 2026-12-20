---
name: frontend-implementation
description: >
  Implement or repair a user-facing web interface, including pages, forms,
  responsive layouts, and interaction states. Use when the work changes how
  someone sees or operates the app, not for backend-only changes.
---

# Frontend implementation

## Find the user’s entry point

- Start at the route, component, or embedded surface the person actually uses. Read the nearest project guidance and inspect the existing design tokens, components, state owner, and related tests. For a bug, distinguish what you observed from what you infer.
- Translate the request into a visible outcome and its important edge states. Identify what must remain unchanged, such as navigation destinations, permissions, data collection, or an existing workflow. Trace each changed control to a real destination or action. Omit unfinished controls from shipped UI; label unavailable actions in prototypes.

## Implement the smallest coherent change

- Use the project’s typography, spacing, and component patterns where they fit. Organize the screen around its current task. Prefer links for navigation, buttons for actions, and native form or disclosure controls before building custom interaction.
- Keep controls named and operable by keyboard. Associate errors with their fields. Give pending, empty, failure, and success states distinct feedback. In an asynchronous flow, prevent accidental repeat actions and avoid applying an old result to the wrong screen or record. Show success only when the app knows the intended action completed.
- Design for the space the content actually gets. Check narrow widths, longer copy, zoom, and scrollbar space where they matter. Let content wrap rather than hide overflow. Keep focus visible and predictable, use more than color to signal a state, and respect reduced-motion preferences.

## Verify the user’s journey

- Add a focused regression for a defect where feasible and run the project’s relevant checks. In a real browser, exercise the actual entry point and the changed control, including keyboard activation, focus before and after, and the resulting visible state. Inspect the rendered layout at a narrow and a wide viewport, including a failure or empty state when applicable.
- Inspect any screenshots before citing them. Use synthetic content for evidence; do not capture private data or credentials. A component test can verify logic and semantics, but not real reflow, physical-device behavior, or a screen reader.
- Report the behavior verified, the environment and checks used, and anything you could not observe. Leave unrelated redesigns, new services, and rollout outside the change.
