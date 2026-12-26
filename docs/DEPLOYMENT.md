# Deployment

## Current status

- Neon Free project `product-trac`, Singapore region, PostgreSQL 17: created.
- Database schema tested on an isolated branch, then applied to the fresh production branch.
- Three synthetic products seeded; no old local database records were recovered or migrated.
- Runtime role has read/write access to the product schema without database-owner privileges.
- Local API tests and production React build pass.
- GitHub Actions: API tests and frontend build passed for commit `eea2789`.
- Render deployment attempted on December 26, 2026 in Ali's workspace using the Free web-service plan. Render returned HTTP 402: payment information is required.
- No Render services were created. The app is not live; hosted CRUD and browser checks remain pending.
- To unblock deployment, the account owner must add payment information at https://dashboard.render.com/billing. This is an account requirement even though the requested API compute plan is Free. No paid compute upgrade has been requested.

## Render API

- Repository: `Ali-irtza/Product_Trac_FastApi`, branch `main`.
- Runtime: Python 3.12; Free web service in Singapore.
- Build: `pip install -r requirements.txt`.
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
- Health path: `/health`. Check `/ready` separately to verify database access.
- Secret `DATABASE_URL`: pooled Neon connection for the runtime role, retaining TLS settings.
- `CORS_ORIGINS`: exact deployed frontend HTTPS origin. Local development origins can be included as a comma-separated list.

Do not run schema initialization using the runtime role. Use `init_db.py` with a direct owner connection for a new local database. The versioned initial schema is `migrations/001_product.sql`; the deployed Neon database has already been initialized.

## Render frontend

- Runtime: Static Site; Node.js 22.
- Build: `cd frontend && npm ci && npm run build`.
- Publish directory: `frontend/build`.
- `REACT_APP_API_URL`: public HTTPS API origin. Rebuild after changing it.
- No database URL, password or private key belongs in frontend settings.

## Verify after deployment

Confirm the UI loads products, add a synthetic record, refresh to verify persistence, edit it and verify again. Confirm API docs and readiness. Record the actual URLs and results here once the services are live. Local checks alone do not establish deployment success.
