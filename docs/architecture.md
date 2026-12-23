# Architecture technique StudyPlan V2

## Principes

StudyPlan sépare l’interface React, l’API FastAPI, les domaines métier, la persistance PostgreSQL, les intégrations documentaires et les tests. Aucun secret ne doit être versionné.

## Arborescence active

- `frontend/` contient React, TypeScript, Vite, React Router, TanStack Query et Vitest.
- `backend/app/domains/` contient les domaines backend indépendants.
- `backend/app/domains/planning/engine/` accueillera le moteur déterministe indépendant de FastAPI, React et SQLAlchemy.
- `backend/alembic/` est l’unique emplacement des migrations.
- `backend/alembic.ini` configure Alembic.
- `tests/` contient les tests backend, frontend, contrats et parcours complets.
- `StudyPlan_Dossier_Codex/` conserve les documents et logos originaux.

## Backend par domaines

Chaque domaine peut contenir `models.py`, `schemas.py`, `router.py`, `service.py` et `repository.py`. Un repository sera créé uniquement lorsqu’il apporte une séparation utile. Les routes ne contiennent pas de logique métier et les repositories ne contiennent pas de règles métier.

Les domaines prévus sont `auth`, `university`, `availability`, `activities`, `planning`, `projects`, `skills`, `time_tracking`, `progression`, `recovery` et `notifications`.

`recovery` reste indépendant et exige une confirmation explicite avant toute intégration dans le planning. `notifications` ne modifie jamais le planning automatiquement.

## Moteur de planification

Le moteur reçoit des données validées et renvoie une proposition déterministe avec activités placées, activités non placées et conflits. Il ne modifie jamais directement les données de l’étudiant.

## Configuration

La configuration générale est documentée dans `.env.example`. Le frontend utilise `frontend/.env.example` pour les variables publiques `VITE_*`. Le backend utilise `backend/.env.example` et `app/core/config.py`. Les secrets réels restent dans des fichiers `.env` ignorés par Git.

## Sécurité

Les sessions sont côté serveur. Les mots de passe utilisent Argon2id. Les cookies sont HttpOnly, SameSite=Lax et Secure en production. Les requêtes qui modifient les données utilisent un jeton CSRF lié à la session et une vérification de l’origine.

## Temps et fuseaux

Les instants sont stockés en UTC. Les bilans utilisent le fuseau de l’étudiant, avec `Africa/Ouagadougou` comme valeur par défaut. Une séance traversant minuit reste une seule séance historique. Le temps actif est réparti entre les journées locales et les pauses sont exclues.

## Base PostgreSQL

SQLAlchemy fournit la persistance et Alembic versionne les changements de schéma. La sauvegarde et la restauration sont décrites dans `docs/runbooks/sauvegarde-restauration.md`.

## Vérifications actuelles

Le squelette frontend produit un build Vite. Vitest exécute le test de shell. FastAPI démarre et répond à `/health`. Alembic est configuré, mais son exécution réelle attend une instance PostgreSQL disponible.
