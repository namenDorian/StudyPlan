# Protection CSRF

La session est conservée côté serveur dans un cookie HttpOnly. Un jeton CSRF associé à la session est transmis par le frontend pour les requêtes qui modifient les données. Le backend vérifie le jeton, l’origine de la requête et l’utilisateur courant.

Les cookies utilisent SameSite=Lax et l’attribut Secure en production. Les sessions expirées ou révoquées ne peuvent plus être utilisées.

Les tests de sécurité couvriront l’absence de jeton, un jeton incorrect, une origine non autorisée et une session révoquée.
