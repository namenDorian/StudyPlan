# Sauvegarde et restauration PostgreSQL

## Sauvegarde

- Programmer des sauvegardes régulières avec `pg_dump`.
- Stocker les sauvegardes sur un emplacement séparé de la base principale.
- Chiffrer les fichiers de sauvegarde et limiter leur accès.
- Conserver plusieurs points de restauration selon la politique d’exploitation.
- Ne jamais inclure les fichiers `.env` dans une sauvegarde de configuration.

## Restauration

- Restaurer d’abord vers une instance isolée.
- Vérifier l’intégrité de la base et la cohérence des migrations Alembic.
- Documenter la date, la source et le résultat de chaque restauration.
- Tester périodiquement une restauration complète.
- Ne remplacer la base active qu’après validation de la restauration.

Les commandes opérationnelles seront ajoutées lorsque l’instance PostgreSQL et l’environnement de déploiement seront définis.
