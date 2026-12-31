# Changelog

## [Unreleased]

### Added

- ForkCommons Agent-Ready Standard v1.0 rollout for unreleased `main` (Townlight Core 1.3.0.dev6): runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `grants_health`), and a bounded persisted agent audit log.
- Level 1 `install-manifest.json` for the signed Windows `townlight-windows-v1.13.0.3` release (ships Townlight Grants 0.3.0 with Townlight Core 1.3.0.dev4).
- `docs/AGENT-API.md` and `docs/llms.txt` agent discovery guides.
- Human-only gates block delegated agent Bearer tokens on the persisted grant routes (`POST /api/v1/civicgrants/opportunities/triage`, `POST /api/v1/civicgrants/applications/outline`, `POST /api/v1/civicgrants/compliance/calendar`, `GET /api/v1/civicgrants/compliance/{compliance_id}`, `POST /api/v1/civicgrants/context/grant-review`), the staff review queue routes, Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). Added a staff-key check (`X-CivicGrants-Staff-Key` matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`) on all five persisted grant routes when `CIVICGRANTS_GRANT_DB_URL` is configured; stateless calls remain unchanged. Agent Access controls and the staff review queue routes require the same staff key.
- SHA-pinned `agent-manifest` CI job validating the manifest, Draft 2020-12 schema, and `tests/test_agent_ready.py`.

### Changed

- `pyproject.toml` pins `townlight-core==1.3.0.dev6` on unreleased `main`; Windows 1.13.0.3 continues to ship Townlight Core 1.3.0.dev4.
- `README.md`, `README.txt`, `USER-MANUAL.md`, `USER-MANUAL.txt`, `docs/index.html`, and `AGENTS.md` document the Agent-Ready Standard v1.0 surface.
- Updated the public Grants UI version badge to v0.3.0.

## 0.3.0

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

- Add persisted staff Grants cases and a verified closeout manifest for the Windows suite candidate.
- Use the townlight-grants distribution and Townlight Core 1.3.0.dev2.

## [0.2.0] - 2026-05-11

### Changed

- feat(deps): bump civiccore pin to v1.1.0 and use shared `staff_key_gate` for timing-safe staff review queue auth.

## [0.2.0] - 2026-05-10

- Demoted the false v1.0.0 release label after the external CivicSuite audit found this module is a recovery/foundation module, not a canonical spec-complete v1 product.
- Preserved the useful recovery work while resetting the public package version to 0.2.0.
- Kept the CivicCore v1.0.0 wheel dependency and pinned it with SHA256 for release integrity.
- Supersedes the prior public v1.0.0 posture; do not treat v1.0.0 as production-ready or spec-complete.

All notable changes to CivicGrants will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-05-09

### Added

- CivicCore v1.0.0 release-wheel alignment.
- Staff-only grant review queue workflows protected by `CIVICGRANTS_STAFF_API_KEY`.
- Review-required CivicRecords/grant-file context packet endpoint.
- Adversarial local integration mocks for spoofed roles, official eligibility attempts, submission attempts, award acceptance, legal-advice claims, stale context, and live funder-feed claims.
- v1.0.0 docs, tests, browser QA evidence, release verification, and installer-integration requirement tracking.

### Changed

- Public UI and runtime health/version surfaces now report the CivicGrants v0.2.0 productization lane.

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed grant opportunity and compliance-calendar records via `CIVICGRANTS_GRANT_DB_URL`.
- Compliance-calendar retrieval endpoint for persisted grant records.

### Changed

- Aligned CivicGrants to `civiccore==0.3.0` while preserving the v0.1 grant support foundation behavior.
- Updated release gates, CI wheel install, docs, tests, and browser-visible version copy for the v0.1.1 compatibility release.

## [0.1.0] - 2026-04-27

### Added

- FastAPI package/runtime foundation pinned to `civiccore==0.2.0`.
- Opportunity triage helper using deterministic sample data.
- Eligibility-factor matching helper with staff-verification boundary.
- Application outline helper with review-required boundary.
- Compliance calendar helper.
- Audit-ready grant file export checklist.
- Accessible public sample UI at `/civicgrants` with browser QA coverage.
- Release gate: tests, docs, placeholder import guard, Ruff, and build artifact checks.

### Not Shipped

- Live funder feeds, official eligibility decisions, legal advice, live LLM calls, submission portals, and grant system-of-record integrations.
