# Rapport de validation technique — StudyPlan V2

Date de validation documentaire : 21 décembre 2026

## Objet

Ce rapport compare les décisions techniques validées avec le cahier des charges, la documentation technique et les huit skills StudyPlan. Il ne lance aucune installation et ne constitue pas le début du développement fonctionnel.

## Décisions validées

- React, TypeScript et Vite.
- PostgreSQL.
- SQLAlchemy et Alembic dans `backend/alembic/`.
- Domaines indépendants `recovery` et `notifications`.
- Sessions côté serveur, Argon2id, cookies HttpOnly, Secure en production et SameSite=Lax.
- Protection CSRF, expiration, révocation et récupération sécurisée des comptes.
- Fuseau par défaut `Africa/Ouagadougou`, choix individuel du fuseau et stockage UTC.
- Chronomètre jamais interrompu automatiquement à minuit, pauses exclues du temps actif.
- Une seule séance historique lors d’un passage à minuit, avec répartition de la durée active entre les journées concernées.
- PyMuPDF, Tesseract OCR et Pillow avec prise en charge du français et de l’anglais.
- Playwright avec Chromium pour les exports PDF et PNG.

## Vérification avec les huit skills

Les décisions respectent les responsabilités de `studyplan-project`, `studyplan-frontend`, `studyplan-backend-fastapi`, `studyplan-database`, `studyplan-scheduling-engine`, `studyplan-progress-evaluation`, `studyplan-recovery` et `studyplan-testing`.

La planification académique reste prioritaire. Les activités personnelles et les rattrapages ne sont jamais ajoutés automatiquement. Les temps planifié, actif et validé restent distincts. Les migrations ont un seul emplacement. Les règles de temps et d’authentification restent testables côté backend.

## Compatibilité et précautions

Les choix sont compatibles entre eux. La conception détaillée devra encore préciser le stockage des segments actifs d’une séance traversant minuit, le mécanisme CSRF, les limites d’import des documents, la configuration de Tesseract et Chromium, les langues extraites et les formats exacts d’export.

## Questions encore ouvertes

- Hébergement et nom de domaine.
- Sauvegarde et restauration en production.
- Politique détaillée d’export et de suppression des données.
- Framework de tests frontend complémentaire, si nécessaire.
- Règles d’importation pour les documents complexes ou de mauvaise qualité.

Aucune dépendance n’a été installée et aucune fonctionnalité n’a été développée pendant cette validation.
