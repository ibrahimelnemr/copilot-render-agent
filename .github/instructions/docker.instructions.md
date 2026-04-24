---
description: "Use when editing Dockerfiles for backend or frontend services."
applyTo: "**/Dockerfile"
---

# Docker Conventions

## Backend (Python/Django)
- Base: `python:3.12-slim`
- Install `libpq-dev gcc` for psycopg2
- Use Poetry for dependency management
- Run `collectstatic --noinput` during build
- CMD runs: migrate → initadmin → gunicorn
- Bind to `${PORT:-8000}` (Render sets PORT=10000)

## Frontend (Next.js)
- Base: `node:20-alpine`
- Multi-stage build: deps → builder → runner
- Standalone output mode (`output: "standalone"` in next.config.js)
- Run as non-root `nextjs` user
- Set `PORT=3000`, `HOSTNAME=0.0.0.0`

## General
- Keep images small — use slim/alpine bases
- Don't copy node_modules or .venv into images
- Use `.dockerignore` to exclude unnecessary files
