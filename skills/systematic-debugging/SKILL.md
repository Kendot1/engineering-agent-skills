---
name: systematic-debugging
description: >
  Diagnose unexpected software behavior, failing tests, or build and runtime
  regressions using observable evidence. Use to reproduce an ordinary defect,
  isolate its cause, and verify a bounded fix, not for exploit work.
---

# Systematic debugging

## Establish the failure

- State the operation, expected result, actual result, and exact candidate or environment. Inspect the closest reliable evidence first. Note whether the failure is consistent, intermittent, or unconfirmed.
- Reproduce ordinary behavior with the smallest authorized local or isolated fixture that still fails. Confirm that the fixture represents the relevant boundary; a mock does not establish what a live dependency did. In production, limit investigation to authorized read-only evidence; do not mutate settings, records, or services. Do not develop or reproduce exploits, intrude into cloud systems, or bypass controls.

## Separate competing explanations

- Compare the failing path with one working or previously known-good path. Trace inputs and outputs across the relevant boundaries and locate the first incorrect state, not just the last error.
- For each plausible explanation, decide what observation would make it less likely. Run the least invasive check that distinguishes it from alternatives, varying one factor at a time. Record observations separately from interpretations. Prefer short-lived instrumentation in the isolated fixture, using status, timing, or shape without logging secrets or personal data.
- Avoid repeatedly running the same unsuccessful check without a reason to expect new evidence. If the needed boundary cannot be observed safely, state what is blocked and what evidence would resolve it; do not turn an inference into a confirmed cause.

## Fix the violated contract and verify it

- Change the smallest part responsible for the observed failure. Preserve existing behavior that still works; do not mask the symptom with a blanket catch, longer waits, or weakened assertions.
- When feasible, make the focused regression fail first, then pass with the change. Verify the original operation and the closest unaffected case. Remove temporary probes or fixtures that are not needed by the regression.
- Report the causal evidence, scoped change, checks actually run, remaining uncertainty, and any step that needs different authorization.
