---
name: end-to-end-testing
description: >
  Design and run authorized functional smoke, regression, or acceptance tests
  through an application's real entry point. Use for user journeys and reliable
  release evidence, not vulnerability reproduction or offensive automation.
---

# End-to-end testing

## Set the boundary and the oracle

- Before starting services or using data, identify the exact candidate and authorized environment. Use the existing runner. Pick the shortest journey that proves the outcome; use a lower-level test when it proves the same thing.
- Before sign-in or writes, verify the intended build and fixture routing through the actual browser origin. For reused servers or proxies, check both with markers or equivalent routing evidence. A healthy port alone is not proof.
- Seed isolated, uniquely identified synthetic fixtures and fresh browser contexts. Verify the intended test account and target before writes. For authorized deletion, check the intended disposable record and an unrelated synthetic control. Don't use real accounts, real recipients, production data, or a shared database reset as shortcuts.
- In fake-provider tests, check dependency targets and block unexpected outbound calls from every participating process. A browser mock doesn't constrain the server or worker. If you cannot verify isolation, mark the case blocked instead of using a live integration.
- Exercise normal product behavior only. This skill does not cover exploit development, vulnerability reproduction, intrusion, or automated offensive workflows.

## Test what a person can do

- Enter through the real route. Locate controls by accessible role and name or a stable user-facing contract. Drive the action and assert what visibly changes. If you claim persistence, reload or return through the normal app and verify the saved state. A toast or successful request does not prove persistence.
- Wait for meaningful conditions with bounded timeouts, not sleeps. Use fixtures for deterministic failures or delays. Check a useful negative path when it changes what the person sees or does.
- Verify keyboard activation and focus on critical paths; inspect narrow and wide viewports when layout matters. Capture only safe synthetic evidence. A real browser using a fake provider proves the browser-to-fixture journey, not provider behavior.

## Diagnose, clean up, and report

- Preserve the first failure. Use a trace, console error, or controlled repeat to distinguish a product failure, bad fixture, and unstable environment. A passing retry does not erase flakiness. Don't loosen assertions or extend waits just to make tests green.
- Even after failure, close test contexts, stop only owned services, and delete only this run's synthetic records or scratch output. Verify listener shutdown. Keep only permitted, sanitized evidence.
- Report the candidate, environment or browser, command, outcomes, and mocked boundaries. Separate real-browser evidence from simulations, and distinguish failed, blocked, and unrun cases.
