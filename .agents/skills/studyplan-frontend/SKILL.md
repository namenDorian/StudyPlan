---
name: studyplan-frontend
description: Conçoit et développe l'interface frontend StudyPlan avec une expérience responsive, accessible et cohérente avec la charte validée.
---

# StudyPlan Frontend

## Responsabilités
Développer les pages, composants, interactions et visualisations côté client. Respecter l'architecture frontend existante et éviter les duplications.

## Principes UX
- Interface professionnelle, distinctive et non générique.
- Prioriser la compréhension et l'action plutôt que la décoration.
- Formulaires courts : aucun champ sans utilité métier démontrée.
- Afficher clairement les états vide, chargement, succès et erreur.
- Confirmer les actions destructrices ou les changements importants.
- Prévoir desktop et mobile ; tester les mises en page aux différentes largeurs.
- Respecter l'accessibilité clavier, les libellés, le contraste et les états de focus.

## Identité visuelle
Appliquer la palette centrale StudyPlan : #1B2A49, #FFC845, #FFFFFF, #E6E8EE et #5B6475. Le fond du thème clair est blanc pur. Construire le thème sombre comme une variante dédiée.
Ne jamais modifier les fichiers des trois logos officiels. Utiliser la variante adaptée sans étirer ni recolorer les images.

## Graphiques
- Progression : s'inspirer précisément des références approuvées Glassplanner, Project Overview et Skills.
- Distinguer temps prévu, temps réellement validé, avancement d'un projet et évolution d'une compétence.
- Ne pas afficher une baisse définitive pour une journée encore ouverte.
- Les graphiques doivent avoir légendes, unités, périodes et états sans données compréhensibles.
- Les couleurs ne doivent pas être le seul moyen de transmettre une information.

## Intégration API
- Ne jamais considérer une validation frontend comme une sécurité suffisante.
- Gérer proprement erreurs réseau, réponses invalides et sessions expirées.
- Ne pas placer de secrets dans le code client.
- Éviter les données fictives en production ; isoler les mocks de développement.

## Qualité
- Réutiliser les composants et styles communs.
- Éviter les styles inline répétitifs et les valeurs de couleur dispersées.
- Tester les interactions et les cas limites.
- Vérifier les erreurs console et le comportement responsive avant livraison.
