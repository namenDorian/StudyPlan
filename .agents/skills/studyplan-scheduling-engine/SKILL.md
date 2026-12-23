---
name: studyplan-scheduling-engine
description: Conçoit le moteur déterministe de planification académique et personnelle de StudyPlan.
---

# StudyPlan Scheduling Engine

## Mission
Générer un planning réalisable à partir des cours, engagements fixes, disponibilités, contraintes de repos, tâches, échéances et priorités. Le moteur ne dépend pas d'une IA générative.

## Approche
La piste retenue est un CSP (problème de satisfaction de contraintes) résolu par backtracking, avec heuristiques de sélection et éventuellement une solution initiale gloutonne si elle est utile. Ne pas prétendre qu'une stratégie gloutonne garantit une solution globale.

## Ordre de planification
1. Placer et protéger les cours universitaires.
2. Respecter engagements fixes, indisponibilités et repos.
3. Planifier devoirs, TP, préparation des examens et révisions selon échéances et priorités.
4. Après validation de la planification académique, calculer le temps restant.
5. Proposer les séances de projets et compétences dans les créneaux restants.

## Contraintes strictes
- Aucun chevauchement.
- Respect des cours et engagements fixes.
- Respect des indisponibilités.
- Respect des durées nécessaires.
- Respect des règles de repos validées.
- Ne pas placer une activité dans un créneau qui n'est pas disponible.

## Préférences souples
- Répartir le travail de façon équilibrée.
- Favoriser les échéances proches et priorités élevées.
- Respecter les préférences horaires lorsque possible.
- Éviter les séances excessivement longues ou fragmentées si la règle produit le permet.

## Semaine indépendante
Ne jamais recopier automatiquement les cours de la semaine précédente. Les modèles ou duplications manuelles, s'ils sont ajoutés, doivent être une action explicite de l'étudiant.

## Faisabilité
Présenter demandé, disponible, placé et non placé. Expliquer les conflits et les compromis. Ne jamais supprimer silencieusement une activité ni modifier une priorité sans confirmation.

## Tests indispensables
Cas sans solution, solution partielle, cours qui se chevauchent, activité trop longue, échéance proche, passage de minuit, disponibilités insuffisantes et conflits entre demandes académiques et personnelles.
