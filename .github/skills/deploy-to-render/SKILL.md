---
name: deploy-to-render
description: "Deploy an app to Render cloud. Use when: deploying, pushing to production, creating Render services, going live, shipping, launching, render deploy, render blueprint."
argument-hint: "App name to deploy, e.g. 'my-cool-app'"
---

# Deploy to Render

Deploy a scaffolded app from `apps/<app-name>/` to Render's cloud platform.

## When to Use
- User asks to deploy, ship, launch, or go live
- User says "push to Render", "deploy to production"
- After scaffolding an app and user wants it live

## Prerequisites
- App scaffolded in `apps/<app-name>/` with backend, frontend, and render.yaml
- Render CLI installed: `which render`
- Render CLI authenticated: `render whoami`
- GitHub CLI authenticated: `gh auth status`
- render.yaml validated: `cd apps/<app-name> && render blueprints validate`

## Procedure

### 1. Validate render.yaml
```bash
cd apps/<app-name>
render blueprints validate
```
Fix any errors before proceeding.

### 2. Initialize Git repo for the app
Each app is its own repo (NOT part of the framework repo).
```bash
cd apps/<app-name>
git init
git add .
git commit -m "Initial commit: <app-name>"
```

### 3. Create GitHub repo and push
```bash
cd apps/<app-name>
gh repo create <github-username>/render-<app-name> --public --source=. --push
```
Use `gh api user -q .login` to get the GitHub username if needed.

### 4. Deploy services to Render

**Option A — Blueprint (preferred for full stack with database)**:
Open the Blueprint deeplink:
```
https://dashboard.render.com/blueprint/new?repo=https://github.com/<username>/render-<app-name>
```
Note: The user must click through the Dashboard to confirm.

**Option B — Individual services via CLI (no database)**:
```bash
# Create backend
render services create \
  --name "<app-name>-backend" \
  --type "web_service" \
  --runtime "docker" \
  --region "oregon" \
  --plan "free" \
  --repo "https://github.com/<username>/render-<app-name>" \
  --branch "main" \
  --dockerfile-path "./backend/Dockerfile" \
  --docker-context "./backend" \
  --confirm

# Create frontend
render services create \
  --name "<app-name>-frontend" \
  --type "web_service" \
  --runtime "docker" \
  --region "oregon" \
  --plan "free" \
  --repo "https://github.com/<username>/render-<app-name>" \
  --branch "main" \
  --dockerfile-path "./frontend/Dockerfile" \
  --docker-context "./frontend" \
  --confirm
```

### 5. Set environment variables
After services are created, set env vars via the Render API:
```bash
# Get the API key from ~/.render/cli.yaml
RENDER_API_KEY=$(grep 'api-key' ~/.render/cli.yaml | awk '{print $2}')

# Get service IDs
render services list -o json | python3 -c "
import sys, json
for s in json.load(sys.stdin):
    svc = s.get('service', s)
    if '<app-name>' in svc.get('name',''):
        print(f\"{svc['id']} {svc['name']}\")
"
```

Required backend env vars:
- `SECRET_KEY` — generate a random value
- `DEBUG` — "False"
- `ALLOWED_HOSTS` — ".onrender.com"
- `CORS_ALLOWED_ORIGINS` — the frontend URL
- `CSRF_TRUSTED_ORIGINS` — the frontend URL
- `DJANGO_SUPERUSER_USERNAME` — "admin"
- `DJANGO_SUPERUSER_PASSWORD` — generate a random value
- `DJANGO_SUPERUSER_EMAIL` — "admin@example.com"

Required frontend env vars:
- `NEXT_PUBLIC_API_URL` — the backend URL

### 6. Monitor deployment
```bash
# List deploys for a service
render deploys list <service-id> -o json

# Check logs
render logs <service-id>
```

### 7. Verify services are live
```bash
# Backend health check
curl -s https://<app-name>-backend-<hash>.onrender.com/health/

# Frontend
curl -s -o /dev/null -w "HTTP %{http_code}" https://<app-name>-frontend.onrender.com/
```

Both should return HTTP 200.

## Output
- List all service URLs
- Confirm health check status
- Note any manual steps (e.g., Blueprint confirmation in Dashboard)
- Mention env vars that need manual entry

## Known Issues
- Render CLI `services create` CANNOT create PostgreSQL databases — use Blueprint or API
- Render free tier allows only 1 PostgreSQL database per workspace
- If no database available, use SQLite fallback (already configured in Django settings)
- Render sets `PORT=10000` for Docker services — backend Dockerfile uses `${PORT:-8000}`
- Free tier services spin down after inactivity — first request may be slow
