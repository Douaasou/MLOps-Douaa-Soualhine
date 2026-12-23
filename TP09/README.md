# TP09 — API et déploiement Kubernetes

Depuis ce dossier, le chemin par défaut reste models/model.pkl. Pour les étapes 7 et 14, utiliser la forêt de référence déjà entraînée, dont le score Benali est 0,8899. La copier sous un autre nom laisse le modèle existant disponible.

```powershell
$reference = Join-Path $env:USERPROFILE 'tp-mlops/mlartifacts/2/models/m-5bfe529f3004458c8574451eadeaa4e2/artifacts/model.pkl
New-Item -ItemType Directory -Path models -Force | Out-Null
if (!(Test-Path models/model-reference.pkl)) {
    Copy-Item -LiteralPath $reference -Destination models/model-reference.pkl
}

docker build --build-arg MODEL_PATH=models/model-reference.pkl -t fraude-api:1.0 .
docker build --build-arg API_VERSION=2.0 --build-arg MODEL_PATH=models/model-reference.pkl -t fraude-api:2.0 .
docker build --build-arg API_VERSION=2.1 --build-arg MODEL_PATH=models/modele.pkl -t fraude-api:2.1 .
```

Les trois images s’utilisent avec les commandes kind et kubectl du sujet. L’image 2.1 utilise volontairement un chemin absent pour l’étape sur la disponibilité et le retour arrière. En dehors de Docker, API_VERSION et MODEL_PATH peuvent aussi être définies dans l’environnement avant le lancement.

## Validations Docker et Kubernetes du 23 décembre

Dans un conteneur temporaire, le code API du TP et le modèle de référence monté en lecture seule ont renvoyé fraude vraie et 0,8899 pour Mme Benali. Dans un cluster kind temporaire, l’image existante fraude-api:1.0 a été chargée et les manifestes appliqués. Le déploiement a atteint 2 réplicas prêts sur 2 et le Service publiait les deux points de terminaison. La montée en charge, l’auto-réparation, la mise à jour et le retour arrière restent à vérifier.
