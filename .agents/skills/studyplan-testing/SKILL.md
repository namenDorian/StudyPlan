---
name: studyplan-testing
description: Définit la stratégie de tests et vérifie la qualité fonctionnelle, technique, visuelle et sécuritaire de StudyPlan.
---

# StudyPlan Testing & Quality

## Règle
Aucune fonctionnalité n'est considérée terminée uniquement parce que le code compile ou que la page s'affiche. Les comportements attendus doivent être testés.

## Niveaux de tests
- Tests unitaires de la logique métier et des calculs.
- Tests d'intégration API et base de données.
- Tests des parcours utilisateur.
- Tests frontend des interactions.
- Tests responsive et accessibilité.
- Tests de sécurité et d'autorisation.

## Scénarios prioritaires
### Planification
- semaine nouvelle vide ;
- aucune copie automatique de la semaine précédente ;
- cours qui se chevauchent ;
- disponibilités insuffisantes ;
- génération sans solution complète ;
- priorité académique sur projets et compétences ;
- validation et modification du planning.

### Progression
- chronomètre démarré, mis en pause et repris ;
- temps actif excluant les pauses ;
- séance partielle pendant une journée encore ouverte ;
- clôture et calcul du manque ;
- absence de baisse définitive avant clôture ;
- calculs cohérents sur plusieurs périodes.

### Rattrapages
- création après clôture d'une séance non réalisée ;
- insertion seulement après confirmation ;
- mode manuel au chronomètre ;
- aucune insertion automatique dans la semaine suivante.

### Sécurité
- un utilisateur ne peut pas lire ou modifier les données d'un autre ;
- routes privées protégées ;
- validation serveur ;
- absence de secrets dans le dépôt.

## Qualité de livraison
Avant de déclarer une étape terminée :
1. exécuter les tests pertinents ;
2. corriger les régressions ;
3. vérifier les cas limites ;
4. mettre à jour la documentation ;
5. résumer ce qui a été fait et ce qui reste à faire.

Ne jamais inventer un résultat de test. Signaler clairement les tests non exécutés.
