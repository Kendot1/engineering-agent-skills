---
name: backend-implementation
description: Implement or repair server-side endpoints, service methods, webhooks, and job handlers when request contracts, authorization, state transitions, or retries affect behavior. Use database-change for schema and data migrations.
---

# Backend implementation

## Locate the contract

Trace the existing entry point through its callers, authorization, state changes, and response. Preserve behavior outside the requested change. For an existing interface, check omitted versus null fields, stable errors, and old clients before changing defaults. Use the existing handler and storage unless the contract requires a change. Add a layer only to enforce a real boundary or remove repetition that already exists.

## Enforce the decision where it matters

- Bind the actor and scope to trusted server context. A submitted resource ID can identify the target, not confer ownership. Check the specific action on the specific resource; apply the established disclosure policy so a denial does not confirm the existence of private data. When a required authority cannot be established, keep the affected action closed.
- Validate input at ingress and explicitly choose response fields where internal state must stay private. Client-side gating is not enforcement. Avoid putting credentials, raw upstream errors, or private records in responses or logs.
- If concurrent writes can invalidate a check, enforce the invariant in the write boundary using the appropriate transaction, constraint, or conditional update. For a retryable mutation, use the existing idempotency contract or define one deliberately: scope a key to its owner and operation, and distinguish a repeat of the same request from changed intent.

## Handle partial results explicitly

Keep coupled writes atomic when the storage layer supports it. Do not assume a transaction rolls back a remote side effect. For required delivery after a commit, prefer the existing durable handoff mechanism and use a stable delivery identity; distinguish committed, queued, and delivered. After an ambiguous timeout, consult durable state before repeating a write or claiming success.

Verify through the actual handler with isolated fixtures. In addition to the intended path, choose tests that exercise the change's boundary: invalid input, denied caller, stale state or concurrent retry, and failure before or after commit where applicable. Check effects as well as the response. Report any live integration, race, or recovery path that was not exercised.
