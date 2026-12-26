# Run

Seed staff user: `admin@m2solution.com` / `changeme` (override with `SEED_EMAIL` / `SEED_PASSWORD`).

## Docker (preferred)

Docker Desktop must be running.

```bash
docker compose up --build
```

App: [http://localhost:8080](http://localhost:8080)

SQLite is stored in the `crm-data` volume.

Live reload (Vite on 5173, API on 8000):

```bash
docker compose -f docker-compose.dev.yml up --build
```

## Local (no Docker)

Terminal 1 — API:

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\uvicorn app.main:app --reload --port 8000
```

Terminal 2 — UI:

```bash
cd frontend
npm install
npm run dev
```

UI: [http://localhost:5173](http://localhost:5173) (proxies `/api` to the API).

After pulling schema changes, upgrade the DB from `backend/`:

```bash
.\.venv\Scripts\alembic upgrade head
```

Optional issuer seed env vars: `COMPANY_NAME`, `COMPANY_EMAIL`, `COMPANY_ADDRESS`, `COMPANY_PHONE`, `COMPANY_WEBSITE` (defaults are copied into **Settings → Company** on first API read).

## Health

`GET /api/health` → `{"status":"ok"}`. Used by Compose healthchecks.

## Reset staff password

There is no “forgot password” on the login page. From the machine running the API:

```bash
docker compose exec -it api python scripts/reset_password.py admin@m2solution.com
```

Or locally from `backend/`: `python scripts/reset_password.py admin@m2solution.com`. See [features/auth.md](features/auth.md).
