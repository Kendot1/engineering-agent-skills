---
name: end-to-end-testing
description: >
  Design and run authorized functional smoke, regression, or acceptance tests
  through an application's real entry point. Use for user journeys and reliable
  release evidence, not vulnerability reproduction or offensive automation.
---

# End-to-end testing

## Set the boundary and the oracle

- Identify the exact candidate and the authorized test environment before starting services or entering data. Use the existing runner. Start with the shortest valuable journey and define what the user will see when it works. Use a lower-level test for logic a full journey would not verify better.
- Seed synthetic data in isolated, uniquely identified fixtures. Use fresh browser contexts and keep harmless test writes within the fixture scope. In a fake-provider run, refuse unexpected outbound traffic. Do not reuse a real account, mail delivery, production data, destructive operation, or shared database reset as a test shortcut.
- Exercise normal product behavior only. This skill does not cover exploit development, vulnerability reproduction, intrusion, or automated offensive workflows.

## Test what a person can do

- Enter through the actual app route. Locate controls by accessible role and name or another stable user-facing contract. Drive the real action and assert the resulting visible state or read it back through a normal app surface. A matching request or status code alone is not sufficient evidence of the user's outcome.
- Wait for meaningful conditions with bounded timeouts, not arbitrary sleeps. Make failure and delayed-response cases deterministic using the test fixture. Check one useful negative path as well as success when it changes what the user should see or do.
- For UI-critical paths, verify keyboard activation and focus, and inspect a narrow and a wide viewport when layout matters. Capture only safe synthetic evidence. Label mocked boundaries: a real browser using a fake provider verifies the browser-to-fixture journey, not the provider.

## Diagnose, clean up, and report

- Preserve the first failure. Use a trace, console error, or controlled repeat to distinguish a product failure, invalid fixture, and unstable environment. A passing retry does not erase flakiness. Do not loosen a meaningful assertion or extend waits merely to make a test green.
- In cleanup that runs even after failure, close test contexts, stop only owned services, and delete only this run's synthetic records or scratch output. Verify shutdown when a listener was started. Keep only permitted, sanitized evidence.
- Report the tested candidate, environment or browser, command, case outcomes, mocked boundaries, and gaps. Keep real-browser evidence separate from simulations and distinguish failed, blocked, and not run.
