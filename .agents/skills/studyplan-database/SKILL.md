---
name: studyplan-database
description: Définit et maintient le modèle de données, les relations, les contraintes et les migrations de StudyPlan.
---

# StudyPlan Database

## Responsabilités
Concevoir un modèle relationnel cohérent, normalisé autant que nécessaire, avec contraintes d'intégrité et migrations versionnées.

## Principes
- Examiner le modèle existant avant de le modifier.
- Éviter les champs redondants et les données dérivables.
- Définir clairement propriétaire, relations, nullabilité, valeurs par défaut et suppressions.
- Ajouter des index pour les requêtes réellement fréquentes.
- Utiliser des contraintes d'intégrité pour les invariants importants.
- Ne jamais modifier manuellement une base de production sans migration documentée.
- Les migrations doivent être réversibles lorsque c'est raisonnablement possible.

## Domaines de données à couvrir
Utilisateurs et sessions ; semaines ; cours ; matières ; disponibilités et engagements fixes ; devoirs, TP et examens ; séances académiques ; projets et tâches ; compétences ; séances planifiées ; sessions de chronométrage ; temps validé ; progression ; rattrapages ; notifications ; préférences.

## Intégrité métier
- Chaque donnée privée appartient à un utilisateur.
- Une séance réalisée doit être traçable à son activité d'origine.
- Distinguer durée prévue, durée active mesurée et durée validée.
- Ne pas confondre avancement d'un projet, temps accompli et niveau de compétence.
- Conserver les éléments nécessaires à l'historique et aux statistiques.
- Les rattrapages doivent référencer l'activité source sans dupliquer inutilement ses informations.

## Migrations
- Générer et relire chaque migration.
- Tester l'application sur une base de développement.
- Documenter les migrations qui transforment ou suppriment des données.
- Ne jamais effacer des données existantes pour contourner un problème de schéma.
