# Orbit — FastAPI authentication frontend

Responsive React + TypeScript authentication UI for the supplied FastAPI register/login endpoints.

## Requirements
- Node.js 20.19+ (or a current supported Node LTS)
- FastAPI backend running and reachable from the browser

## Run locally
```bash
npm install
cp .env.example .env
npm run dev
```
On Windows PowerShell, use `Copy-Item .env.example .env` instead of `cp`.

Set `.env` to the backend origin:
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_REGISTER_PATH=/register
VITE_LOGIN_PATH=/login
```
If your router is mounted with a prefix, include it in the paths, e.g. `/api/auth/register`.

Open the Vite URL printed in the terminal (normally http://localhost:5173).

## Production build
```bash
npm run build
npm run preview
```

## Project structure
```text
src/
  components/          Shared visual components
  config/              Environment configuration
  features/
    auth/              Auth screens, schemas, service and token storage
    workspace/         Post-login placeholder page
  lib/                 Shared API client
  routes/              Route guards
  types/               API contracts
  App.tsx
  main.tsx
  styles.css           Design tokens, layout and motion
```

## API contract currently assumed
The supplied route/service code indicates:
- `POST /register` with `{ "email": "...", "password": "..." }`
- `POST /login` with `{ "email": "...", "password": "..." }`
- Login success: `{ "access_token": "...", "email": "..." }`
- Register success: `{ "message": "...", "user_id": 123, "email": "..." }`

The API paths are configurable because the uploaded snippets do not show the router's final mount prefix. The frontend currently validates registration passwords at 8+ characters; align this with the backend's actual password policy if it differs.

## Backend integration checklist
1. Enable CORS for the frontend origin (e.g. `http://localhost:5173`) in FastAPI.
2. Confirm the router prefix and set `VITE_REGISTER_PATH` / `VITE_LOGIN_PATH`.
3. Confirm the Pydantic request and response schemas match the contracts above.
4. In the backend, return correct HTTP statuses for invalid credentials and duplicate emails. The frontend displays `detail` from FastAPI error responses.
5. For production authentication, prefer an HttpOnly, Secure, SameSite cookie flow where practical. This starter stores the bearer token in `sessionStorage`, which is simpler for an API-token prototype but remains accessible to JavaScript.
6. Attach the bearer token to future protected API calls through a shared API client; do not duplicate token logic across features.

## Notes about the supplied backend snippets
- In `create_user`, check the query result with `.scalar_one_or_none()` (or equivalent). A SQLAlchemy `Result` object itself is truthy, so `if exists:` can incorrectly behave as though an account already exists.
- In `user_logIn`, avoid catching every exception and converting it to HTTP 500. Preserve intentional `HTTPException` responses (such as 401) and only translate unexpected exceptions.
- The register route maps `ValueError` to 409, while the service snippet raises `HTTPException` for duplicate accounts. Make the duplicate-account behavior consistent.
