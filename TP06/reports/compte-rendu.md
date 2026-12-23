# TP06 — AutoML et mise en service

[Tableau de comparaison](tp6_comparaison.md)

## Réponses

1. Un Stacked Ensemble combine les prédictions de plusieurs modèles au moyen d’un méta-apprenant. Expliquer une décision individuelle demande de rendre compte de cette combinaison et des variables qui influencent les modèles de base.
2. Le nombre de modèles borne la recherche, la graine facilite la comparaison et l’exclusion de Deep Learning réduit le coût. Un budget de 60 secondes rend le nombre d’essais dépendant de la machine et de sa charge.
3. La chaîne H2O fait intervenir le client Python, le serveur H2O et la conversion des données, en plus de la prédiction. Pour un paiement en temps réel, je privilégierais FLAML si son rappel et sa précision satisfont les seuils métier, après mesure du p95 sous charge.
4. `Object ... not found` indique que l’objet référencé n’est plus disponible côté H2O. Une requête de prédiction synthétique et régulière permettrait de surveiller le modèle, au-delà d’un simple test de disponibilité HTTP.
5. La forêt reste la référence F1. Le choix de production dépend aussi du rappel à un seuil exploitable, des faux positifs, de la latence, des dépendances et de la capacité à expliquer et surveiller les décisions.
6. Pour reconstruire H2O, il faut versionner les données et le découpage, le script et ses paramètres, la graine, les versions Python, H2O et Java, et conserver le paquet de modèle et les métriques du run.

## Registre et panne contrôlée du 21 décembre

![Versions FLAML v1 et H2O v2 avec l’alias production](tp06-registre-mlflow.jpg)

Avant la panne, les deux services ont répondu HTTP 200. Après l’arrêt du Java isolé, H2O a renvoyé HTTP 400 et FLAML a continué à répondre HTTP 200. Le premier essai de reprise sur 18100 a encore donné 400. Un nouveau processus MLflow sur le port libre 58038, après redémarrage de Java, a répondu HTTP 200, classe 1 et p1 = 0,9999879115. Restent les captures H2O Flow du classement et des importances.

## Importances H2O Flow récupérées

L’artefact existant a restauré ses modèles de base. Dans H2O Flow, le GBM GBM_1_AutoML_2_20261026_153717 affiche les importances dans cet ordre : montant, freq_24h, anciennete, nuit. Le classement d’origine et le journal AutoML ne font pas partie des éléments restaurés. 

![Importances du GBM existant dans H2O Flow](tp06-h2o-flow-importances.jpg)

## Reproduction du classement AutoML le 23 décembre 2026

H2O 3.46.0.12 sous Windows a classé 12 modèles par AUC, dont 10 modèles de base et 2 ensembles. Projet `AutoML_1_20261223_123907`. La validation croisée à cinq plis et la graine 42 sont confirmées par le journal AutoML. Le premier ensemble obtient une AUC de 0,987008, une log-loss de 0,092551 et un F1 de 0,8623 sur le jeu de test.

[Classement complet exporté depuis l’API H2O](tp06-classement-h2o-reproduction.csv). H2O a signalé XGBoost indisponible et l’a écarté. Cette reproduction est distincte du classement d’origine. La capture du classement dans H2O Flow et la lecture de la fiche XGBoost restent à produire. Le registre MLflow et les modèles existants ont été préservés.
