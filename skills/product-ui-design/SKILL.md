---
name: product-ui-design
description: "Set or critique the visual direction of a web screen before implementation. Use for layout hierarchy, product-specific copy, responsive composition, and avoiding generic generated UI; use accessibility review for detailed audit."
---

# Product UI design

## Ground the visual direction

Read the user journey and the project's closest tokens, components, and shipped screens. State one sentence about who is on the screen, what they need to do, and what information makes that action trustworthy. If there is no established visual system, choose a small set of typography, spacing, and color roles; avoid adding a library to manufacture an aesthetic.

Show the proposed hierarchy before polishing: first actionable information, one visibly primary action when the task calls for one, and the supporting material. Describe how that hierarchy survives narrow widths and longer real copy. Use representative fictional content rather than placeholders or impressive-looking numbers. For a new screen, identify one concrete detail that belongs to this product (for example, a pickup deadline beside the claim button), not a decorative motif that could fit any app.

## Remove what has no job

- Repeated cards, gradients, glass, badges, icons or rounded pills are not automatically wrong. Keep one only if it groups meaningful content, encodes a real state, or makes the next action clearer. Prefer a plain list over a card grid when scanning records is the main job.
- Use task-specific labels and short copy; replace vague calls like “Get started” when a precise label helps. Never invent testimonials, usage numbers, capabilities or success messages. Use working destinations and clarify deliberately unavailable prototype actions.
- Design the meaningful states: what the person sees and can do while loading, when nothing exists, when access is denied, on failure, and after success where relevant. Distinguish a true empty result from a failed request; make recovery visible without duplicating a destructive action.
- Name what stays constant between screens and use existing components where they support the experience. Treat additional decoration or animation as a choice to justify, not as the default finishing pass.

## Review the rendered design

Check the actual entry point with representative short and long content at a narrow and wide viewport, and at least one non-happy state. Inspect any image or screenshot before citing it. Check what draws attention first, whether the action and recovery path make sense, and whether spacing, wraps, and alignment hold. Use the frontend and accessibility checks for keyboard, focus, contrast, reflow, and motion; don't infer them from a mockup.

Report the route and state, what you observed, the smallest useful improvements, and the next verification. Mark visual review unverified if you could not render the screen, and distinguish a cohesive design from release readiness.
