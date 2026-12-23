# TP 11 - Bilan

Parcours mobile : **Flutter**  
Appareil principal : **navigateur Chrome, port 8082**

## Contrat (etape 3)

| Champ envoye | Type | Bornes | Champ renvoye | Type |
|---|---|---|---|---|
| `montant` | nombre reel | `> 0` et `<= 1 000 000` | `fraude` | booleen |
| `anciennete` | entier | `0` a `600` | `probabilite` | nombre reel |
| `freq_24h` | entier | `0` a `500` | `version_modele` | chaine |
| `nuit` | entier | `0` ou `1` | `id_requete` | chaine |

Codes verifies par le contrat : `200` succes, `401` cle absente ou invalide,
`422` donnees invalides et `429` limite de debit atteinte.

## Flask et Django (etapes 4 a 9)

| Test | Flask v1 | Flask v2 | Django |
|---|---|---|---|
| Mme Benali | prediction acceptee | fraude, `0.6738` avec le modele fourni | fraude, `0.6738`, version et reference |
| montant = -5 | le modele predit malgre la valeur invalide | refuse : valeur hors bornes | refuse par le formulaire, aucun appel API |
| API arretee | sans objet | sans objet | service de prediction indisponible |

## Plan de tests (etape 17)

Les tests automatisables ont ete prepares dans `app_fraude/bin/essai.dart`.
Les lignes qui exigent une manipulation visuelle ou reseau doivent encore etre
accompagnees d'une capture lors de leur execution manuelle.

| # | Test | Message attendu | Etat | Capture |
|---:|---|---|---|---|
| 1 | Mme Benali | verdict, 0.8899, version, référence | Flutter : fraude probable, 0,8899, version 1.0.0, référence e1217184 sur copie isolée | [Capture de référence](tp11-flutter-benali-reference.jpg) |
| 2 | montant = -5 | Donnees saisies invalides. | Donnees saisies invalides. | [Capture](tp11-flutter-montant-negatif.jpg) |
| 3 | mauvaise clé | Application non autorisee. | Application non autorisee. | [Capture](tp11-flutter-cle-invalide.jpg) |
| 4 | conteneur arrêté | Pas de connexion / service indisponible | Flutter : Pas de connexion au service. Django : Service de prediction indisponible, reessayez plus tard. | [Flutter](tp11-flutter-api-arretee.jpg), [Django](tp11-django-api-arretee.jpg) |
| 5 | API muette | Le service ne repond pas, reessayez. | Bouton désactivé pendant l’appel, puis Le service ne repond pas, reessayez. | [Attente](tp11-flutter-chargement.jpg), [Erreur](tp11-flutter-serveur-muet.jpg) |
| 6 | sans CORS (web) | Pas de connexion au service. | Pas de connexion au service. Le journal du conteneur confirme que la liste des origines est vide. La console Chrome confirme le blocage CORS de la pré-vérification. | [Interface](tp11-flutter-sans-cors.jpg) · [Console Chrome](tp11-console-cors.png) |
| 7 | Django, montant -5 | refusé, aucune ligne dans le journal | Refusé par le formulaire. Aucun appel supplémentaire dans le journal. | [Capture](tp11-django-montant-negatif.jpg) |
| 8 | mode avion (telephone) | Pas de connexion au service. | Non applicable : Flutter dans Chrome | Non applicable |

## Trace (etape 16)

### Contrôle local préliminaire du 19 décembre 2026

| Requête sur FastAPI | Résultat observé |
|---|---|
| Benali avec la clé de l’application | HTTP 200, `fraude=true`, `probabilite=0.6738`, version `1.0.0`, identifiant `15f1b45e` |
| Montant `-5` | HTTP 422 |
| Clé invalide | HTTP 401 |
| Pré-vérification CORS depuis `http://localhost:8082` | HTTP 200, origine renvoyée par le serveur |
| Pré-vérification CORS depuis `http://localhost:9999` | HTTP 400, aucun en-tête d’autorisation d’origine |

Ces appels visent directement l’API locale. Les captures de Flutter dans Chrome, du site Django et du conteneur restent à produire pour les étapes 15 à 17. L’identifiant ci-dessus correspond à un appel de contrôle HTTP.

