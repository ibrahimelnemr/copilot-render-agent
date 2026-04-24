# Copilot Render Agent

A VS Code Copilot agent framework for creating and deploying fullstack web applications to [Render](https://render.com).

## What This Does

Describe a website and this agent will:

1. **Scaffold** a fullstack app (Next.js frontend + Django backend + PostgreSQL)
2. **Build** Docker images for both frontend and backend
3. **Deploy** everything to Render's free tier
4. **Verify** the app is live and accessible

## Stack

| Layer | Technology | Details |
|-------|-----------|---------|
| Frontend | Next.js 14 + TailwindCSS | App Router, standalone Docker output |
| Backend | Django 5 + DRF | REST API, session auth, PostgreSQL |
| Database | PostgreSQL | Render managed, free tier |
| Infrastructure | Render Blueprint | `render.yaml` IaC deployment |
| Containers | Docker | Multi-stage builds for both services |

## Prerequisites

### 1. Install the Render CLI

```bash
# macOS
brew install render

# Linux
curl -fsSL https://raw.githubusercontent.com/render-oss/cli/main/bin/install.sh | sh
```

Verify installation:
```bash
render --version
```

### 2. Sign in to Render

```bash
render login
```

This opens a browser window for OAuth. Sign up for a free account at [render.com](https://render.com) if you don't have one.

Verify authentication:
```bash
render whoami
```

### 3. GitHub Account

You need a GitHub account with repos accessible to Render. During your first Blueprint deploy, Render will prompt you to connect your GitHub account.

### 4. Local Development Tools

- **Docker**: Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) for local testing
- **Node.js 20+**: For frontend development (`brew install node`)
- **Python 3.12+**: For backend development (`brew install python@3.12`)
- **Poetry**: For Python dependency management (`pip install poetry`)
- **Git**: For version control

### 5. VS Code with GitHub Copilot

This framework is designed to work with VS Code and GitHub Copilot Chat. Open this repo as a workspace in VS Code.

## Quick Start

1. **Clone this repo and open in VS Code:**
   ```bash
   git clone <your-repo-url>
   cd copilot-render-agent
   code .
   ```

2. **Ask Copilot to create an app:**

   In Copilot Chat, say something like:
   > Create a new app called "my-portfolio" — a personal portfolio site with a blog section backed by a Django API.

3. **The agent will:**
   - Scaffold `apps/my-portfolio/` with frontend, backend, and render.yaml
   - Customize the code based on your description
   - Guide you through deployment

4. **Deploy:**
   ```bash
   cd apps/my-portfolio
   git init && git add . && git commit -m "Initial commit"
   # Create a GitHub repo and push
   gh repo create my-portfolio --public --push --source=.
   # Validate the blueprint
   render blueprints validate
   # Deploy via Dashboard
   # Open: https://dashboard.render.com/blueprint/new?repo=https://github.com/YOUR_USER/my-portfolio
   ```

## Project Structure

```
copilot-render-agent/
├── .github/                     # Copilot customization files
│   ├── copilot-instructions.md  # Project-wide agent instructions
│   ├── agents/                  # Custom agent definitions
│   ├── skills/                  # scaffold-app, deploy-to-render
│   ├── prompts/                 # new-app, deploy prompts
│   └── instructions/            # File-specific instructions
├── README.md                    # This file
├── templates/                   # App scaffolding templates
│   ├── backend/                 # Django project template
│   │   ├── Dockerfile
│   │   ├── pyproject.toml
│   │   ├── poetry.toml
│   │   ├── manage.py
│   │   └── config/              # Django settings, urls, wsgi
│   ├── frontend/                # Next.js project template
│   │   ├── Dockerfile
│   │   ├── package.json
│   │   └── src/                 # App Router pages
│   ├── render.yaml.template     # Render Blueprint template
│   └── env.example              # Environment variable reference
└── apps/                        # Your created apps live here
    └── .gitkeep
```

## Templates

### Backend Template
- Django 5 with DRF, CORS headers, Whitenoise
- PostgreSQL connection via environment variables
- Poetry for dependency management
- `initadmin` management command for initial superuser
- Health check endpoint at `/health/`
- Dockerfile: Python 3.12 slim, multi-stage not needed (slim enough)

### Frontend Template
- Next.js 14 with App Router
- TailwindCSS 4 for styling
- Standalone output for Docker deployment
- `NEXT_PUBLIC_API_URL` for backend API connection
- Dockerfile: Node 20 alpine, multi-stage build

### Render Blueprint
- Backend web service (Docker, free plan)
- Frontend web service (Docker, free plan)
- PostgreSQL database (free plan)
- Environment variables with cross-service references

## Deployment Options

### Option A: Blueprint (Recommended)
Best for: Multi-service apps (frontend + backend + database)

1. Push code to GitHub
2. Validate: `render blueprints validate`
3. Open Dashboard: `https://dashboard.render.com/blueprint/new?repo=<REPO_URL>`
4. Fill in any secrets marked `sync: false`
5. Click "Apply"

### Option B: Render CLI Direct
Best for: Quick iterations, single services

```bash
# Create backend service
render services create \
  --name myapp-backend \
  --type web_service \
  --runtime docker \
  --repo https://github.com/user/repo \
  --root-directory backend \
  --plan free \
  --output json

# Create frontend service
render services create \
  --name myapp-frontend \
  --type web_service \
  --runtime docker \
  --repo https://github.com/user/repo \
  --root-directory frontend \
  --plan free \
  --output json
```

## Environment Variables

### Backend
| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Generated on Render |
| `DEBUG` | Debug mode | `False` in production |
| `ALLOWED_HOSTS` | Comma-separated hosts | `.onrender.com` |
| `DATABASE_URL` | PostgreSQL connection URL | From Render DB |
| `DB_NAME` | Database name | From DATABASE_URL |
| `DB_USER` | Database user | From DATABASE_URL |
| `DB_PASSWORD` | Database password | From DATABASE_URL |
| `DB_HOST` | Database host | From DATABASE_URL |
| `DB_PORT` | Database port | `5432` |
| `CORS_ALLOWED_ORIGINS` | Frontend URL(s) | Frontend Render URL |
| `CSRF_TRUSTED_ORIGINS` | Trusted origins | Frontend Render URL |
| `DJANGO_SUPERUSER_USERNAME` | Admin username | `admin` |
| `DJANGO_SUPERUSER_PASSWORD` | Admin password | Set in Dashboard |
| `DJANGO_SUPERUSER_EMAIL` | Admin email | `admin@example.com` |

### Frontend
| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | Backend Render URL |

## Free Tier Limitations

- Services spin down after 15 minutes of inactivity
- First request after spin-down takes ~30 seconds (cold start)
- 750 hours/month of free usage
- PostgreSQL free tier: 1 GB storage, expires after 90 days
- See [Render free tier docs](https://render.com/docs/free)

## Troubleshooting

### Deploy fails with "build error"
- Check Docker build locally: `docker build -t test ./backend`
- Verify all dependencies are in pyproject.toml / package.json
- Check for hardcoded paths or missing env vars

### Backend returns 500
- Check logs: `render logs` (select service)
- Verify DATABASE_URL is set correctly
- Ensure migrations have run (they run automatically via Dockerfile CMD)

### Frontend can't reach backend
- Verify `NEXT_PUBLIC_API_URL` is set to the backend's Render URL
- Check CORS_ALLOWED_ORIGINS includes the frontend URL
- Ensure backend is healthy: `curl https://<backend>.onrender.com/health/`

### Service stuck in "deploying"
- Check build logs in Render Dashboard
- Free tier builds can take 5-10 minutes
- Docker builds require enough memory (keep images small)
