# AI Control Panel — Deloitte

A full-stack dashboard for monitoring and managing AI architecture services and agents.

## Stack

| Layer | Tech |
|-------|------|
| Backend | Python 3.11 + Flask |
| Frontend | Vue.js 3 + Vite |
| Database | PostgreSQL + SQLAlchemy |
| Auth | JWT |
| CI/CD | GitHub Actions |

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker (optional)

### With Docker
```bash
docker-compose up --build
```

### Manual Setup

**Backend**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # fill in your values
flask db upgrade
flask run
```

**Frontend**
```bash
cd frontend
npm install
cp .env.example .env.local  # fill in your values
npm run dev
```

## Project Structure

```
deloitte-app/
├── backend/        # Flask REST API
├── frontend/       # Vue.js SPA
├── .github/        # CI/CD workflows
├── docker-compose.yml
└── PROJECT_PLAN.md
```

## Documentation

- [Project Plan](./PROJECT_PLAN.md)
- [Architecture](./ARCHITECTURE.md)
- [Backend](./backend/README.md)
- [Frontend](./frontend/README.md)
