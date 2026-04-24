---
description: "Use when editing Django settings, configuring databases, CORS, CSRF, or middleware."
applyTo: "**/config/settings.py"
---

# Django Settings

- Database config uses a 3-tier fallback: `DATABASE_URL` → `DB_HOST` env vars → SQLite
- CORS and CSRF origins come from environment variables, comma-separated
- Whitenoise handles static files via `CompressedManifestStaticFilesStorage`
- `SECRET_KEY` must come from env in production (never hardcode)
- `DEBUG` must be `False` in production
- `ALLOWED_HOSTS` must include `.onrender.com` for Render deployments
