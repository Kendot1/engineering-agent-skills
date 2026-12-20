---
name: operability-observability
description: Design or verify telemetry, health checks, and operator signals for a web service or background job. Use when operators need to tell whether a critical flow is working and what to do when it is not; use systematic debugging to investigate a specific active failure.
---

# Operability and observability

## Start with an operational question

Trace one critical operation from its real entry point to durable success. Decide which signal would distinguish success, expected denial, degradation, and failure. An accepted job is not a finished job: for an asynchronous path, measure completion and the age of the oldest work, not just requests accepted or queue length. Count user-visible outcomes before adding instrumentation for individual function calls.

Keep liveness independent of slow or optional dependencies when a dependency outage would otherwise cause pointless restarts. Readiness answers whether this instance should receive traffic; bound any checks it needs. Test a representative operation separately. Return only the probe status callers need, not configuration or dependency details.

## Record enough to act without exposing users

- Use the project's existing telemetry path. Set a small structured field allowlist for operation or route template, bounded outcome or reason code, duration, relevant dependency, and release/environment marker. Keep opaque correlation IDs in protected logs or traces, not metric dimensions. Don't record raw URLs, request bodies, auth headers, session identifiers, private records, or unsanitized upstream errors.
- For each proposed alert, state the user impact, signal, measurement window, missing-data behavior, and response owner and first safe check. Use an agreed objective or measured baseline to justify a threshold; report unmeasured or unknown instead of calling no data healthy. A transient retry or expected denial is not automatically page-worthy.

## Demonstrate the signal

Use authorized local or isolated fixtures to exercise success, a representative dependency failure, and recovery. Inspect the actual emitted records or counter changes. Check that a fake secret stays out of both the success and failure output. If an alert is in scope, replay enough synthetic evidence to show it would fire and clear. A probe response or mock sink does not prove live collection or notification routing.

Report which signal supports which operator action and which parts remain unverified. Use release readiness to judge a promotion; instrumentation work does not authorize a deployment, live probe, monitoring configuration change, or page.

**Example:** An export endpoint returns 202 while the worker is stalled. A passing health probe cannot show users received files. Check stalled job age and failed completions, then give the operator a read-only queue check.
