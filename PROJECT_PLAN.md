# Project Plan — AI Control Panel

## Overview

The AI Control Panel is a web-based dashboard that gives Deloitte teams full visibility and control over their AI architecture: running agents, API keys, pipeline logs, and service health — all in one place.

---

## Phases

### Phase 1 — Foundation (Week 1–2)
> Goal: Working skeleton with auth and DB connected end-to-end.

**Backend**
- [ ] Initialize Flask app with factory pattern (`create_app`)
- [ ] Configure SQLAlchemy + PostgreSQL connection
- [ ] Define base models: `User`, `Agent`, `ApiKey`, `Log`
- [ ] Run initial Alembic migrations
- [ ] Implement JWT authentication (register, login, refresh, logout)
- [ ] Protect routes with `@jwt_required` decorator
- [ ] Set up project-level error handlers and response envelope

**Frontend**
- [ ] Scaffold Vue 3 + Vite project
- [ ] Install and configure Vue Router, Pinia, Axios
- [ ] Create base layout: `Sidebar`, `Navbar`, shell views
- [ ] Build Login page and connect to `/auth/login` endpoint
- [ ] Implement route guards (redirect unauthenticated users)
- [ ] Store JWT in Pinia + persist to `localStorage`

---

### Phase 2 — Core Features (Week 3–5)
> Goal: All four main modules functional.

#### 2a — Dashboard
- [ ] `GET /api/stats` — aggregate counts (agents, requests, errors)
- [ ] `StatsCard` components (total agents, active, error rate, avg latency)
- [ ] Line chart: requests over time (Chart.js or ApexCharts)
- [ ] Recent logs widget (last 10 entries)

#### 2b — Agent Manager
- [ ] `GET /api/agents` — paginated list with filters (status, type)
- [ ] `POST /api/agents` — register a new agent
- [ ] `PATCH /api/agents/:id` — update config / toggle enabled
- [ ] `DELETE /api/agents/:id` — deregister agent
- [ ] `AgentTable` + `AgentForm` components
- [ ] Status badge (active / idle / error)

#### 2c — API Key Vault
- [ ] `GET /api/keys` — list keys (value masked)
- [ ] `POST /api/keys` — create key, return plaintext once
- [ ] `DELETE /api/keys/:id` — revoke key
- [ ] `KeyTable` + create modal with copy-to-clipboard

#### 2d — Logs Viewer
- [ ] `GET /api/logs` — filterable, paginated (agent, level, date range)
- [ ] `LogTable` with search bar, level filter chips, date picker
- [ ] Log detail drawer (full payload, stack trace if error)

---

### Phase 3 — Quality & Polish (Week 6–7)
> Goal: Production-ready code quality.

**Testing**
- [ ] Backend: pytest unit tests for services and API endpoints (>80% coverage)
- [ ] Frontend: Vitest unit tests for components and stores
- [ ] Integration tests for auth flow

**Error Handling**
- [ ] Global Flask error handlers (400, 401, 403, 404, 500)
- [ ] Axios interceptor for token refresh and error toasts on frontend

**UI Polish**
- [ ] Responsive layout (mobile-friendly sidebar collapse)
- [ ] Loading skeletons for all data-fetching views
- [ ] Empty states and error states for all tables

---

### Phase 4 — DevOps & Deployment (Week 8)
> Goal: CI/CD pipeline live, app deployable to GCP.

- [ ] GitHub Actions: lint + test on every PR (backend & frontend)
- [ ] `Dockerfile` for backend, `Dockerfile` for frontend (nginx)
- [ ] `docker-compose.yml` for local full-stack dev
- [ ] GCP Cloud Run deployment config (backend)
- [ ] GCP Firebase Hosting or Cloud Run config (frontend)
- [ ] Environment variable management via GCP Secret Manager

---

## Module Summary

| Module | Backend Endpoints | Frontend View |
|--------|------------------|---------------|
| Auth | `/auth/login`, `/auth/register`, `/auth/refresh` | `Login.vue` |
| Dashboard | `/api/stats` | `Dashboard.vue` |
| Agents | `/api/agents` (CRUD) | `Agents.vue` |
| API Keys | `/api/keys` (CRUD) | `ApiKeys.vue` |
| Logs | `/api/logs` (read + filter) | `Logs.vue` |

---

## Definition of Done

- All endpoints return consistent JSON envelope `{ data, error, status }`
- All routes protected by JWT (except `/auth/*`)
- Frontend consumes API via a centralized service layer (no raw `fetch` in components)
- All models have corresponding pytest tests
- GitHub Actions pipeline passes on `main`
