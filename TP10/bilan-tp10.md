# TP10 — Bilan de vérification

Les cinq tests du sujet passent. Les contrôles ont donné HTTP 404 pour la route inconnue, 405 pour la méthode interdite et 422 pour le corps incomplet. La variante sécurisée renvoie 401 sans clé ou avec une clé invalide, 200 avec une clé valide et 422 pour nuit = 7. Le contrôle unitaire au seuil du compteur a confirmé HTTP 429. Un deuxième essai ASGI a envoyé 100 requêtes valides dans la même fenêtre : 60 HTTP 200, puis 40 HTTP 429. Les cinq tests existants passent aussi avec main_lent.py (cinq réussites).

| Profil HTTP | Requêtes / clients | Débit | Médiane | P95 |
|---|---:|---:|---:|---:|
| Modèle chargé une fois | 200 / 1 | 23 req/s | 42,8 ms | 64,4 ms |
| Modèle rechargé à chaque appel | 200 / 1 | 9 req/s | 103,8 ms | 137,9 ms |
| 1 worker | 400 / 20 | 29 req/s | 661,8 ms | 999,0 ms |
| 2 workers | 400 / 20 | 50 req/s | 373,5 ms | 732,0 ms |

Le rechargement multiplie la médiane par 2,43. Avec 20 clients, le deuxième worker multiplie le débit par 1,72. Le client du sujet a été exécuté sur des ports locaux libres, avec le modèle livré qui renvoie 0,6738. Le contrôle isolé avec l’artefact de référence a donné HTTP 200 et 0,8899. Aucun modèle existant n’a été remplacé.

Les contrôles Docker historiques attestent l’absence de .env et de brouillon.py dans l’image sécurisée, l’utilisateur app et l’écriture refusée dans /app/models. Restent les preuves comparatives des étapes 9 à 16, notamment les erreurs serveur et les journaux en conditions de déploiement. Le moteur Docker n’était pas accessible pendant cette reprise.

[Tests](reports/tp10-tests.txt) · [Performances](reports/tp10-performances.txt) · [Statuts HTTP](reports/tp10-controles-http.txt)

### Validation HTTPS locale

Le 22 décembre, un client a appelé POST /v1/predict sur l’API sécurisée avec le certificat de confiance local et la vérification TLS et du nom d’hôte activées. La requête authentifiée a renvoyé HTTP 200. Le modèle livré (version 1.0.0) a renvoyé fraude vraie, probabilité 0,6738 et référence d9365cdd. Le serveur de test a ensuite été arrêté. Cet essai valide le transport HTTPS local. Les preuves comparatives de déploiement en conteneur restent à produire.

## Comparaison Flask et FastAPI (étape 2)

Un test local a envoyé un montant non numérique aux deux prototypes. Flask a renvoyé HTTP 500 et a journalisé l’erreur. FastAPI a renvoyé HTTP 422 et a identifié le champ montant. Le test comparatif est passé.

## Validation du journal en conteneur

Le 23 décembre, une prédiction authentifiée sur l’image sécurisée existante a répondu HTTP 200. La clé de test éphémère était absente des journaux du conteneur. Ce contrôle couvre la journalisation de cette requête réussie.

## Confidentialité des erreurs internes (étape 14)

Le [test défensif](tests/verifier_erreur_interne.py) simule une exception du modèle sur une transaction valide et authentifiée. Le client reçoit HTTP 500 et le corps générique Internal Server Error. Le test local est passé. Les démonstrations comparatives de sécurité restent distinctes de ce contrôle.
