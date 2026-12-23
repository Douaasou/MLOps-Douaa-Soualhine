# Rendu MLOps — Douaa Soualhine

**EMSI · Année universitaire 2026–2027**  
Date limite de remise : 23 décembre 2026 avant 14 h (heure de Casablanca).

Ce module couvre l’expérimentation, le versionnement des données, l’orchestration, l’explicabilité et le déploiement de modèles. Chaque dossier rassemble les travaux réalisés et les preuves disponibles.

| TP | Intitulé | Code source | Validation | Résultats | Compte rendu |
|---|---|---|---|---|---|
| TP01 | Découverte de MLflow | [Entraînement](TP01/src/train.py) | Validé | [Comparaison des runs](TP01/reports/tp01-comparaison-mlflow.png), [registre](TP01/reports/tp01-registre-mlflow.png) | [Compte rendu](TP01/reports/tp01-compte-rendu.md) |
| TP02 | Pipeline et seuil de validation | [Pipeline](TP02/pipeline.py), [MLproject](TP02/MLproject) | Validé | [Run parent](TP02/reports/tp02-parent-mlflow.jpg), [refus](TP02/reports/tp02-refus-mlflow.jpg) | [Compte rendu](TP02/reports/tp02-compte-rendu.md) |
| TP03 | Artefacts, signature et registre MLflow | [Entraînement](TP03/src/train_complet.py) | Validé | [Modèle](TP03/reports/tp03-modele-mlflow.jpg), [registre](TP03/reports/tp03-registre-mlflow.jpg) | [Compte rendu](TP03/reports/tp03-compte-rendu.md) |
| TP04 | Versionnement des données avec DVC | [Pipeline DVC](TP04/dvc.yaml), [préparation](TP04/src/preparer.py) | Validé | [Reproduction](TP04/reports/tp04-repro-dvc.txt), [expériences](TP04/reports/tp04-experiences-dvc.txt) | [Compte rendu](TP04/reports/tp04-compte-rendu.md) |
| TP05 | AutoML, Orange et KNIME | [Orange](TP05/workflows/fraude-tp5.ows), [KNIME](TP05/workflows/tp5-fraude.knwf), [AutoML](TP05/src/automl.py) | Partiel. Orange vérifié. Export KNIME en attente. | [Orange](TP05/reports/tp05-orange-apres.png), [matrice de confusion](TP05/reports/tp05-orange-confusion.jpg) | [Comparatif](TP05/reports/comparatif.md) |
| TP06 | AutoML H2O et FLAML | [H2O](TP06/src/h2o_automl.py), [FLAML](TP06/src/flaml_automl.py) | Partiel. Classement H2O reproduit sous Windows. Capture Flow et vérification XGBoost en attente. | [Classement H2O (CSV)](TP06/reports/tp06-classement-h2o-reproduction.csv), [Comparaison](TP06/reports/tp6_comparaison.md), [importances H2O](TP06/reports/tp06-h2o-flow-importances.jpg), [registre](TP06/reports/tp06-registre-mlflow.jpg) | [Compte rendu](TP06/reports/compte-rendu.md) |
| TP07 | Orchestration Prefect et Node-RED | [Flux Prefect](TP07/flow_mlops.py), [flux Node-RED](TP07/nodered/flows.json) | Validé | [Planification Prefect](TP07/reports/tp07-prefect-planification.jpg), [service Node-RED](TP07/reports/tp07-nodered-service.jpg) | [Synthèse](TP07/reports/tp7_synthese.md) |
| TP08 | Explicabilité du modèle | [H2O](TP08/src/h2o_xai.py), [Orange](TP08/workflows/explication-tp8.ows) | Partiel. Orange documenté. H2O/XGBoost en attente. | [Canevas Orange](TP08/reports/tp08-orange-canevas.jpg), [SHAP](TP08/reports/shap_benali.png) | [Compte rendu](TP08/reports/TP8_Compte_rendu_Douaa_Soualhine.md) |
| TP09 | Docker et Kubernetes | [API](TP09/api/main.py), [Dockerfile](TP09/Dockerfile), [Kubernetes](TP09/k8s/deployment.yaml) | Validé. Docker avec le modèle de référence, montée en charge, auto-réparation, mise à jour progressive et retour arrière vérifiés. | [Docker et Kubernetes](TP09/README.md#validations-docker-et-kubernetes-du-23-décembre), [essais Docker antérieurs](TP09/reports/tp9/etape07_tests_docker.txt) | [Compte rendu](TP09/TP9_Douaa_Soualhine_Compte_rendu.docx), [questions-réponses](TP09/Questions-Reponses.pdf) |
| TP10 | Sécurisation d’une API REST | [API sécurisée](TP10/api/main_securisee.py), [Dockerfile](TP10/Dockerfile), [test comparatif](TP10/tests/comparer_validation.py), [test des erreurs internes](TP10/tests/verifier_erreur_interne.py) | Partiel. Validation des entrées comparée en local. HTTPS, authentification et limite de requêtes vérifiés localement. Prédiction authentifiée et journal vérifiés en conteneur. Réponse HTTP 500 générique vérifiée localement. Comparaisons de sécurité restantes. | [Contrôles HTTP](TP10/reports/tp10-controles-http.txt), [mesures](TP10/reports/tp10-performances.txt) | [Bilan](TP10/bilan-tp10.md) |
| TP11 | API et interfaces Flask, Django et Flutter | [API](TP11/api/api/main.py), [Flask](TP11/web_flask/app.py), [Django](TP11/web_django/), [Flutter](TP11/app_fraude/lib/main.dart) | Validé. Interfaces et CORS vérifiés. Score de référence de 0,8899 confirmé sous Docker. | [Flutter et modèle de référence](TP11/tp11-flutter-benali-reference.jpg), [console CORS](TP11/tp11-console-cors.png) | [Bilan](TP11/bilan-tp11.md) |

- [TP de synthèse Médicaments](./TP-Synthese-Medicaments/) ([compte rendu](./TP-Synthese-Medicaments/Compte-rendu.pdf)) — comparaison d’algorithmes sur le référentiel CNOPS, pipeline MLflow, validation, registre et service d’inférence.
- [Présentation Sandouk](./Presentation-Sandouk.pptx) — support de soutenance.

## Exécution locale

- Ouvrir le dossier du TP concerné avant de lancer ses commandes. Activer un environnement Python adapté aux versions du fichier requirements.txt correspondant.
- Pour les TP d’entraînement, utiliser les scripts dans src/, les paramètres dans params.yaml lorsqu’ils sont présents et MLproject pour les pipelines MLflow. Pour DVC, configurer un stockage distant local avant d’utiliser dvc pull ou dvc repro. Les données de transactions sont synthétiques.
- Les dossiers TP09 à TP11 demandent un modèle local au chemin models/model.pkl, ou api/models/model.pkl pour le TP11, avant de lancer l’API ou de construire l’image. Les modèles volumineux et états des services sont conservés hors dépôt.
- Pour les TP10 et TP11, copier le fichier .env.example au bon emplacement en .env et renseigner des valeurs locales inédites. Pour Flutter, fournir la clé de démonstration locale via --dart-define=TP11_API_KEY et suivre les commandes du README du TP11. Les clients doivent rester sur un environnement de démonstration local.
- Ouvrir les workflows Orange ou KNIME depuis workflows/ et réassocier les chemins des données sur la machine utilisée. Le workflow KNIME est fourni avec sa configuration et sans sorties d’exécution volumineuses.
- Pour le projet Médicaments, suivre [son README](./TP-Synthese-Medicaments/README.md). Le référentiel brut CNOPS est fourni avec son attribution.

Les captures reflètent les exécutions d’origine. Les configurations privées ont été retirées ou remplacées par des paramètres locaux dans cette copie de remise.
