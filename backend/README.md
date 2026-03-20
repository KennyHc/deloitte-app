# Backend — Flask REST API

Python 3.11 + Flask application exposing the REST API for the AI Control Panel.

## Structure

```
backend/
├── app/
│   ├── __init__.py         # Application factory (create_app)
│   ├── config.py           # Config classes
│   ├── extensions.py       # Shared extensions (db, jwt, migrate)
│   ├── api/                # Route blueprints
│   │   ├── auth.py         # POST /auth/login, /auth/register, /auth/refresh
│   │   ├── agents.py       # CRUD /api/agents
│   │   ├── keys.py         # CRUD /api/keys
│   │   ├── logs.py         # GET  /api/logs
│   │   └── stats.py        # GET  /api/stats
│   ├── models/             # SQLAlchemy models
│   │   ├── user.py
│   │   ├── agent.py
│   │   ├── api_key.py
│   │   └── log.py
│   └── services/           # Business logic (called by blueprints)
│       ├── auth_service.py
│       ├── agent_service.py
│       ├── key_service.py
│       └── log_service.py
├── tests/
│   ├── conftest.py         # Fixtures (test app, test client, seeded DB)
│   ├── test_auth.py
│   ├── test_agents.py
│   ├── test_keys.py
│   └── test_logs.py
├── migrations/             # Alembic migration files
├── requirements.txt
├── .env.example
└── run.py                  # Entry point
```

## Setup

```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # Fill in DATABASE_URL, SECRET_KEY, JWT_SECRET_KEY
flask db upgrade               # Run migrations
flask run                      # Starts on http://localhost:5000
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `FLASK_ENV` | `development` / `production` / `testing` |
| `SECRET_KEY` | Flask secret key |
| `DATABASE_URL` | PostgreSQL connection string |
| `JWT_SECRET_KEY` | Secret for signing JWTs |
| `JWT_ACCESS_TOKEN_EXPIRES` | Token lifetime in seconds (default 3600) |

## API Endpoints

### Auth
| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/register` | Create account |
| POST | `/auth/login` | Get access + refresh tokens |
| POST | `/auth/refresh` | Rotate access token |
| POST | `/auth/logout` | Revoke refresh token |

### Agents
| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/agents` | List agents (paginated) |
| POST | `/api/agents` | Register new agent |
| GET | `/api/agents/:id` | Get agent detail |
| PATCH | `/api/agents/:id` | Update config / toggle status |
| DELETE | `/api/agents/:id` | Deregister agent |

### API Keys
| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/keys` | List keys (value masked) |
| POST | `/api/keys` | Create key (plaintext returned once) |
| DELETE | `/api/keys/:id` | Revoke key |

### Logs
| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/logs` | List logs with filters |
| GET | `/api/logs/:id` | Get log detail |

### Stats
| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/stats` | Aggregate dashboard metrics |

## Running Tests

```bash
pytest                  # run all tests
pytest --cov=app        # with coverage report
pytest tests/test_auth.py  # single module
```

## Code Style

```bash
flake8 app/             # linting
black app/              # formatting
```
