# Variables d’environnement StudyPlan V2

## Racine

`.env.example` documente les variables générales. Les fichiers `.env` réels sont ignorés par Git.

## Frontend

`frontend/.env.example` contient uniquement `VITE_API_BASE_URL`. Aucune donnée secrète ne doit être exposée au navigateur.

## Backend

`backend/.env.example` contient l’URL PostgreSQL, le fuseau par défaut et les options de session. Les valeurs de production doivent être injectées par l’environnement d’exécution.
