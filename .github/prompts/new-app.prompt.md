---
description: "Create and deploy a new fullstack web app to Render"
agent: "fullstack-engineer"
---

Create a new fullstack web application and deploy it to Render.

## Steps
1. Ask for the app name (slug) and description if not provided
2. Use the scaffold-app skill to create the app from templates
3. Customize the frontend and backend based on the description
4. Use the deploy-to-render skill to deploy
5. Verify all services are live

App name: ${input:appName:App slug name (e.g. my-cool-app)}
Description: ${input:description:What does this app do?}
