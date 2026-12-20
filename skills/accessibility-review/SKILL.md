---
name: accessibility-review
description: >
  Review accessibility barriers in a web page or user journey. Use for keyboard
  and focus, accessible names and feedback, zoom and reflow, contrast, or reduced
  motion. Report bounded evidence rather than certifying compliance.
---

# Accessibility review

## Pick a task to follow

- Name the entry point, the user's goal, and the states worth checking. Review the controls on that path rather than scoring the whole product from one screen. Use a permitted test environment with synthetic data.
- Read the rendered structure or source to identify likely barriers: misplaced headings or landmarks, missing names and label relationships, or status, errors, and state conveyed only visually. Treat source and automated checks as leads when the result depends on runtime behavior.

## Exercise the rendered experience

- Start with the keyboard. Follow the actual tab order forward and backward, check that the focused item is visible and unobscured, and activate controls with their expected keys. Where the interface opens a dialog or changes views, check where focus goes, whether it reaches the intended controls, and where it returns when the interaction ends.
- Inspect the page at representative narrow and wide sizes and with enlarged text or browser zoom. Record the method and dimensions. Look for clipped text or controls, unwanted horizontal scrolling in ordinary content, and changes that make the main task harder to reach.
- Measure contrast for the text and controls at issue, including the rendered focus indicator against the adjacent surface. Account for opacity or varying backgrounds when relevant. Say which pairs and criterion were checked. Toggle reduced motion and verify the same task and feedback remain available.
- For dynamic errors and state changes, verify names, relationships and exposed feedback in the rendered accessibility tree. Only report what a screen reader actually announces if you tested with one; record the browser and assistive technology used.

## Make findings actionable

For each barrier, give the affected task, exact steps, observed and expected behavior, and a practical correction and retest. Label whether the evidence came from source inspection, a real browser, or assistive technology, and list important states and device conditions not examined. Prioritize problems that prevent task completion. A screenshot, automated score, or selected checks do not establish accessibility conformance.
