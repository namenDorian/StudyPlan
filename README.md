# StudyPlan

Organiser ses études, suivre ses progrès et atteindre ses objectifs.

## 1. Présentation du projet

StudyPlan est une application web conçue pour aider les étudiants à mieux organiser leur travail académique.

Entre les cours, les devoirs, les révisions et les examens, la gestion du temps et des priorités peut devenir difficile. StudyPlan a pour objectif de simplifier cette organisation en proposant un espace centralisé pour planifier les activités, gérer les tâches et suivre sa progression.

## 2. Objectifs

StudyPlan vise à :

- Faciliter l'organisation du travail académique.
- Aider les étudiants à mieux gérer leur temps.
- Encourager la régularité dans les études.
- Permettre le suivi des objectifs et des progrès.
- Favoriser l'autonomie et la productivité.

## 3. Fonctionnalités prévues

L'application a vocation à proposer :

- La planification des activités académiques.
- La gestion des devoirs et des révisions.
- La définition d'objectifs personnels.
- Le suivi de la progression.
- Une meilleure organisation du temps de travail.

Ces fonctionnalités seront développées progressivement.

## 4. Technologies utilisées

- React : interface utilisateur.
- TypeScript : développement du frontend.
- Vite : outil de développement frontend.
- Python : langage du backend.
- FastAPI : développement du backend.
- PostgreSQL : gestion de la base de données.
  
  
## 5. Structure du projet

Le projet est organisé en deux parties principales :

- `frontend/` : contient les éléments de l'interface utilisateur.
- `backend/` : contient la logique et les services de l'application.

## 6. Installation et démarrage

### Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

### Backend

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

### Base de données

StudyPlan utilise PostgreSQL. La base de données doit être disponible avant l'exécution des migrations.

Les migrations sont centralisées dans `backend/alembic/`.

## 7. Tests

Pour exécuter les tests du backend :

```powershell
cd backend
pytest
```

Pour les tests du frontend :

```powershell
cd frontend
npm.cmd run test
```

## 8. État du projet

StudyPlan est actuellement en cours de développement. La structure technique initiale est mise en place et les fonctionnalités seront intégrées progressivement.

## 9. Vision du projet

L'ambition de StudyPlan est de devenir un outil pratique et accessible qui accompagne les étudiants dans leur parcours académique, en les aidant à travailler de manière plus organisée, régulière et autonome.

---

StudyPlan — Une meilleure organisation pour une meilleure progression.