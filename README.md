<a id="civicgrants"></a>

# Townlight Grants

Townlight Grants 0.3.0 is packaged with Windows beta 1.13.0.2. Staff can draft an opportunity, assign it to a named staff member, review it against an adopted Budget revision, a signed Contract and a Records request, then record the award, complete its reporting and download a verified closeout archive. The standalone API provides an advisory workpaper (a staff working document that is never published) and retains its original routes and settings. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2).

Townlight Grants is the Townlight module for grant opportunity triage, eligibility-factor matching, application outline support, compliance-calendar scaffolding, staff review queues, review-required Townlight Records grant context packets, local integration checks that reject spoofed or out-of-scope requests, and audit-ready grant files.

Current state: **v0.3.0 grant support and staff review queue runtime**. This repo ships a FastAPI package using `townlight-core==1.3.0.dev4`, health/root endpoints, documentation gates, deterministic and database-backed grant opportunity triage, compliance-calendar records, staff-only review queue workflows, review-required Townlight Records/grant-file context packets, local integration checks that reject spoofed or out-of-scope requests, application outline helper, audit-ready export checklist, and accessible public sample UI at `/civicgrants`. It does **not** ship live funder feeds, official eligibility decisions, legal advice, live LLM calls, submission portals, award acceptance, or grant system-of-record integrations.

## Windows 1.13.0.2 current release

Townlight for Windows 1.13.0.2 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.2/ACCEPTANCE-Windows-1.13.0.2.md).

Townlight Windows 1.13.0.2 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.2 Windows beta.

> **Windows beta 1.13.0.2.** See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2) for downloads.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.2](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2).

Townlight for Windows 1.13.0.2 was tested on the exact signed installer: a fresh installation and upgrades from 1.10.0.1, 1.11.0.1, 1.12.0.1 and 1.13.0.1 passed, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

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
- It does not call live LLMs or live funder feeds in Townlight for Windows 1.13.0.2.
- It does not replace a grant management system of record.

<a id="civiccore-dependency"></a>

## Townlight Core Dependency

Townlight Grants installs against `townlight-core==1.3.0.dev4`:

```bash
python -m pip install "townlight-core @ git+https://github.com/townlight/core.git@v1.3.0.dev4"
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

## Local Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
bash scripts/verify-release.sh
```

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
