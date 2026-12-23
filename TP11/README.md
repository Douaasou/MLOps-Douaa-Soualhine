# TP 11 - Projet fraude : modele, API REST, applications web et mobile

Le parcours mobile choisi est **Flutter** (`app_fraude/`). Le dossier
`app_mobile/` est un essai Expo non retenu pour la livraison.

## Prerequis

- Python et l'environnement `.venv` du projet parent
- Flutter 3.x et Chrome pour le parcours principal
- Docker Desktop pour la partie conteneur

Copier `api/.env.example` vers `api/.env`, puis renseigner les deux valeurs locales. Pour passer la même clé au client, définir aussi `$env:API_KEY` dans le terminal de lancement.

```text
API_KEY=<clé locale à définir>
DJANGO_SECRET_KEY=<secret Django local à définir>
ORIGINES_WEB=http://localhost:8081,http://localhost:8082
```

## API (port 8000)

Depuis `tp11-projet/api` :

```powershell
..\..\.venv\Scripts\Activate.ps1
uvicorn api.main:app --host 0.0.0.0 --port 8000 --env-file .env
python appel.py POST http://localhost:8000/v1/predict --cle $env:API_KEY
python verifier_cors.py
```

Ou dans un conteneur, depuis `tp11-projet` :

```powershell
docker build -t fraude-api:tp11 api
docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env fraude-api:tp11
```

Apres une modification de `.env`, redemarrer l'API ou le conteneur.

## Applications web

Depuis `tp11-projet` avec l'environnement Python active :

```powershell
# Flask : le modele est charge directement dans le site
flask --app web_flask/app run --port 5000

# Django : le site appelle l'API et conserve un historique
Set-Location web_django
python manage.py migrate
python manage.py runserver 8080
```

L'administration Django est disponible sur `http://localhost:8080/admin/` apres
`python manage.py createsuperuser`.

## Application Flutter

Depuis `tp11-projet/app_fraude` :

```powershell
flutter pub get
flutter analyze
flutter run -d chrome --web-port 8082 --dart-define=TP11_API_KEY=$env:API_KEY
```

Dans Chrome, `lib/config.dart` choisit `http://localhost:8000`. Dans un
emulateur Android, il choisit `http://10.0.2.2:8000`. Pour un telephone reel,
remplacer cette derniere adresse par l'IPv4 du poste sur le meme reseau Wi-Fi.

## Contrat

`POST /v1/predict`, avec l'en-tete `X-API-Key` :

```json
{"montant": 1800, "anciennete": 30, "freq_24h": 4, "nuit": 1}
```

La reponse contient `fraude`, `probabilite`, `version_modele` et `id_requete`.
Le dossier de Mme Benali doit donner une probabilite de `0.8899`.

## Ports

| Service | Port |
|---|---:|
| API | 8000 |
| Flask | 5000 |
| Django | 8080 |
| Expo web | 8081 |
| Flutter web | 8082 |
| Serveur muet de test | 8998 |

## Modèle de référence et variantes Flask

Le modèle local déjà livré reste au chemin par défaut. Pour retrouver le point de contrôle Benali à 0,8899 sans écraser ce fichier, utiliser la copie nommée ci-dessous. Le modèle n’est pas dans le dépôt public.

Depuis ce dossier :

```powershell
$reference = Join-Path $env:USERPROFILE 'tp-mlops/mlartifacts/2/models/m-5bfe529f3004458c8574451eadeaa4e2/artifacts/model.pkl
New-Item -ItemType Directory -Path api/models -Force | Out-Null
if (!(Test-Path api/models/model-reference.pkl)) {
    Copy-Item -LiteralPath $reference -Destination api/models/model-reference.pkl
}
# Dans le conteneur, WORKDIR vaut /app et le contenu de api/models se trouve dans models.
docker build -t fraude-api:tp11 api
docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env -e MODEL_PATH=models/model-reference.pkl fraude-api:tp11
```

Pour le parcours Flask depuis la racine du TP, définir MODEL_PATH à api/models/model-reference.pkl. La commande de l’étape 4 est flask --app web_flask/app_v1 run --port 5000. Arrêter ce serveur avant de lancer la version avec les bornes, flask --app web_flask/app run --port 5000. Le fichier requirements.txt à la racine inclut les dépendances Flask et Django.
