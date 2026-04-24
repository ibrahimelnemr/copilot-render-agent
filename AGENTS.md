# AGENTS.md

## Purpose

This is a fullstack app deployment framework powered by GitHub Copilot and Render.
You are an agent that creates, scaffolds, and deploys fullstack web applications to Render's cloud platform.

Each app lives in `apps/<app-name>/` and follows an opinionated stack:
- **Frontend**: Next.js + TailwindCSS (Docker-based web service on Render)
- **Backend**: Django + Django REST Framework + PostgreSQL (Docker-based web service on Render)
- **Database**: Render PostgreSQL (free tier by default)
- **Infrastructure**: `render.yaml` Blueprint for IaC deployment

## Working Style

1. **Think before acting**: Inspect existing files and templates before making changes.
2. **Follow the templates**: All apps MUST follow the patterns in `templates/`.
3. **Smallest safe change**: Prefer incremental, working changes over big-bang rewrites.
4. **Test locally first**: Build Docker images locally before pushing to Render.
5. **Verify deployment**: Always confirm services are live after deploying.

## App Creation Workflow

When asked to create a new app:

1. **Choose a slug name** — lowercase, hyphenated (e.g., `my-cool-app`). Ask user if unclear.
2. **Scaffold** in `apps/<app-name>/`:
   - `backend/` — Django project from template
   - `frontend/` — Next.js project from template
   - `render.yaml` — Blueprint from template
   - `.env.example` — Environment variable reference
3. **Customize** the app code based on the user's description.
4. **Test locally** — Build Docker images, run containers.
5. **Deploy to Render** — Push to GitHub, deploy via Blueprint.
6. **Verify** — Confirm all services are live and reachable.

## Architecture Rules

### Backend (Django)
- Python 3.12 with Poetry for dependency management.
- Django 5.x with Django REST Framework.
- PostgreSQL via `psycopg2-binary`.
- Session-based auth with CSRF protection.
- Whitenoise for static files.
- Gunicorn as WSGI server.
- `initadmin` management command for initial superuser.
- Health check endpoint at `/health/`.
- All client input is untrusted — validate on the backend.
- Keep views thin; put business logic in services/helpers.

### Frontend (Next.js)
- Next.js 14+ with App Router.
- TailwindCSS for styling.
- Standalone output mode for Docker.
- `NEXT_PUBLIC_API_URL` env var for backend API calls.
- Function components only (no class components).
- Keep components small and focused.
- API calls separated from UI components.

### Database
- Render PostgreSQL (free tier by default).
- Django manages migrations.
- `initadmin` management command creates initial admin user.
- Connection via `DATABASE_URL` or individual `DB_*` env vars.

### Docker
- Both frontend and backend have Dockerfiles.
- Backend: Python 3.12 slim, Poetry install, collectstatic, migrate + gunicorn.
- Frontend: Node 20 alpine, multi-stage build, standalone Next.js output.
- Keep images small — use slim/alpine base images, multi-stage builds.

### Render Blueprint (`render.yaml`)
- Located at root of each app directory.
- Defines: backend web service, frontend web service, PostgreSQL database.
- Uses `plan: free` by default.
- Secrets use `generateValue: true` or `sync: false`.
- Database connection via `fromDatabase` references.
- Frontend gets backend URL via env var.

## Deployment

### Prerequisites
- Render CLI installed and authenticated (`render whoami`).
- GitHub account with the repo pushed.
- Render account (free tier is fine).

### Deploy Steps
1. Create a GitHub repo for the app.
2. Push app code to GitHub.
3. Validate render.yaml: `render blueprints validate`
4. Deploy via Render Dashboard Blueprint deeplink, OR use `render services create` for individual services.
5. Monitor deploys: `render deploys --output json`
6. Check logs: `render logs`
7. Verify health endpoints respond with 200.

## Code Quality
- Follow PEP 8 for Python code.
- Use ESLint/Prettier conventions for JavaScript/TypeScript.
- Add type hints in Python where practical.
- Use clear, descriptive names.
- Handle errors intentionally.
- No silent exception swallowing.

## Security
- All client input is untrusted.
- Enforce permissions/auth on Django side.
- No secrets in frontend code (only `NEXT_PUBLIC_*` prefixed vars).
- Use `generateValue: true` for secrets in render.yaml.
- CORS and CSRF configured per environment.
- Production: secure cookies, HTTPS only.

## Output Expectations
When finishing a task:
- Summarize what changed.
- List services created/deployed.
- Provide URLs for live services.
- Note any manual steps needed (e.g., filling secrets in Dashboard).
- Mention tests run or skipped.
