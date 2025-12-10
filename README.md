# SafeSA Backend (MVP)

Python FastAPI backend for the SafeSA MVP.

## Quick start

1. Create and activate a virtualenv.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set environment variables (e.g. via `.env`):

- `DATABASE_URL` – PostgreSQL connection string (Supabase)
- `AUTH0_DOMAIN` – your Auth0 tenant domain (e.g. `your-tenant-region.auth0.com`)
- `AUTH0_API_AUDIENCE` – the API Identifier configured in Auth0
- `AUTH0_ALGORITHMS` – typically `RS256`

4. Run the dev server:

```bash
uvicorn app.main:app --reload
```

## Structure (initial)

- `app/main.py` – FastAPI app and root wiring
- `app/core/auth.py` – Auth0 JWT validation helpers
- `app/api/routes/incidents.py` – incident endpoints (citizen + municipal)
- `app/db/models.py` – SQLAlchemy models (users, municipalities, incidents, etc.)
