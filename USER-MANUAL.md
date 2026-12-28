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

Townlight Grants is a FastAPI Python package pinned to `townlight-core==1.3.0.dev4`. The current runtime exposes:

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
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev4"
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## Architecture

```mermaid
flowchart LR
  Staff["Grant staff / finance / administration"] --> GrantsApp["Townlight Grants v0.3.0"]
  GrantsApp --> Core["Townlight Core 1.3.0.dev4"]
  GrantsApp -. released context ID .-> Records["Townlight Records"]
  GrantsApp --> Queue["Staff review queue"]
  GrantsApp --> Export["Audit-ready grant file export"]
```

Townlight Grants depends on Townlight Core. Townlight Core does not depend on Townlight Grants. Townlight Grants v0.3.0 uses deterministic sample data plus optional staff-gated persistence, review-required context packets for Townlight Records/grant-file references, staff review queue records, and local integration checks that reject spoofed or out-of-scope requests.
