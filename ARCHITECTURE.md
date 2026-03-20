# Architecture — AI Control Panel

## System Overview

```
┌─────────────────────────────────────────────────────┐
│                     Browser                         │
│              Vue.js 3 SPA (Vite)                    │
│   Views → Pinia Store → Axios → REST API            │
└──────────────────────┬──────────────────────────────┘
                       │ HTTPS / JSON
┌──────────────────────▼──────────────────────────────┐
│               Flask REST API                        │
│   Blueprints → Services → SQLAlchemy Models         │
└──────────┬───────────────────────┬──────────────────┘
           │                       │
  ┌────────▼────────┐   ┌──────────▼──────────┐
  │   PostgreSQL    │   │   GCP Services      │
  │   (primary DB)  │   │   (Cloud Run, etc.) │
  └─────────────────┘   └─────────────────────┘
```

---

## Backend

### Pattern: Application Factory + Blueprints

```
backend/
├── app/
│   ├── __init__.py         # create_app() factory
│   ├── config.py           # Config classes (Dev, Prod, Test)
│   ├── extensions.py       # db, jwt, migrate instances
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py         # Blueprint: /auth
│   │   ├── agents.py       # Blueprint: /api/agents
│   │   ├── keys.py         # Blueprint: /api/keys
│   │   ├── logs.py         # Blueprint: /api/logs
│   │   └── stats.py        # Blueprint: /api/stats
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── agent.py
│   │   ├── api_key.py
│   │   └── log.py
│   └── services/
│       ├── auth_service.py
│       ├── agent_service.py
│       ├── key_service.py
│       └── log_service.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_agents.py
│   ├── test_keys.py
│   └── test_logs.py
├── migrations/
├── requirements.txt
├── .env.example
└── run.py
```

### Data Models

```
User
├── id (UUID)
├── email (unique)
├── password_hash
├── role (admin | viewer)
└── created_at

Agent
├── id (UUID)
├── name
├── type (llm | embedding | classifier | ...)
├── status (active | idle | error)
├── config (JSONB)
├── owner_id → User
└── created_at

ApiKey
├── id (UUID)
├── name
├── key_hash          # stored hashed, shown plaintext once
├── last_used_at
├── owner_id → User
└── created_at

Log
├── id (UUID)
├── agent_id → Agent
├── level (info | warning | error)
├── message
├── payload (JSONB)  # full request/response or stack trace
└── created_at
```

### API Response Envelope

All endpoints return:
```json
{
  "data": { ... },
  "error": null,
  "status": 200
}
```

---

## Frontend

### Pattern: Feature-based component structure

```
frontend/
├── src/
│   ├── main.js
│   ├── App.vue
│   ├── router/
│   │   └── index.js        # Vue Router routes + guards
│   ├── stores/
│   │   ├── auth.js          # Pinia: user, token, login/logout
│   │   ├── agents.js        # Pinia: agent list, CRUD actions
│   │   ├── keys.js
│   │   └── logs.js
│   ├── services/
│   │   ├── http.js          # Axios instance + interceptors
│   │   ├── authService.js
│   │   ├── agentService.js
│   │   ├── keyService.js
│   │   └── logService.js
│   ├── views/
│   │   ├── Login.vue
│   │   ├── Dashboard.vue
│   │   ├── Agents.vue
│   │   ├── ApiKeys.vue
│   │   └── Logs.vue
│   ├── components/
│   │   ├── layout/
│   │   │   ├── AppSidebar.vue
│   │   │   ├── AppNavbar.vue
│   │   │   └── AppLayout.vue
│   │   ├── common/
│   │   │   ├── BaseButton.vue
│   │   │   ├── BaseInput.vue
│   │   │   ├── BaseTable.vue
│   │   │   ├── BaseBadge.vue
│   │   │   └── BaseModal.vue
│   │   ├── dashboard/
│   │   │   ├── StatsCard.vue
│   │   │   ├── RequestChart.vue
│   │   │   └── RecentLogs.vue
│   │   ├── agents/
│   │   │   ├── AgentTable.vue
│   │   │   └── AgentForm.vue
│   │   ├── keys/
│   │   │   ├── KeyTable.vue
│   │   │   └── KeyCreateModal.vue
│   │   └── logs/
│   │       ├── LogTable.vue
│   │       └── LogDetailDrawer.vue
│   └── assets/
│       └── styles/
│           └── main.css
├── public/
├── index.html
├── vite.config.js
├── package.json
└── .env.example
```

### State Management (Pinia)

Each store follows this pattern:
```
state   → raw data (list, selected item, loading, error)
actions → call service layer, commit to state
getters → derived data (filtered lists, counts)
```

No component calls `axios` directly — all API calls go through `services/`.

---

## CI/CD (GitHub Actions)

```
.github/workflows/
├── backend-ci.yml    # on PR: flake8 lint → pytest → coverage report
└── frontend-ci.yml   # on PR: eslint → vitest → build check
```

---

## Environment Variables

**Backend** (`.env`)
```
FLASK_ENV=development
SECRET_KEY=
DATABASE_URL=postgresql://user:pass@localhost:5432/aicp
JWT_SECRET_KEY=
```

**Frontend** (`.env.local`)
```
VITE_API_BASE_URL=http://localhost:5000
```
