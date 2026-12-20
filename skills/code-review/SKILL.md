---
name: code-review
description: "Review a proposed code change for introduced bugs, broken contracts, or consequential missing tests. Use for a patch or pull request review, not to implement fixes, publish review comments, or conduct adversarial testing."
---

# Code review

## Pin the scope

Identify the base and candidate being reviewed, or name the exact local diff. Read the relevant contract, caller, and nearby tests before judging an isolated hunk. Do not assume an existing flaw is introduced; include it as a change finding only if the patch makes it newly reachable or worsens it.

## Check the consequence

- Follow changed behavior to observable output or state. Look at ownership, error branches, concurrent operations, and version skew only where the change can affect them.
- Try to disprove each candidate finding. Check for a caller invariant, validation, feature gate, or earlier behavior that makes the scenario impossible or unchanged. A comment or mock that assumes the invariant is not proof that production enforces it.
- Use focused, authorized contract checks with synthetic fixtures where useful. Report what actually ran, on which revision, and at what boundary. A mock or passing CI badge is not evidence of a different environment. If a key assumption remains unverified, present a question or coverage gap rather than a confirmed defect.
- Keep security review defensive: inspect permission checks and recommend fixes or ordinary allow/deny tests. Do not develop or reproduce exploits, probe live systems, or expose secrets. Do not edit code, install dependencies, post an approval, push, or merge solely because a review was requested.

## Report

Put substantiated findings first, ordered by impact. For each, give the changed location, reachable condition, concrete consequence, and a proportionate fix or regression check. Separate findings from questions, pre-existing issues, and tests not run. If there are no findings, say so and record important limits. Do not turn unsupported suspicions or preferences into blockers.

**Example:** A list is sorted by time and ID, but a new cursor stores only the time and the next page requires an earlier time. Two rows sharing the boundary time cause the second row to be skipped. Point to the changed paging predicate, recommend a cursor that matches the sort keys, and check equal-time rows across a page boundary.
