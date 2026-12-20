---
name: database-change
description: Design or verify schema, constraint, index, data backfill, query, or database access-policy changes when ordering, compatibility, locks, workload, or rollback matter. Use backend-implementation for handler logic without a database change.
---

# Database change

## Establish the real starting point

Read the migration history and verify the engine/version, relevant constraints, indexes, callers, and roles. Identify the exact target and affected rows before proposing a mutation. Exercise new rules against both valid and violating synthetic states; estimate production cost from approved metadata rather than assuming a small test predicts locking or duration. Do not rewrite an applied migration to fix a new problem.

Before recommending application, verify target-data preconditions separately. Use current, approved aggregate evidence for the named target or a separately authorized bounded read-only preflight; avoid exporting records. Check scope, freshness and intervening writes that could invalidate the result. A fixture can prove rejection of a duplicate, not that the target contains no duplicates. Mark missing or stale target evidence unverified, not zero violations.

## Design for the transition

- Prefer an additive change that old and new application versions can both tolerate. For a rolling release, separate adding the structure, updating writers/readers, filling and verifying existing rows, and removing old structures. Keep one clear source of truth until all writers are compatible. Contract only after measuring that the old path is unused.
- Use a single transaction when the engine supports the operation and its lock and rollback costs are acceptable. For large rewrites, choose bounded, restartable batches with a stable indexed order and durable progress. Make retries conditional on the row still needing the change; reconcile concurrent writes and confirm no qualifying rows remain. A finished cursor alone does not prove completeness.
- Check engine-specific DDL locking and whether index or constraint work can be staged. Define an acceptable lock or runtime budget and a stopping point. An execution-plan command that actually runs its statement can mutate data; use a non-executing plan or an approved disposable target.

## Prove recovery before applying

Distinguish aborting uncommitted work, rolling back application code, and recovering already committed data. State the last safe rollback point and what forward repair or verified restore would be needed after it. Do not assume a down migration can recreate lost data. Stop before an irreversible or hosted action that lacks authorization.

Validate on an isolated database with the relevant engine, ordinary roles, and synthetic fixtures when authorized. Exercise a representative existing state, failure/restart, and mixed-version writes or access-policy denials when relevant. Verify counts, constraints, and affected scope after each phase. For query changes, compare the relevant plans and workload indicators; label locking, recovery, and scale assumptions that were not measured.
