# TP de synthèse — Projet Médicaments

Réalisation : **Douaa Soualhine**, 20 octobre 2026, Windows 11.

Le dossier contient un projet autonome fondé sur le sujet fourni. Le [compte rendu PDF](Compte-rendu.pdf) est à la racine de ce dossier. Les chiffres et les images
proviennent des exécutions locales ; les captures des journaux sont identifiées
comme telles. Les JSON et les journaux complets sont dans `reports/`.

## Relancer en trois commandes

Depuis ce dossier, dans un environnement Python 3.13 activé :

```powershell
python -m pip install -r requirements.txt
```

Dans un terminal dédié, garder le serveur ouvert :

```powershell
python -m mlflow server --host 127.0.0.1 --port 5000 --backend-store-uri sqlite:///mlflow.db --serve-artifacts --artifacts-destination ./mlartifacts
```

Dans un second terminal :

```powershell
python pipeline.py
```

## Toutes les phases

```powershell
python reproduire.py A
python reproduire.py B
python reproduire.py C
python reproduire.py D
$env:MLFLOW_TRACKING_URI = 'http://127.0.0.1:5000'
python -m mlflow models serve -m 'models:/medicament-generique@production' --host 127.0.0.1 --port 8000 --env-manager local
# Dans un autre terminal :
python reproduire.py HTTP
python src/bonus.py
```

`reproduire.py C` crée deux versions acceptées et vérifie un refus avec code 1.
Chaque nouvelle exécution ajoute des runs et des versions : la numérotation peut
donc différer du rapport. `src/registre.py` choisit les deux meilleurs F1 existants.
Les deux réglages de départ sont : boosting à histogrammes (15 feuilles) et
boosting classique (arbres de profondeur 3, au plus 8 feuilles).

Lancement MLproject seul :

```powershell
$env:MLFLOW_TRACKING_URI = 'http://127.0.0.1:5000'
python -m mlflow run . --env-manager local --experiment-name medicaments-pipeline -P algorithme=gradient_boosting
```

## Préparation et limites

Huit variables, toutes `float64` : PPV, PH, PRIX_BR, DOSAGE1,
TAUX_REMBOURSEMENT, ECART_PRIX, RATIO_BR_PPV et NB_PRESENTATIONS_DCI.
L'imputation et la standardisation sont apprises sur le train uniquement.
Le nombre de présentations par DCI est calculé au train et exporté dans
`data/prepare/effectifs_dci.json`. Pour le service HTTP, le client doit préparer
les huit variables avec cette même table. Le service reçoit un tableau numérique,
pas une ligne brute Excel. Les dosages ne sont pas harmonisés entre unités.

Le F1 aléatoire de référence est 0,7893 ; le test par molécules inédites donne
0,0133. Le modèle ne démontre donc pas une généralisation à de nouvelles molécules.
Le compte rendu explique cette limite et les doublons entre train et test.

Un changement d'alias est résolu au prochain chargement. Un serveur MLflow déjà
démarré conserve son modèle en mémoire : il doit être redémarré pour charger la
version désormais désignée par `production`.

## Sources

- CNOPS, Référentiel des médicaments : https://data.gov.ma/data/fr/dataset/referentiel-des-medicaments
- Licence du jeu : Open Data Commons Open Database License (ODbL).
- Dernière modification de la fiche : 13 décembre 2021, 16:26 UTC ; fichier : millésime 2014.
- Documentation : https://mlflow.org/docs/latest/api_reference/python_api/mlflow.sklearn.html
- Documentation : https://scikit-learn.org/stable/modules/compose.html

Le fichier XLSX original est conservé sans modification. Attribution CNOPS et
licence ODbL à conserver lors de la redistribution des données.