### Contrôle du conteneur le 20 décembre 2026

L’image existante `fraude-api:tp11` a été lancée sous le nom `fraude-tp11-reprise`. DataSphere occupait les ports hôte 8000, 8080 et 8082. Le port 8000 interne du conteneur a été publié sur `127.0.0.1:18000` pour le contrôle direct.

| Requête | Sortie observée dans le conteneur |
|---|---|
| `GET /health` | HTTP 200, modèle chargé |
| Benali | HTTP 200, fraude vraie, probabilité 0,6738, version 1.0.0, identifiant `16739011` |
| Montant `-5` | HTTP 422 |
| Clé invalide | HTTP 401 |

Les essais d’interface et les références de cette séance sont détaillés ci-dessous.

Référence Flutter : da83fb35, retrouvée dans le journal du conteneur.  
Référence Django : `efd41184`, relevée dans le formulaire et dans le journal du conteneur sur le port 8000.  
Lignes du journal : `docker logs fraude-tp11`, puis rechercher les deux valeurs
dans les lignes `prediction id=...`.

## Ecart constate sur le modele

Les fichiers `tp10-api/models/model.pkl` et `tp11-projet/api/models/model.pkl`
sont identiques (meme empreinte SHA-256), mais ils renvoient `0.6738` pour le
dossier `(1800, 30, 4, 1)` au lieu de `0.8899` demande par l'enonce. Le code de
l'API transmet correctement les quatre variables au modele. Le modèle de référence a depuis été retrouvé et vérifié en copie isolée.

## Reponses aux questions du compte rendu

1. Un modele de ML ne connait pas les regles metier : une valeur `-5` reste un
   nombre et produit donc une prediction. Les bornes sont maintenant controlees
   par Pydantic dans l'API, par `BORNES` dans Flask, par le formulaire Django et
   indirectement par l'API pour Flutter.
2. Flask charge `model.pkl` dans son processus : livrer un nouveau modele exige
   de redeployer ou redemarrer Flask. Django depend du contrat HTTP : seule l'API
   est redeployee tant que le contrat reste compatible.
3. `models.py` decrit l'historique, `forms.py` valide les saisies, `views.py`
   orchestre formulaire, API et rendu, `urls.py` associe les routes, et
   `admin.py` expose l'historique. La base garde les donnees metier saisies et le
   resultat ; le journal API garde seulement reference, version, probabilite et
   duree afin d'eviter les donnees personnelles.
4. CORS est une protection appliquee par le navigateur entre origines. Django
   appelle l'API cote serveur et une application native n'est pas soumise a
   cette politique. Pour le port 8090, ajouter `http://localhost:8090` a
   `ORIGINES_WEB`, puis redemarrer l'API.
5. Dans l'emulateur, `localhost` designe l'emulateur lui-meme ; `10.0.2.2`
   designe le poste hote. Cette adresse n'a pas ce sens dans Chrome, donc
   `kIsWeb` choisit `localhost`. Un telephone reel utilise l'IPv4 du poste sur le
   meme Wi-Fi.
6. Tester le service avant l'ecran isole le contrat, les statuts et les erreurs
   reseau. Sans delai, le cas muet peut laisser l'ecran en chargement sans fin.
7. Les quatre etats sont initial, chargement, resultat et erreur. Le bouton est
   desactive pendant l'appel pour eviter les doublons et rendre l'etat explicite.
8. Les applications utilisent la meme URL et le meme contrat ; remplacer
   Uvicorn local par un conteneur ne change donc aucun client.
9. La cle reste secrete uniquement cote serveur, par exemple dans Django. Une
   cle embarquee est extractible ; une application publique demande une vraie
   authentification utilisateur, des jetons courts, HTTPS et des controles cote
   serveur.
10. Avant publication, exposer l'API en HTTPS avec un certificat valide et
    retirer l'autorisation Android du trafic HTTP en clair.

### Essais Django dans le navigateur

