---
name: defensive-security-review
description: Review owned application code and configuration for missing authorization, unsafe data handling, secret exposures, and release guardrails. Use for defensive review or remediation of a concrete change, not offensive testing or vulnerability reproduction.
---

# Defensive security review

Start with the changed files, the intended audience, and the allowed operations. Identify what data or action crosses each trust boundary. For any claimed control, find where it is enforced; a hidden button, client flag, or expired demo session is not evidence of server enforcement.

1. Trace caller identity, resource ownership and role checks from entry point to data access. Compare read and write boundaries, including background jobs, alternate endpoints, and direct data access.
2. Check trust in request fields and stored metadata, validation and output encoding, session handling, shared cache behavior, and sensitive information in logs, analytics, URLs or errors. Look for missing denial paths and ambiguous outcomes after timeouts.
3. Verify using authorized source inspection and ordinary functional assertions with synthetic identities. Confirm an allowed owner can do the task and other ordinary roles cannot. Report only status, counts, or sanitized identifiers. Do not construct exploits, reproduce vulnerabilities, or test live third-party targets.
4. Recommend the smallest enforceable fix and a regression test. Do not change permissions, rotate credentials, touch production, or send disclosures without separate authorization. If a secret is visible, do not repeat it; name the affected storage surface and recommend containment.

Return only substantiated findings first, ordered by impact: file and line, affected boundary, evidence, and smallest fix. Mark any relied-on evidence that was not run or could not be observed. No findings means no confirmed findings in the reviewed scope, not a security guarantee.
