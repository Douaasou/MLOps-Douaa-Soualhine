# TP03 — Enregistrer modèles et artefacts dans MLflow

**Douaa Soualhine — Groupe 4**

## Registre et retour arrière

La version 1 est associée à `production` et la version 2 à `staging`. Dans la copie isolée du registre, j’ai déplacé `production` vers la version 2 puis restauré la version 1. Le même appel `mlflow.pyfunc.load_model('models:/fraude@production').predict(X)` a renvoyé `[1]` dans les deux cas. Le montant est passé sous forme de décimal (`8500.0`) pour respecter le type `double` de la signature.

![Les deux artefacts de l’exécution rf-500-16](tp03-artefacts-mlflow.jpg)

![Fichiers du modèle journalisé par la même exécution](tp03-modele-mlflow.jpg)

![Registre fraude avec trois versions et les alias staging et production](tp03-registre-mlflow.jpg)

MLflow 3.17 affiche les fichiers du modèle journalisé dans un onglet Artifacts distinct de celui du run. Les deux captures documentent cette séparation.

## Vérification HTTP

Service lancé avec `mlflow models serve -m models:/fraude@production -h 127.0.0.1 -p 8000 --env-manager local`. Les deux appels `curl.exe` ci-dessous ont ciblé `/invocations` en JSON le 19 décembre 2026.

```text
POST http://127.0.0.1:8000/invocations {"dataframe_records": [{"montant": 8500.0, "anciennete": 3, "freq_24h": 9, "nuit": 1}]}
HTTP 200 {"predictions": [1]}

POST http://127.0.0.1:8000/invocations {"dataframe_records": [{"montant": 8500.0, "anciennete": 3, "nuit": 1}]}
HTTP 400 INVALID_PARAMETER_VALUE / SCHEMA_ENFORCEMENT_FAILED
Message observé : Model is missing inputs ['freq_24h'].
```

La seconde requête omet `freq_24h` conformément au test de colonne absente demandé à l’étape 7. Les deux exemples imprimés dans le sujet reprennent le même corps complet.

## Réponses aux questions

1. `MLmodel` décrit le modèle, ses formats de chargement et sa signature. `requirements.txt` donne les dépendances Python. `input_example.json` fournit un exemple de données conforme pour tester le chargement et préparer un appel.
2. Une version identifie un modèle précis dans le registre. Un alias est un nom réaffectable à une version. Le service utilise `production` pour que le registre puisse désigner la version à charger lors du prochain démarrage, ou revenir à une version précédente sans changer la configuration du client.
3. Je retrouve l’identifiant de la requête et la version effectivement utilisée dans les journaux d’inférence. Dans MLflow, je consulte ensuite le run source, ses paramètres, son commit Git, sa version de données et son modèle packagé. Pour reproduire le score individuel, il faut également retrouver les entrées d’origine dans une source métier autorisée. Les métriques globales situent la performance du modèle sur le jeu de test.
4. Le commit Git rattache l’exécution au code exact. La version des données rattache l’exécution aux exemples exploités par ce code. Les deux tags permettent de diagnostiquer un écart de performance et de reconstruire les conditions d’entraînement.
5. La signature donne à l’équipe API les noms et types attendus, avec le type de retour. Elle permet de construire le contrat d’entrée et de rejeter plus tôt les données incompatibles, par exemple un champ requis absent ou un montant de type incorrect. Les bornes métier restent à définir dans l’API.
