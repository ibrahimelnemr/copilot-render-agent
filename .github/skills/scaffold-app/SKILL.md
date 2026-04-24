---
name: scaffold-app
description: "Scaffold a new fullstack web application. Use when: creating a new app, bootstrapping a project, setting up a Next.js + Django app, generating boilerplate, starting a new web project."
argument-hint: "App name and description, e.g. 'todo-app — A task management app'"
---

# Scaffold App

Create a new fullstack app from templates in `apps/<app-name>/`.

## When to Use
- User asks to create/build/scaffold a new app
- User describes a website or web application to build
- User says "new project", "new app", "bootstrap", "set up"

## Prerequisites
- Confirm the app slug name (lowercase, hyphenated). Ask the user if unclear.
- Get a short description of what the app does.

## Procedure

### 1. Create app directory
```
apps/<app-name>/
├── backend/
├── frontend/
└── render.yaml
```

### 2. Copy backend from template
Copy all files from `templates/backend/` to `apps/<app-name>/backend/`.

Key files to customize:
- `config/settings.py` — Update `INSTALLED_APPS` if adding new Django apps
- `apps/core/views.py` — Add API endpoints for the app's domain
- `pyproject.toml` — Update project name and description

### 3. Copy frontend from template
Copy all files from `templates/frontend/` to `apps/<app-name>/frontend/`.

Key files to customize:
- `src/app/page.js` — Replace `APP_NAME` and `APP_DESCRIPTION` placeholders with actual content
- `src/app/layout.js` — Update page title and metadata
- `package.json` — Update project name

### 4. Create render.yaml from template
Copy `templates/render.yaml.template` to `apps/<app-name>/render.yaml`.

Replace ALL occurrences of `APP_NAME` with the actual app slug name.
Replace `APP_DB_NAME` if present.

### 5. Create .env.example
Copy `templates/env.example` to `apps/<app-name>/.env.example`.

### 6. Customize for the user's requirements
Based on the app description:
- Add Django models in `apps/<app-name>/backend/apps/` (create new Django apps as needed)
- Add serializers and API views
- Add URL routes
- Build the frontend UI with Next.js pages and components
- Wire up API calls from frontend to backend using `NEXT_PUBLIC_API_URL`

### 7. Install dependencies and generate lock files
```bash
cd apps/<app-name>/backend && poetry lock --no-update
cd apps/<app-name>/frontend && npm install
```

### 8. Test locally (if Docker available)
```bash
cd apps/<app-name>/backend && docker build -t <app-name>-backend .
cd apps/<app-name>/frontend && docker build -t <app-name>-frontend .
```

## Output
- Fully scaffolded app in `apps/<app-name>/`
- Ready for deployment with the deploy-to-render skill
- Summarize what was created and any customizations made

## Important Notes
- Each app in `apps/` is its OWN Git repo (not part of the parent framework repo)
- Initialize git: `cd apps/<app-name> && git init`
- The `APP_NAME` placeholder in render.yaml MUST be replaced — do not leave placeholders
- Backend Dockerfile uses `${PORT:-8000}` — Render sets PORT=10000 automatically
- Frontend Dockerfile sets PORT=3000 with standalone Next.js output
