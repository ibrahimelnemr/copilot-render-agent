---
description: "Use when editing render.yaml, Render blueprints, or infrastructure configuration."
applyTo: "**/render.yaml"
---

# Render Blueprint

- Use `plan: free` by default
- Backend: `runtime: docker`, `dockerfilePath: ./backend/Dockerfile`, `dockerContext: ./backend`
- Frontend: `runtime: docker`, `dockerfilePath: ./frontend/Dockerfile`, `dockerContext: ./frontend`
- Secrets use `generateValue: true` (SECRET_KEY, DJANGO_SUPERUSER_PASSWORD)
- Database connection uses `fromDatabase` with `property: connectionString`
- Always set `CORS_ALLOWED_ORIGINS` and `CSRF_TRUSTED_ORIGINS` to the frontend URL
- Validate with `render blueprints validate` before deploying
