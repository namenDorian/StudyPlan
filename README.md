# StudyPlan V2

Le projet est organisé en frontend React et backend FastAPI. Les fonctionnalités métier seront ajoutées domaine par domaine après vérification de cette base.

## Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Le frontend utilise React, TypeScript, Vite, React Router, TanStack Query, Vitest, React Testing Library et Playwright.

## Backend

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

La route technique `/health` permet de vérifier le démarrage de FastAPI.

## Base PostgreSQL

PostgreSQL doit être disponible avant les migrations. Les migrations se trouvent exclusivement dans `backend/alembic/`.

```powershell
cd backend
alembic upgrade head
```

## Tests

```powershell
cd backend
pytest
cd ..\frontend
npm.cmd run test
```

Les secrets restent dans des fichiers `.env` ignorés par Git.