- Benali : le site a affiché « Fraude probable », une probabilité de 0,6738, le modèle 1.0.0 et la référence efd41184. Le conteneur a consigné `prediction id=efd41184 version=1.0.0 proba=0.6738 duree_ms=65.9`.
- Montant −5 : le formulaire a refusé la soumission à cause du minimum de 0,01. Le journal du conteneur ne contient qu'un appel de prédiction pendant la séquence, celui de Benali.

![Django, résultat du dossier Benali](tp11-django-benali.jpg)

![Django, refus du montant négatif](tp11-django-montant-negatif.jpg)
### Essais Flask et Flutter

Flask v2 a affiché une probabilité de 0,6738 pour Benali et « Valeur hors bornes : montant » pour −5. [Benali](tp11-flask-benali.jpg) · [Montant négatif](tp11-flask-montant-negatif.jpg)

Les quatre états Flutter ont été observés dans le navigateur sur le port 8082. Le lancement avec la liaison de débogage Flutter a échoué. Les essais ont utilisé la compilation web servie localement sur la même origine. La mauvaise clé et l’URL du serveur muet ont été appliquées uniquement au bundle de test, puis le bundle initial a été restauré et son empreinte vérifiée.

[État initial](tp11-flutter-initial.jpg) · [Chargement](tp11-flutter-chargement.jpg) · [Résultat](tp11-flutter-benali.jpg) · [Erreur](tp11-flutter-montant-negatif.jpg)

[Extrait du journal Flutter](tp11-trace-flutter.txt)

### Vérification isolée du modèle de référence

L’artefact MLflow m-5bfe529f3004458c8574451eadeaa4e2, chargé en copie temporaire avec le code TP11, a renvoyé HTTP 200, fraude vraie et 0,8899, référence e694f8ca. Les captures Flutter et Django existantes montrent 0,6738, valeur du modèle livré. Les nouvelles captures d’interface figurent ci-dessous. La console Chrome est jointe ci-dessous. Aucun modèle existant n’a été remplacé.


### Benali avec le modèle de référence — preuves d’interface

Sur une copie temporaire configurée sur des ports isolés, le même dossier affiche 0,8899 dans Flutter et Django. Les références remontent jusqu’au journal Uvicorn de l’API locale. Cette validation n’a pas utilisé Docker ; les captures précédentes documentent les autres scénarios et le conteneur avec le modèle livré.

- Django : `prediction id=8acd9f0d version=1.0.0 proba=0.8899 duree_ms=131.7`. [Capture](tp11-django-benali-reference.jpg)
- Flutter : pré-vérification OPTIONS 200, puis `prediction id=e1217184 version=1.0.0 proba=0.8899 duree_ms=26.9`. [Capture](tp11-flutter-benali-reference.jpg)


### Flask v1, administration Django et contrôle CORS

- La version 1 a été exécutée à partir du code de l’étape 4 du sujet, dans une copie temporaire avec le modèle de référence. Benali obtient 0,8899. Un montant de −5 est accepté et classé « Transaction normale », avec une probabilité de 0,0011. La capture Flask v2 existante montre le refus de cette valeur.
- L’administration Django de la copie a affiché les vérifications existantes, dont la référence efd41184. Le compte utilisé a été créé uniquement dans la copie temporaire de la base.
- Dans la copie sans CORS, Flutter a affiché « Pas de connexion au service. ». Le serveur local a journalisé OPTIONS /v1/predict en HTTP 400. La capture fournie par Soualhine Douaa montre le message Flutter et l’erreur de pré-vérification : absence de l’en-tête Access-Control-Allow-Origin. L’essai sans CORS a utilisé une instance API temporaire et le bundle Flutter existant, sur 18221 et 18222.

[Flask v1, Benali](tp11-flask-v1-benali.jpg) · [Flask v1, montant négatif](tp11-flask-v1-negatif.jpg) · [Administration Django](tp11-django-admin.jpg)

![Flutter et console Chrome lors du refus CORS](tp11-console-cors.png)

## Confirmation Docker avec le modèle de référence

Le 23 décembre, l’image Docker existante a exécuté le code API du TP et chargé le modèle de référence en lecture seule. Pour Mme Benali, POST /v1/predict a renvoyé HTTP 200, fraude vraie, probabilité 0,8899 et version 1.0.0. Référence de requête : 551cceca.
