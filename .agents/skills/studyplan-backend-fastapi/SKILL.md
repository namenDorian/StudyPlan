---
name: studyplan-backend-fastapi
description: Développe l'API et la logique métier backend de StudyPlan avec Python et FastAPI.
---

# StudyPlan Backend — FastAPI

## Responsabilités
Construire une API claire, validée, documentée et sécurisée. Garder la logique métier hors des routes lorsque cela améliore la séparation des responsabilités.

## Principes
- Utiliser les conventions et versions déjà établies dans le dépôt.
- Organiser routes, schémas, services et dépendances de manière cohérente.
- Valider toutes les entrées côté serveur.
- Retourner des erreurs cohérentes sans exposer les traces internes.
- Appliquer l'autorisation à chaque ressource appartenant à un utilisateur.
- Ne jamais faire confiance à un identifiant fourni par le client sans vérifier son propriétaire.
- Utiliser des transactions lorsque plusieurs écritures doivent rester cohérentes.
- Documenter les contrats API et les changements incompatibles.

## Authentification et sessions
Le projet envisage des sessions sécurisées avec cookies HTTPOnly. Respecter l'implémentation retenue dans le dépôt ; ne pas exposer les jetons ou secrets au JavaScript client.
Hacher les mots de passe avec une bibliothèque et un algorithme adaptés. Ne jamais stocker un mot de passe en clair.

## Règles métier
- Une semaine ne reçoit pas automatiquement les cours d'une semaine précédente.
- Les cours exigent seulement matière, jour/date, début et fin.
- Les activités académiques précèdent l'ajout des séances de projets et compétences.
- Le générateur ne doit pas supprimer silencieusement les heures demandées non planifiées.
- Les rattrapages sont indépendants du planning principal.
- Les séances et leurs temps validés doivent garder un historique fiable.

## Temps et dates
- Définir explicitement le fuseau horaire utilisé.
- Traiter les passages à minuit et les changements de date sans ambiguïté.
- Stocker les instants avec une convention cohérente ; documenter les conversions.
- Ne pas clôturer une journée sur la seule base d'une heure implicite non définie.

## Tests
Tester autorisations, validations, conflits, calculs de temps, transitions de statut, cas limites et erreurs.
