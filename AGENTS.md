<a id="civicgrants-agent-contract"></a>

# Townlight Grants Agent Contract

## Source of Truth

- Upstream suite spec: `townlight/townlight/docs/CivicSuiteUnifiedSpec.md`, especially the Townlight Grants catalog entry and suite-wide non-negotiables.
- Townlight Grants supports opportunity triage, eligibility-factor matching, application outline support, compliance-calendar scaffolding, and audit-ready grant files.
- Staff own every decision.

## Hard Boundaries

- Townlight Grants never determines official eligibility, submits applications, provides legal advice, or updates a grant system of record.
- Townlight Grants v0.2.0 must not call live LLMs or live funder feeds.
- Application outlines and eligibility matches must be marked review-required.
- Townlight Grants depends on Townlight Core; Townlight Core must never depend on Townlight Grants.
- Townlight Grants may reference Townlight Records concepts only through released contracts, context IDs, or deterministic sample data in this recovery release.

## Verification

Run `bash scripts/verify-release.sh` before every push or release.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
