---
name: studyplan-progress-evaluation
description: Implémente le suivi des séances, les calculs de progression et les visualisations des projets et compétences.
---

# StudyPlan Progress & Evaluation

## Concepts à distinguer
- Temps prévu : durée planifiée.
- Temps actif : durée mesurée par le chronomètre hors pauses.
- Temps validé : durée confirmée et retenue dans les statistiques.
- Avancement du projet : progression de ses tâches ou jalons selon une règle explicitement définie.
- Niveau de compétence : évaluation de maîtrise, distincte du temps consacré.

Ne jamais présenter ces mesures comme interchangeables.

## Chronomètre
Prévoir démarrer, pause, reprendre et terminer. Les pauses ne comptent pas comme travail actif. Prévenir les doubles sessions et gérer proprement les interruptions et reprises.

## Validation et clôture quotidienne
- Tant que la journée est ouverte, le résultat est provisoire.
- Une séance partiellement réalisée peut être complétée avant la clôture.
- À la clôture, calculer le temps réalisé et le manque par rapport au temps prévu.
- Mettre à jour les indicateurs définitifs seulement après clôture.
- La règle exacte de clôture et le fuseau horaire doivent être explicitement définis ; ne pas les inventer.

## Calculs
Pour une période donnée, le taux de réalisation horaire est calculé à partir du temps validé divisé par le temps prévu, avec traitement explicite du cas où le temps prévu vaut zéro.
Le pourcentage de tâches terminées doit suivre une règle documentée. Si les tâches ont des poids, ces poids doivent être définis et visibles ; ne pas inventer une pondération cachée.

## Graphiques
Respecter les références validées : graphique Glassplanner pour les tendances temporelles, Project Overview pour les projets et Skills pour les compétences.
Permettre de comprendre la période, les unités, le prévu, le réalisé et la tendance. Ne pas afficher une baisse définitive pendant une journée encore ouverte.

## Fiabilité
Les agrégations doivent être cohérentes avec les séances validées et l'historique. Tester les périodes vides, les changements de fuseau, les séances traversant minuit et les corrections autorisées.
