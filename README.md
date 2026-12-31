<a id="civicgrants"></a>

# Townlight Grants

[A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

Townlight Grants 0.3.0 is packaged with Windows beta 1.13.0.3. Staff can draft an opportunity, assign it to a named staff member, review it against an adopted Budget revision, a signed Contract and a Records request, then record the award, complete its reporting and download a verified closeout archive. The standalone API provides an advisory workpaper (a staff working document that is never published) and retains its original routes and settings. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight Grants is the Townlight module for grant opportunity triage, eligibility-factor matching, application outline support, compliance-calendar scaffolding, staff review queues, review-required Townlight Records grant context packets, local integration checks that reject spoofed or out-of-scope requests, and audit-ready grant files.

Current state: **v0.3.0 grant support and staff review queue runtime**. This repo ships a FastAPI package using `townlight-core==1.3.0.dev6`, health/root endpoints, documentation gates, deterministic and database-backed grant opportunity triage, compliance-calendar records, staff-only review queue workflows, review-required Townlight Records/grant-file context packets, local integration checks that reject spoofed or out-of-scope requests, application outline helper, audit-ready export checklist, and accessible public sample UI at `/civicgrants`. It does **not** ship live funder feeds, official eligibility decisions, legal advice, live LLM calls, submission portals, award acceptance, or grant system-of-record integrations.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

> **Windows beta 1.13.0.3.** See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) for downloads.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

<a id="what-civicgrants-does"></a>

## What Townlight Grants Does

- Triage sample grant opportunities and recommend a staff owner.
- Match sample eligibility factors that staff must verify.
- Draft application outlines for staff review.
- Build compliance-calendar scaffolds for awarded grants.
- Persist grant opportunity and compliance-calendar records when `CIVICGRANTS_GRANT_DB_URL` is configured.
- Route grant review work through staff-only queue endpoints protected by `CIVICGRANTS_STAFF_API_KEY`.
- Carry Townlight Records and grant-file context IDs into review-required packets without calling those systems live.
- Run local integration checks that reject spoofed roles, official eligibility attempts, submission attempts, award-acceptance attempts, legal-advice claims, stale context, and live funder-feed claims.
- Produce audit-ready export checklists for grant files.
- Demonstrate a public grant-support UI at `/civicgrants`.

<a id="what-civicgrants-does-not-do"></a>

## What Townlight Grants Does Not Do

- It does not decide official eligibility.
- It does not submit grant applications.
- It does not accept grant awards.
- It does not provide legal advice.
- It does not call live LLMs or live funder feeds in Townlight for Windows 1.13.0.3.
- It does not replace a grant management system of record.

<a id="civiccore-dependency"></a>

## Townlight Core Dependency

Townlight Grants installs against `townlight-core==1.3.0.dev6`:

```bash
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev6"
```

## API Surface

- `GET /` returns the shipped/planned boundary.
- `GET /health` returns package and Townlight Core versions.
- `GET /civicgrants` returns the accessible public sample UI.
- `POST /api/v1/civicgrants/opportunities/triage` returns sample opportunity triage.
- `POST /api/v1/civicgrants/eligibility/match` returns staff-review eligibility factors.
- `POST /api/v1/civicgrants/applications/outline` returns an application outline and a `staff_review_id` when persistence is configured.
- `POST /api/v1/civicgrants/compliance/calendar` returns compliance reminders and a `compliance_id` when persistence is configured.
- `GET /api/v1/civicgrants/compliance/{compliance_id}` retrieves a persisted compliance calendar when `CIVICGRANTS_GRANT_DB_URL` is configured.
- `POST /api/v1/civicgrants/context/grant-review` returns review-required Townlight Records/grant-file context.
- `POST /api/v1/civicgrants/integrations/mock/grant-context` validates local integration payloads that reject spoofed or out-of-scope requests.
- `POST /api/v1/civicgrants/staff/reviews` creates a staff-only review queue item.
- `GET /api/v1/civicgrants/staff/reviews` lists staff-only review queue items.
- `PATCH /api/v1/civicgrants/staff/reviews/{review_id}` updates staff-only queue status, assignment, and resolution.
- `GET /api/v1/civicgrants/staff/reviews/summary` returns staff queue counts.
- `POST /api/v1/civicgrants/export` returns an audit-file export checklist.

## Optional Persistence And Staff Queue

Set `CIVICGRANTS_GRANT_DB_URL` to enable local SQLAlchemy-backed grant records:

```bash
export CIVICGRANTS_GRANT_DB_URL="sqlite+pysqlite:///./civicgrants.db"
```

Set `CIVICGRANTS_STAFF_API_KEY` before using staff-only review routes:

```bash
export CIVICGRANTS_STAFF_API_KEY="replace-with-city-secret"
```

Staff routes require `X-CivicGrants-Role: staff` and `X-CivicGrants-Staff-Key` matching the configured key. Townlight Grants uses Townlight Core `staff_key_gate` for timing-safe key comparison. Without persistence, Townlight Grants remains deterministic and stateless. Retrieval and staff-only endpoints return actionable `503` responses that name the required configuration.

## Agent-Ready Standard v1.0

Townlight Grants implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Signed Windows release `townlight-windows-v1.13.0.3`:** Level 1. `install-manifest.json` describes the signed MSI, checksums, silent install, headless bootstrap, and `/health` probe; the MSI ships Townlight Grants 0.3.0 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Core 1.3.0.dev6):** Level 3. Adds `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and per-client rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `grants_health`), and a bounded persisted audit log.
- **Public routes:** `GET /health` (exempt), `GET /`, `GET /civicgrants`, and public compute POST routes `POST /api/v1/civicgrants/eligibility/match`, `/integrations/mock/grant-context`, `/export`.
- **Operator controls (API-only on unreleased `main`; dedicated UI/CLI pending):** `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`, secured by the staff-key contract (`X-CivicGrants-Staff-Key` matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`).
- **Human-only gates:** delegated agent Bearer tokens are blocked on the persisted grant routes (`POST /api/v1/civicgrants/opportunities/triage`, `POST /api/v1/civicgrants/applications/outline`, `POST /api/v1/civicgrants/compliance/calendar`, `GET /api/v1/civicgrants/compliance/{compliance_id}`, `POST /api/v1/civicgrants/context/grant-review`), the staff review queue routes (`POST /api/v1/civicgrants/staff/reviews`, `GET /api/v1/civicgrants/staff/reviews`, `PATCH /api/v1/civicgrants/staff/reviews/{review_id}`, `GET /api/v1/civicgrants/staff/reviews/summary`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). The persisted grant routes read, seed, or persist records when `CIVICGRANTS_GRANT_DB_URL` is configured; when it is configured, all five persisted grant routes require the `X-CivicGrants-Staff-Key` staff key matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`.
- Turning public agent access off returns `403 public_agents_disabled` on the shared public routes (`/`, `/civicgrants`, and the public compute POST routes) and discovery (`/llms.txt`, `/api/v1/public/openapi.json`) for human visitors until it is turned back on; `/health`, `/robots.txt`, and the persisted grant routes keep working.
- See [docs/AGENT-API.md](docs/AGENT-API.md), [docs/llms.txt](docs/llms.txt), and [install-manifest.json](install-manifest.json).

## Local Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
