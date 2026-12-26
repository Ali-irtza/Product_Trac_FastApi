# Product Trac

A product-management application with a React interface, FastAPI backend and PostgreSQL persistence. Add, edit, search, sort and delete sample products through the existing frontend.

![Checks](https://github.com/Ali-irtza/Product_Trac_FastApi/actions/workflows/ci.yml/badge.svg)

**[Live demo](https://product-trac-ali-irtzas-projects.vercel.app)** · [API docs](https://product-trac-api-ali-irtzas-projects.vercel.app/docs)

## Local setup

Use Python 3.12 and Node.js 22. Create a local PostgreSQL database or use a hosted instance.

```bash
git clone https://github.com/Ali-irtza/Product_Trac_FastApi.git
cd Product_Trac_FastApi
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Set `DATABASE_URL` to the runtime PostgreSQL URL. For Neon, use a pooled host for normal API requests and retain TLS settings from the connection string. For schema setup, set `DATABASE_URL_UNPOOLED` to a direct owner connection.

```bash
python init_db.py --seed
uvicorn main:app --reload
```

Initialization creates missing tables and adds three demo products only when the table is empty. It does not overwrite existing records. Existing schemas require an explicit migration; `create_all` does not upgrade existing tables.

In a second terminal:

```bash
cd frontend
npm ci
npm start
```

The UI uses `http://localhost:8000` by default. Copy `frontend/.env.example` to `frontend/.env` to change `REACT_APP_API_URL`. This is a public build-time setting; never put database credentials in React variables.

## Deployment

The React frontend and FastAPI backend are deployed as separate Vercel Hobby projects with PostgreSQL on Neon Free. See [deployment instructions](docs/DEPLOYMENT.md). Both plans stop or restrict service at their free limits; no paid upgrades, paid add-ons or custom domains are required. `render.yaml` is an optional configuration for Render; no Render services were created.

The API reads `DATABASE_URL` and `CORS_ORIGINS` from server environment variables. Set the frontend's `REACT_APP_API_URL` to the deployed API origin, rebuild the frontend, and allow its exact origin in the backend's CORS configuration. No credentials are stored in this repository.

## API

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/products` | List products |
| GET | `/products/{id}` | Fetch one product |
| POST | `/products` | Create; duplicate IDs return 409 |
| PUT | `/products/{id}` | Update; IDs must match |
| DELETE | `/products/{id}` | Delete an existing product |
| GET | `/health` | Process health |
| GET | `/ready` | Database/table readiness |
| GET | `/docs` | Interactive OpenAPI documentation |

Missing products return 404. Blank names/descriptions, negative prices/quantities and invalid IDs are rejected. Prices retain the original floating-point representation; this is not a billing system.

## Validation

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
cd frontend
npm ci
npm run build
```

Tests exercise CRUD across requests, duplicate handling, validation, CORS and repeatable initialization using an isolated SQLite database. The initial schema is also checked on an isolated Neon PostgreSQL branch before applying it to the fresh demo database. SQLite tests do not replace the live hosted-app checks.

## Scope and attribution

Public portfolio demo: changes are shared between visitors. Use synthetic products only. The app has no user authentication or authorization and is not intended to hold private inventory. Free hosting can sleep when idle, so the first API request may be slow.

Built by Ali Irtza while following the Telusko FastAPI curriculum; the original React frontend is attributed to Telusko. Deployment changes preserve the application's existing interface and product workflow.
