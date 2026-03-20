# Frontend — Vue.js SPA

Vue 3 + Vite single-page application for the AI Control Panel dashboard.

## Structure

```
frontend/
├── src/
│   ├── main.js                  # App entry point
│   ├── App.vue                  # Root component
│   ├── router/
│   │   └── index.js             # Routes + navigation guards
│   ├── stores/                  # Pinia state management
│   │   ├── auth.js              # User session, login/logout
│   │   ├── agents.js            # Agent list and actions
│   │   ├── keys.js              # API key list and actions
│   │   └── logs.js              # Log list and filters
│   ├── services/                # API layer (all Axios calls live here)
│   │   ├── http.js              # Axios instance + interceptors
│   │   ├── authService.js
│   │   ├── agentService.js
│   │   ├── keyService.js
│   │   └── logService.js
│   ├── views/                   # Page-level components (one per route)
│   │   ├── Login.vue
│   │   ├── Dashboard.vue
│   │   ├── Agents.vue
│   │   ├── ApiKeys.vue
│   │   └── Logs.vue
│   ├── components/
│   │   ├── layout/
│   │   │   ├── AppLayout.vue    # Main shell (sidebar + navbar + slot)
│   │   │   ├── AppSidebar.vue   # Nav links, collapsible on mobile
│   │   │   └── AppNavbar.vue    # Top bar, user menu
│   │   ├── common/              # Reusable base components
│   │   │   ├── BaseButton.vue
│   │   │   ├── BaseInput.vue
│   │   │   ├── BaseTable.vue
│   │   │   ├── BaseBadge.vue
│   │   │   └── BaseModal.vue
│   │   ├── dashboard/
│   │   │   ├── StatsCard.vue    # Metric tile (count, icon, trend)
│   │   │   ├── RequestChart.vue # Line chart: requests over time
│   │   │   └── RecentLogs.vue   # Last 10 logs widget
│   │   ├── agents/
│   │   │   ├── AgentTable.vue   # Paginated table with status badges
│   │   │   └── AgentForm.vue    # Create / edit agent form
│   │   ├── keys/
│   │   │   ├── KeyTable.vue
│   │   │   └── KeyCreateModal.vue  # Shows plaintext key once after creation
│   │   └── logs/
│   │       ├── LogTable.vue
│   │       └── LogDetailDrawer.vue  # Slide-in with full payload / stack trace
│   └── assets/
│       └── styles/
│           └── main.css
├── public/
├── index.html
├── vite.config.js
├── package.json
└── .env.example
```

## Setup

```bash
npm install
cp .env.example .env.local   # set VITE_API_BASE_URL
npm run dev                  # starts on http://localhost:5173
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `VITE_API_BASE_URL` | Backend URL (e.g. `http://localhost:5000`) |

## Scripts

```bash
npm run dev       # dev server with HMR
npm run build     # production build → dist/
npm run preview   # preview production build locally
npm run lint      # ESLint
npm run test      # Vitest unit tests
```

## Key Conventions

- **No raw Axios in components.** All API calls go through `src/services/`.
- **No raw state in components.** All shared state lives in Pinia stores.
- **Base components** (`BaseButton`, `BaseTable`, etc.) are globally registered — use them everywhere instead of `<button>` or `<table>`.
- Route guards in `router/index.js` redirect unauthenticated users to `/login`.
- Axios interceptor in `http.js` handles token refresh (401 → refresh → retry) and shows error toasts globally.

## Routes

| Path | View | Auth required |
|------|------|---------------|
| `/login` | `Login.vue` | No |
| `/` | `Dashboard.vue` | Yes |
| `/agents` | `Agents.vue` | Yes |
| `/keys` | `ApiKeys.vue` | Yes (admin) |
| `/logs` | `Logs.vue` | Yes |
