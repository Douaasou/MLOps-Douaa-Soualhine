# Rendu MLOps — Douaa Soualhine

**EMSI · Année universitaire 2026–2027**  
Date limite de remise : 23 décembre 2026 avant 14 h (heure de Casablanca).

Ce module couvre l’expérimentation, le versionnement des données, l’orchestration, l’explicabilité et le déploiement de modèles. Chaque dossier rassemble les travaux réalisés et les preuves disponibles.

| Travail | Objectif |
|---|---|
| [TP01](./TP01/) | Découverte de MLflow et du registre |
| [TP02](./TP02/) | Pipeline et règle de validation |
| [TP03](./TP03/) | Artefacts, signature et registre MLflow |
| [TP04](./TP04/) | Versionnement des données et reproduction DVC |
| [TP05](./TP05/) | AutoML, Orange et KNIME |
| [TP06](./TP06/) | AutoML H2O et FLAML, mise en service |
| [TP07](./TP07/) | Orchestration Prefect et supervision Node-RED |
| [TP08](./TP08/) | Explicabilité et contrôles du modèle |
| [TP09](./TP09/) | Conteneurisation Docker et Kubernetes |
| [TP10](./TP10/) | Construction et sécurisation d’une API REST |
| [TP11](./TP11/) | API et interfaces Flask, Django et Flutter |

- [TP de synthèse Médicaments](./TP-Synthese-Medicaments/) — comparaison d’algorithmes sur le référentiel CNOPS, pipeline MLflow, validation, registre et service d’inférence.
- [Présentation Sandouk](./Presentation-Sandouk.pptx) — support de soutenance.

## Exécution locale

- Ouvrir le dossier du TP concerné avant de lancer ses commandes. Activer un environnement Python adapté aux versions du fichier requirements.txt correspondant.
- Pour les TP d’entraînement, utiliser les scripts dans src/, les paramètres dans params.yaml lorsqu’ils sont présents et MLproject pour les pipelines MLflow. Pour DVC, configurer un stockage distant local avant d’utiliser dvc pull ou dvc repro. Les données de transactions sont synthétiques.
- Les dossiers TP09 à TP11 demandent un modèle local au chemin models/model.pkl, ou api/models/model.pkl pour le TP11, avant de lancer l’API ou de construire l’image. Les modèles volumineux et états des services sont conservés hors dépôt.
- Pour les TP10 et TP11, copier le fichier .env.example au bon emplacement en .env et renseigner des valeurs locales inédites. Pour Flutter, fournir la clé de démonstration locale via --dart-define=TP11_API_KEY et suivre les commandes du README du TP11. Les clients doivent rester sur un environnement de démonstration local.
- Ouvrir les workflows Orange ou KNIME depuis workflows/ et réassocier les chemins des données sur la machine utilisée. Le workflow KNIME est fourni avec sa configuration et sans sorties d’exécution volumineuses.
- Pour le projet Médicaments, suivre [son README](./TP-Synthese-Medicaments/README.md). Le référentiel brut CNOPS est fourni avec son attribution.

Les captures reflètent les exécutions d’origine. Les configurations privées ont été retirées ou remplacées par des paramètres locaux dans cette copie de remise.
