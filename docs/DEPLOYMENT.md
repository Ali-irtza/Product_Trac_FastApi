# Deployment

Verified December 26, 2026.

## Live application

- Frontend: https://product-trac-ali-irtzas-projects.vercel.app
- FastAPI: https://product-trac-api-ali-irtzas-projects.vercel.app
- Interactive API docs: https://product-trac-api-ali-irtzas-projects.vercel.app/docs
- Hosting: two Git-linked Vercel Hobby projects in `ali-irtzas-projects`.
- Database: Neon Free project `product-trac`, Singapore, PostgreSQL 17.

## Cost policy

Keep Vercel on Hobby and Neon on Free. Do not activate Pro trials, paid add-ons, paid compute or domain purchases. Use the included vercel.app domains. Free limits can pause service or restrict database access; this configuration does not purchase overage usage. Provider policies can change, so review plan terms before any future upgrade.

Render creation returned HTTP 402 requiring payment information even for the requested Free service. No Render services were created. The optional `render.yaml` is not the configuration of the live Vercel projects.

## Project settings

Both projects track `Ali-irtza/Product_Trac_FastApi`, branch `main`.

| Setting | Backend | Frontend |
| --- | --- | --- |
| Project | product-trac-api | product-trac |
| Root directory | Repository root | frontend |
| Framework | FastAPI (detected) | Create React App (detected) |
| Environment | DATABASE_URL, CORS_ORIGINS | REACT_APP_API_URL |

The backend exports `app` from `main.py`; Vercel serves it as a Python function. No Uvicorn start command is needed on Vercel. The React build uses its existing package scripts. Environment changes require a fresh deployment.

Set backend `DATABASE_URL` to the pooled Neon runtime-role connection with TLS retained. Keep it encrypted in Vercel environment settings, never in React or repository files. Set `CORS_ORIGINS` to the exact frontend origin above. Set frontend `REACT_APP_API_URL` to the public API origin above. Both production and preview environments have these keys; preview frontends are not added to CORS automatically.

Public demo projects permit unauthenticated access so recruiters can inspect the app. This is a shared synthetic inventory demo, without user authentication.

## Database

The schema was checked on an isolated Neon branch before being applied to the fresh production branch. Three synthetic products were seeded. No old local records were recovered or migrated.

The runtime role has product-schema read/write access without database-owner privileges. Use a direct owner connection for explicit schema initialization with `init_db.py`. The versioned initial schema is `migrations/001_product.sql`; initialization is not run at API startup.

## Verification

- GitHub Actions API tests and frontend build passed for application commit `eea2789`.
- Both production deployments reached READY on application commit `51e2553`.
- Anonymous HTTP requests to `/health` and `/ready` returned JSON with HTTP 200.
- Browser loaded all three seeded products on the public frontend.
- Hosted API created a synthetic test record (201), retrieved it, updated it (200), retrieved the persisted change, and deleted that test record (204).
- API responses included the exact frontend CORS origin.
- No paid plan upgrade was selected.

The browser product-list check and hosted API CRUD check are separate checks. Full browser interaction testing of every control has not been performed.
