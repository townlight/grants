<a id="civicgrants-user-manual"></a>

# Townlight Grants User Manual

Townlight Grants 0.3.0 is packaged with Windows beta 1.13.0.3. Staff can draft an opportunity, assign it to a named staff member, review it against an adopted Budget revision, a signed Contract and a Records request, then record the award, complete its reporting and download a verified closeout archive. The standalone API provides an advisory workpaper (a staff working document that is never published) and retains its original routes and settings. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## For Non-Technical Users

Townlight Grants helps city staff keep grant opportunities, eligibility notes, application outlines, reporting dates, staff review queues, Townlight Records context references, and audit files organized. It can triage an opportunity, show eligibility factors for staff verification, draft an application outline, build a compliance-calendar scaffold, and preserve review-required grant file context.

Current state: 0.3.0 grant support and staff review queue runtime. Townlight Grants can optionally save grant opportunity, compliance-calendar, and staff review queue records when IT configures `CIVICGRANTS_GRANT_DB_URL`. Staff-only review routes also require `CIVICGRANTS_STAFF_API_KEY`. Townlight Grants does not provide official eligibility decisions, legal advice, live funder feeds, live LLM calls, submission portals, award acceptance, or grant system-of-record updates. Staff own every decision.

## For IT and Technical Staff

Townlight Grants is a FastAPI Python package pinned to `townlight-core==1.3.0.dev7`. The current runtime exposes:

- `GET /`
- `GET /health`
- `GET /civicgrants`
- `POST /api/v1/civicgrants/opportunities/triage`
- `POST /api/v1/civicgrants/eligibility/match`
- `POST /api/v1/civicgrants/applications/outline`
- `POST /api/v1/civicgrants/compliance/calendar`
- `GET /api/v1/civicgrants/compliance/{compliance_id}`
- `POST /api/v1/civicgrants/context/grant-review`
- `POST /api/v1/civicgrants/integrations/mock/grant-context`
- `POST /api/v1/civicgrants/staff/reviews`
- `GET /api/v1/civicgrants/staff/reviews`
- `PATCH /api/v1/civicgrants/staff/reviews/{review_id}`
- `GET /api/v1/civicgrants/staff/reviews/summary`
- `POST /api/v1/civicgrants/export`

Set `CIVICGRANTS_GRANT_DB_URL` to enable local SQLAlchemy-backed grant records. Set `CIVICGRANTS_STAFF_API_KEY` before using staff-only queue routes. Staff routes require:

- `X-CivicGrants-Role: staff`
- `X-CivicGrants-Staff-Key: <configured key>`

Run:

```bash
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev7"
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Agent-Ready Standard v1.0

### For Non-Technical Users

Townlight Grants publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public grants page at `/civicgrants`, and use the public grants helper POST routes (`/api/v1/civicgrants/eligibility/match`, `/integrations/mock/grant-context`, `/export`). AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/`, `/civicgrants`, and the public grants helper POST routes) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the persisted grant routes keep working. Delegated agent access is off until a staff operator mints a scoped token and enables it. The persisted grant routes (`POST /api/v1/civicgrants/opportunities/triage`, `POST /api/v1/civicgrants/applications/outline`, `POST /api/v1/civicgrants/compliance/calendar`, `GET /api/v1/civicgrants/compliance/{compliance_id}`, `POST /api/v1/civicgrants/context/grant-review`), the staff review queue routes, Agent Access controls, and API documentation pages are blocked for delegated agent tokens. When `CIVICGRANTS_GRANT_DB_URL` is configured, all five persisted grant routes, the staff review queue routes, and Agent Access controls require the `X-CivicGrants-Staff-Key` staff key matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /civicgrants`, and `POST /api/v1/civicgrants/eligibility/match`, `POST /api/v1/civicgrants/integrations/mock/grant-context`, `POST /api/v1/civicgrants/export`; `GET /health` and `GET /robots.txt` are exempt.
- Persisted grant routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/civicgrants/opportunities/triage`, `POST /api/v1/civicgrants/applications/outline`, `POST /api/v1/civicgrants/compliance/calendar`, `GET /api/v1/civicgrants/compliance/{compliance_id}`, `POST /api/v1/civicgrants/context/grant-review`. Agent tokens are blocked on all five. These routes read, seed, or persist records when `CIVICGRANTS_GRANT_DB_URL` is configured (stateless otherwise, and retrieval returns 503); when it is configured, all five routes require the `X-CivicGrants-Staff-Key` staff key matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`.
- Staff review queue routes (agent tokens blocked; staff key required): `POST /api/v1/civicgrants/staff/reviews`, `GET /api/v1/civicgrants/staff/reviews`, `PATCH /api/v1/civicgrants/staff/reviews/{review_id}`, `GET /api/v1/civicgrants/staff/reviews/summary`.
- Operator controls (human operator staff-key session: `X-CivicGrants-Staff-Key` matching `CIVICGRANTS_STAFF_API_KEY` plus `X-CivicGrants-Role: staff`; unconfigured key 503, wrong role or missing/invalid key 403; API-only on unreleased `main`, dedicated UI/CLI pending): `GET/PUT /api/v1/agent/policy`, `GET/POST /api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `GET /api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `grants_health`).
- Environment defaults: `CIVICGRANTS_PUBLIC_AGENTS_ENABLED` (default true), `CIVICGRANTS_AI_TRAINING_ALLOWED` (default false), `CIVICGRANTS_DELEGATED_AGENTS_ENABLED` (default false), `CIVICGRANTS_AGENT_RATE_LIMIT_PER_MINUTE` (default 60), `CIVICGRANTS_AGENT_ACCESS_PATH` (sidecar path). Invalid boolean values fail closed; invalid rate-limit values fall back to 60; once the sidecar exists, it wins over environment defaults.
- Behind a reverse proxy, start the app with uvicorn `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits see the real client address.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Agent-Ready architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /civicgrants, public helper POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (staff key)"] --> Controls["Agent Access API: policy, tokens, audit"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Policy["Public-agent OFF switch and shared rate limit"]
  Policy --> Public
  Sidecar --> MCP
```

## Architecture

```mermaid
flowchart LR
  Staff["Grant staff / finance / administration"] --> GrantsApp["Townlight Grants v0.3.0"]
  GrantsApp --> Core["Townlight Core 1.3.0.dev7"]
  GrantsApp -. released context ID .-> Records["Townlight Records"]
  GrantsApp --> Queue["Staff review queue"]
  GrantsApp --> Export["Audit-ready grant file export"]
```

Townlight Grants depends on Townlight Core. Townlight Core does not depend on Townlight Grants. Townlight Grants v0.3.0 uses deterministic sample data plus optional staff-gated persistence, review-required context packets for Townlight Records/grant-file references, staff review queue records, and local integration checks that reject spoofed or out-of-scope requests.
